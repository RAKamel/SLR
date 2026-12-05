r"""Compare retrieved and unretrieved reports without changing review decisions.

PowerShell, from the repository root:
    py -3 -P scripts\retrieval_bias.py --sample 50 --seed 701
    py -3 -P scripts\retrieval_bias.py --offline
    py -3 -P scripts\retrieval_bias.py --selftest

Only fulltext_qa rows explicitly marked Y or N are compared; blank statuses are
not inferred from decisions or local PDFs. Corpus metadata are joined by ID.
Publisher is a DOI-prefix proxy (1109/1145/1007; all other prefixes are other).
Explicit document types take precedence; generic article types use venue clues
before defaulting to journal. Keyword groups are reproducible lexical matches,
not eligibility judgments. Missing abstracts are excluded from keyword tests.

Categorical tests use Pearson chi-square without Yates correction; a 2x2 table
with any expected cell below 5 uses two-sided Fisher exact. Empty categories
are removed. Cramer's V always uses the uncorrected Pearson statistic. Numeric
tests use two-sided asymptotic Mann-Whitney U with tie and continuity correction.
Rank-biserial = 2*U_retrieved/(n_retrieved*n_unretrieved)-1, so positive values
mean larger values among retrieved reports. No multiplicity adjustment is made.
SciPy is preferred; the standard-library implementations are independently
tested by --selftest, which never reads project files or accesses the network.

OpenAlex citation counts are looked up only by exact DOI, with a 0.2-second
pause after every request. Successful counts and 404s are cached; transient
failures are recorded but retried on a later online run. Missing counts remain
missing, never zero. --offline reuses the cache without requests or cache writes.
OPENALEX_API_KEY may be supplied through the environment; it is never cached.
Only the report, citation cache and requested screening sample are written.
"""

import argparse
import csv
import json
import math
import os
import random
import re
import sys
import time
import unicodedata
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from statistics import median
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
GROUPS = ("Y", "N")
PUBLISHERS = {"10.1109": "IEEE", "10.1145": "ACM", "10.1007": "Springer"}
# Patterns follow the protocol IC4 task groups, matching abstracts only.
KEYWORD_PATTERNS = {
    "detection": r"\bdetect(?:ion|ions|or|ors|ed|ing|s)?\b",
    "triage": r"\btriag(?:e|es|ed|ing)\b",
    "threat hunting": r"\bthreat[\s-]+hunt\w*\b|\battack[\s-]+investigat\w*\b",
    "CTI": r"\bcti\b|\b(?:cyber[\s-]*)?threat[\s-]+intelligence\b",
    "incident response": (r"\bincident[\s-]+(?:response|handling|management)\b|"
                          r"\bir[\s-]+(?:planning|playbooks?)\b|\bplaybooks?\b"),
    "remediation": r"\bremediat(?:e|es|ed|ing|ion|ions)\b",
    "forensics": r"\bforensic\w*\b|\bpost[\s-]+incident[\s-]+report\w*\b",
    "pentest/offensive": (r"\bpentest\w*\b|\bpenetration[\s-]+test\w*\b|"
                          r"\boffensive\b|\bred[\s-]+team\w*\b"),
}
KEYWORDS = {name: re.compile(pattern, re.IGNORECASE)
            for name, pattern in KEYWORD_PATTERNS.items()}


def normalise_doi(value):
    text = unquote(str(value or "")).strip().casefold()
    text = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi\s*:\s*)", "", text)
    text = text.rstrip(".,; ")
    return text if re.fullmatch(r"10\.\d{4,9}/\S+", text) else ""


def publisher_from_doi(value):
    doi = normalise_doi(value)
    return PUBLISHERS.get(doi.split("/", 1)[0], "other") if doi else "no DOI"


def venue_type(doc_type, venue):
    kind = re.sub(r"[\s_-]+", " ", str(doc_type or "").strip().casefold())
    if kind in {"conf", "conference", "conference paper", "paper conference",
                "proceedings article", "proceedings paper"}:
        return "conference"
    if kind in {"jour", "journal", "journal article"}:
        return "journal"
    name = str(venue or "").casefold()
    if re.search(r"\b(?:conference|proceedings|symposium|workshop|conf)\b", name):
        return "conference"
    if re.search(r"\b(?:journal|transactions|letters|reviews)\b", name):
        return "journal"
    return "journal" if kind in {"article", "review"} else "other"


def keyword_flags(abstract):
    text = unicodedata.normalize("NFKC", str(abstract or "")).strip()
    return {name: bool(pattern.search(text)) if text else None
            for name, pattern in KEYWORDS.items()}


def chi_square_sf(statistic, degrees):
    """Regularized upper incomplete gamma Q(df/2, chi2/2), without SciPy."""
    if degrees <= 0 or statistic < 0:
        raise ValueError("chi-square requires positive df and nonnegative statistic")
    if statistic == 0:
        return 1.0
    a, x = degrees / 2, statistic / 2
    factor = math.exp(a * math.log(x) - x - math.lgamma(a))
    if x < a + 1:
        term = total = 1 / a
        for step in range(1, 10001):
            term *= x / (a + step)
            total += term
            if abs(term) <= abs(total) * 1e-14:
                return max(0.0, min(1.0, 1 - factor * total))
    else:
        tiny = 1e-300
        b = x + 1 - a
        c, d = 1 / tiny, 1 / max(abs(b), tiny)
        total = d
        for step in range(1, 10001):
            an = -step * (step - a)
            b += 2
            d = an * d + b
            c = b + an / c
            d = tiny if abs(d) < tiny else d
            c = tiny if abs(c) < tiny else c
            d = 1 / d
            delta = d * c
            total *= delta
            if abs(delta - 1) < 1e-14:
                return max(0.0, min(1.0, factor * total))
    raise ArithmeticError("Incomplete gamma did not converge")


def chi_square_python(table):
    """Return uncorrected Pearson chi2, p, df and expected cells."""
    rows = [sum(row) for row in table]
    columns = [sum(column) for column in zip(*table)]
    total = sum(rows)
    if not total or min(rows + columns) <= 0:
        raise ValueError("chi-square table must have positive margins")
    degrees = (len(rows) - 1) * (len(columns) - 1)
    expected = [[row * column / total for column in columns] for row in rows]
    statistic = sum((observed - exp) ** 2 / exp
                    for values, exps in zip(table, expected)
                    for observed, exp in zip(values, exps))
    return statistic, chi_square_sf(statistic, degrees), degrees, expected


def fisher_exact_python(table):
    """Two-sided probability-ordering Fisher test for a 2x2 integer table."""
    (a, b), (c, d) = table
    first_row, first_col, total = a + b, a + c, a + b + c + d
    denominator = math.comb(total, first_row)

    def probability(cell):
        return (math.comb(first_col, cell)
                * math.comb(total - first_col, first_row - cell) / denominator)

    observed = probability(a)
    p_value = sum(probability(cell)
                  for cell in range(max(0, first_row + first_col - total),
                                    min(first_row, first_col) + 1)
                  if probability(cell) <= observed * (1 + 1e-12))
    odds = a * d / (b * c) if b * c else math.inf if a * d else math.nan
    return odds, min(1.0, p_value)


def mann_whitney_python(retrieved, unretrieved):
    """Two-sided, tie-corrected normal approximation with continuity correction."""
    n1, n2 = len(retrieved), len(unretrieved)
    if not n1 or not n2:
        raise ValueError("Mann-Whitney needs two nonempty groups")
    values = sorted([(value, 0) for value in retrieved]
                    + [(value, 1) for value in unretrieved])
    rank_sum, tie_sum, start = 0.0, 0, 0
    while start < len(values):
        end = start + 1
        while end < len(values) and values[end][0] == values[start][0]:
            end += 1
        rank = (start + 1 + end) / 2
        rank_sum += rank * sum(group == 0 for _, group in values[start:end])
        size = end - start
        tie_sum += size ** 3 - size
        start = end
    u_value = rank_sum - n1 * (n1 + 1) / 2
    total = n1 + n2
    variance = n1 * n2 / 12 * (total + 1 - tie_sum / (total * (total - 1)))
    deviation = max(0.0, abs(u_value - n1 * n2 / 2) - 0.5)
    p_value = math.erfc(deviation / math.sqrt(2 * variance)) if variance > 0 else 1.0
    return u_value, p_value, 2 * u_value / (n1 * n2) - 1


def categorical_test(table, scipy_stats=None):
    table = [list(row) for row in table]
    keep = [i for i, column in enumerate(zip(*table)) if sum(column)]
    table = [[row[i] for i in keep] for row in table]
    if len(keep) < 2 or any(sum(row) == 0 for row in table):
        return "not estimable", "NA", None, None, None, None, None
    chi2, p_value, degrees, expected = chi_square_python(table)
    minimum = min(min(row) for row in expected)
    effect = math.sqrt(chi2 / (sum(map(sum, table))
                               * min(len(table) - 1, len(table[0]) - 1)))
    if len(table[0]) == 2 and minimum < 5:
        odds, p_value = (scipy_stats.fisher_exact(table) if scipy_stats
                         else fisher_exact_python(table))
        return "Fisher exact (two-sided)", "odds ratio", odds, p_value, effect, degrees, minimum
    if scipy_stats:
        chi2, p_value, degrees, _ = scipy_stats.chi2_contingency(table, correction=False)
    return "Pearson chi-square", "chi2", chi2, p_value, effect, degrees, minimum


def read_sheet(path, sheet_name, required):
    from openpyxl import load_workbook

    book = load_workbook(path, read_only=True, data_only=True)
    try:
        rows = book[sheet_name].iter_rows(values_only=True)
        headers = [str(value or "").strip() for value in next(rows)]
        if len(headers) != len(set(headers)):
            raise ValueError(f"{sheet_name}: duplicate column names")
        missing = set(required) - set(headers)
        if missing:
            raise ValueError(f"{sheet_name}: missing columns {sorted(missing)}")
        records = {}
        for values in rows:
            row = dict(zip(headers, values))
            record_id = str(row.get("id") or "").strip()
            if not record_id:
                continue
            if record_id in records:
                raise ValueError(f"{sheet_name}: duplicate ID {record_id}")
            row["id"] = record_id
            records[record_id] = row
        return records
    finally:
        book.close()


def numeric(value):
    try:
        number = float(value)
        return number if math.isfinite(number) else None
    except (ValueError, TypeError):
        return None


def join_records(qa, corpus):
    records, skipped = [], 0
    for record_id, row in qa.items():
        status = str(row.get("retrieved (Y/N)") or "").strip().upper()
        if not status:
            skipped += 1
            continue
        if status not in GROUPS:
            raise ValueError(f"{record_id}: invalid retrieval status {status!r}")
        if record_id not in corpus:
            raise ValueError(f"{record_id}: no corpus match")
        metadata = corpus[record_id]
        records.append({
            "id": record_id, "retrieved": status,
            **{key: metadata.get(key) for key in ("title", "year", "venue", "abstract", "doi")},
            "publisher": publisher_from_doi(metadata.get("doi")),
            "venue type": venue_type(metadata.get("doc_type"), metadata.get("venue")),
            "source": str(metadata.get("source_db") or "missing").strip(),
            **keyword_flags(metadata.get("abstract")),
        })
    if not records or not all(any(r["retrieved"] == group for r in records) for group in GROUPS):
        raise ValueError("Both retrieved and unretrieved reports are required")
    return sorted(records, key=lambda row: row["id"]), skipped


def load_cache(path):
    if not path.exists():
        return {"schema_version": 1, "entries": {}}
    cache = json.loads(path.read_text(encoding="utf-8"))
    if cache.get("schema_version") != 1 or not isinstance(cache.get("entries"), dict):
        raise ValueError("Unsupported OpenAlex cache schema; existing cache was not changed")
    for doi, entry in cache["entries"].items():
        if not isinstance(entry, dict) or normalise_doi(doi) != doi:
            raise ValueError(f"Invalid OpenAlex cache entry: {doi}")
        if entry.get("status") == "ok":
            count = entry.get("cited_by_count")
            if isinstance(count, bool) or not isinstance(count, int) or count < 0:
                raise ValueError(f"Invalid cached citation count: {doi}")
    return cache


def save_cache(path, cache):
    path.parent.mkdir(parents=True, exist_ok=True)
    # The only cache output is the explicitly requested JSON file.
    path.write_text(json.dumps(cache, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
                    encoding="utf-8")


def lookup_citation(doi):
    url = "https://api.openalex.org/works/https://doi.org/" + quote(doi, safe="/")
    url += "?select=id,doi,cited_by_count"
    headers = {"User-Agent": "SLR-retrieval-bias/1.0 (academic citation-count audit)"}
    if os.environ.get("OPENALEX_API_KEY"):
        headers["Authorization"] = "Bearer " + os.environ["OPENALEX_API_KEY"]
    request = Request(url, headers=headers)
    checked = datetime.now(timezone.utc).isoformat(timespec="seconds")
    try:
        with urlopen(request, timeout=20) as response:
            work = json.load(response)
        count = work.get("cited_by_count")
        if normalise_doi(work.get("doi")) != doi:
            raise ValueError("OpenAlex response DOI does not match requested DOI")
        if isinstance(count, bool) or not isinstance(count, int) or count < 0:
            raise ValueError("OpenAlex response lacks a nonnegative integer cited_by_count")
        return {"status": "ok", "cited_by_count": count,
                "openalex_id": work.get("id"), "checked_utc": checked}
    except HTTPError as exc:
        return {"status": "not_found" if exc.code == 404 else "http_error",
                "http_status": exc.code, "checked_utc": checked, "cited_by_count": None}
    except (URLError, OSError, ValueError) as exc:
        reason = getattr(exc, "reason", exc)
        # A local socket-policy block is global; do not repeat it for every DOI.
        error_code = getattr(reason, "winerror", None) or getattr(reason, "errno", None)
        blocked = isinstance(reason, PermissionError) or error_code in {10013, 10050, 10051}
        return {"status": "network_blocked" if blocked else "lookup_error",
                "error_type": type(reason).__name__, "error_code": error_code, "checked_utc": checked,
                "cited_by_count": None}
    finally:
        time.sleep(0.2)


def add_citations(records, path, offline):
    cache = load_cache(path)
    entries, blocked, changed = cache["entries"], False, False
    dois = sorted({normalise_doi(row["doi"]) for row in records} - {""})
    print(f"OpenAlex: {len(dois)} unique DOIs; offline={offline}", flush=True)
    for index, doi in enumerate(dois, 1):
        entry = entries.get(doi, {})
        if entry.get("status") in {"ok", "not_found"} or offline:
            continue
        if blocked:
            entries[doi] = {"status": "not_attempted_network_blocked", "cited_by_count": None}
        else:
            entries[doi] = lookup_citation(doi)
            blocked = entries[doi]["status"] == "network_blocked"
            if blocked:
                print("OpenAlex: local socket policy blocked requests; remaining lookups skipped",
                      file=sys.stderr, flush=True)
        changed = True
        if index % 25 == 0 or index == len(dois):
            save_cache(path, cache)
            print(f"OpenAlex: processed {index}/{len(dois)} DOIs", flush=True)
    if changed:
        save_cache(path, cache)
    for row in records:
        doi = normalise_doi(row["doi"])
        entry = entries.get(doi, {})
        row["citation status"] = entry.get("status", "offline_cache_miss") if doi else "no DOI"
        row["citation count"] = entry.get("cited_by_count") if entry.get("status") == "ok" else None


def fmt(value):
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return "NA"
    return f"{value:.8g}" if isinstance(value, (int, float)) else str(value)


def markdown_table(headers, rows):
    def cells(values):
        return "| " + " | ".join(fmt(value).replace("|", "\\|").replace("\n", " ")
                                  for value in values) + " |"

    return [cells(headers), cells(["---"] * len(headers)), *[cells(row) for row in rows], ""]


def make_report(records, skipped, scipy_stats=None):
    groups = {group: [row for row in records if row["retrieved"] == group] for group in GROUPS}
    lines = markdown_table(["Reports sought n", "Retrieved n", "Unretrieved n",
                            "Blank retrieval rows skipped n", "SciPy used (1/0)"],
                           [[len(records), len(groups["Y"]), len(groups["N"]), skipped,
                             int(scipy_stats is not None)]])
    statuses = sorted({row["citation status"] for row in records})
    lines += markdown_table(["Citation lookup status", "Retrieved n", "Unretrieved n"],
                            [[status, *[sum(row["citation status"] == status for row in groups[g])
                                        for g in GROUPS]] for status in statuses])
    for variable in ("year", "citation count"):
        values = {g: [number for row in groups[g]
                      if (number := numeric(row[variable])) is not None] for g in GROUPS}
        lines += [f"Compared {variable} between retrieved and unretrieved reports.", ""]
        lines += markdown_table(["Group", "n", "Missing n", "Minimum", "Median", "Maximum"],
                                [["Retrieved" if g == "Y" else "Unretrieved", len(values[g]),
                                  len(groups[g]) - len(values[g]),
                                  min(values[g]) if values[g] else None,
                                  median(values[g]) if values[g] else None,
                                  max(values[g]) if values[g] else None] for g in GROUPS])
        if all(values.values()):
            u_value, p_value, effect = mann_whitney_python(values["Y"], values["N"])
            if scipy_stats:
                u_value, p_value = scipy_stats.mannwhitneyu(
                    values["Y"], values["N"], alternative="two-sided", method="asymptotic",
                    use_continuity=True)
            method = "Mann-Whitney U (two-sided asymptotic)"
        else:
            u_value = p_value = effect = None
            method = "not estimable"
        lines += markdown_table(["Test", "Retrieved n", "Unretrieved n", "U_retrieved",
                                 "p_value", "Rank-biserial (retrieved higher +)"],
                                [[method, len(values["Y"]), len(values["N"]),
                                  u_value, p_value, effect]])
    for variable in ("publisher", "venue type", "source", *KEYWORDS):
        lines += [f"Compared {variable} between retrieved and unretrieved reports.", ""]
        categories = sorted({row[variable] for row in records if row[variable] is not None})
        counts = [[sum(row[variable] == category for row in groups[g]) for category in categories]
                  for g in GROUPS]
        missing = [sum(row[variable] is None for row in groups[g]) for g in GROUPS]
        labels = ["present" if cat is True else "absent" if cat is False else cat for cat in categories]
        lines += markdown_table(["Category", "Retrieved n", "Unretrieved n"],
                                [[label, counts[0][i], counts[1][i]] for i, label in enumerate(labels)]
                                + [["missing", *missing]])
        method, stat_name, stat, p_value, effect, degrees, minimum = categorical_test(counts, scipy_stats)
        lines += markdown_table(["Test", "Statistic", "Value", "p_value", "Cramer's V",
                                 "df", "Min expected cell n", "Retrieved n", "Unretrieved n"],
                                [[method, stat_name, stat, p_value, effect, degrees, minimum,
                                  sum(counts[0]), sum(counts[1])]])
    return "\n".join(lines).rstrip() + "\n"


def write_sample(records, size, seed, folder):
    candidates = sorted((row for row in records if row["retrieved"] == "N"), key=lambda row: row["id"])
    sample = random.Random(seed).sample(candidates, min(size, len(candidates)))
    path = folder / f"unretrieved_sample_seed{seed}.csv"
    fields = ["id", "title", "year", "venue", "abstract", "R_likely_eligible (Y/N/unclear)", "R_note"]
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows({field: row.get(field, "") for field in fields} for row in sample)
    print(f"Wrote {path} ({len(sample)} of {len(candidates)} unretrieved reports)")
    return path


def selftest():
    from contextlib import redirect_stdout
    from io import StringIO
    from tempfile import TemporaryDirectory
    from unittest.mock import MagicMock, patch

    # Known Pearson example: chi2 = 20/3, df = 1; no Yates correction.
    statistic, p_value, degrees, expected = chi_square_python([[10, 20], [20, 10]])
    assert math.isclose(statistic, 20 / 3, rel_tol=1e-12)
    assert degrees == 1 and expected == [[15, 15], [15, 15]]
    assert math.isclose(p_value, 0.009823274507519247, rel_tol=1e-10)
    assert math.isclose(chi_square_sf(2, 2), math.exp(-1), rel_tol=1e-12)
    assert math.isclose(chi_square_sf(10, 4), 6 * math.exp(-5), rel_tol=1e-12)
    assert chi_square_python([[1, 1, 1], [1, 1, 1]])[:3] == (0, 1, 2)
    odds, p_value = fisher_exact_python([[1, 9], [11, 3]])
    assert math.isclose(odds, 1 / 33, rel_tol=1e-12)
    assert math.isclose(p_value, 0.0027594561852200836, rel_tol=1e-12)
    assert categorical_test([[1, 4], [5, 1]])[0].startswith("Fisher")
    assert categorical_test([[0, 1], [0, 2]])[0] == "not estimable"
    assert categorical_test([[], []])[0] == "not estimable"
    assert categorical_test([[1, 1, 0], [1, 1, 0]])[0].startswith("Fisher")

    u_value, p_value, effect = mann_whitney_python([1, 2], [3, 4])
    assert u_value == 0 and effect == -1
    assert math.isclose(p_value, 0.2452781168067728, rel_tol=1e-12)
    u_value, p_value, effect = mann_whitney_python([1, 2], [2, 3])
    assert u_value == 0.5 and effect == -0.75
    assert math.isclose(p_value, 0.4142161782425252, rel_tol=1e-12)
    assert mann_whitney_python([1, 1], [1, 1]) == (2, 1, 0)
    assert mann_whitney_python([3, 4], [1, 2])[2] == 1
    assert mann_whitney_python([1], [2])[:2] == (0, 1)

    assert publisher_from_doi("https://doi.org/10.1109/ABC.") == "IEEE"
    assert publisher_from_doi("DOI:10.1145/abc") == "ACM"
    assert publisher_from_doi("10.1007/abc") == "Springer"
    assert publisher_from_doi("10.1016/abc") == "other"
    assert publisher_from_doi("10.11090/abc") == "other"
    assert publisher_from_doi(None) == "no DOI"
    assert venue_type("PAPER_CONFERENCE", "") == "conference"
    assert venue_type("CONF", "") == "conference"
    assert venue_type("JOUR", "") == "journal"
    assert venue_type("article", "Proceedings of CCS") == "conference"
    assert venue_type("review", "") == "journal"
    assert venue_type(None, None) == "other"
    assert all(value is None for value in keyword_flags(None).values())
    assert not any(keyword_flags("An unrelated subject").values())
    assert all(keyword_flags("Detection, alert triage, threat hunting, CTI, incident response, "
                             "remediation, forensics, and penetration testing.").values())
    qa = {"A": {"retrieved (Y/N)": "Y"}, "B": {"retrieved (Y/N)": "N"},
          "C": {"retrieved (Y/N)": None}}
    corpus = {key: {"title": key, "doi": "10.1109/test", "abstract": "detection",
                    "doc_type": "CONF", "source_db": "test", "year": 2025} for key in qa}
    records, skipped = join_records(qa, corpus)
    assert len(records) == 2 and skipped == 1
    for record in records:
        record.update({"citation status": "offline_cache_miss", "citation count": None})
    report = make_report(records, skipped)
    assert "not estimable" in report and "Compared year" in report
    # A real zero is retained; a failed/mismatched lookup stays missing. All
    # network operations here are mocked, and disk tests use only a temp folder.
    response = MagicMock()
    response.__enter__.return_value.read.return_value = json.dumps({
        "id": "https://openalex.org/W1", "doi": "https://doi.org/10.1109/test",
        "cited_by_count": 0}).encode("utf-8")
    with patch.dict(globals(), {"urlopen": MagicMock(return_value=response)}):
        with patch.object(time, "sleep") as pause:
            zero = lookup_citation("10.1109/test")
            assert zero["status"] == "ok" and zero["cited_by_count"] == 0
            pause.assert_called_once_with(0.2)
        with patch.object(time, "sleep"):
            assert lookup_citation("10.1145/mismatch")["cited_by_count"] is None
    with TemporaryDirectory(prefix="retrieval_bias_") as temporary:
        folder = Path(temporary)
        cache_path = folder / "cache.json"
        save_cache(cache_path, {"schema_version": 1, "entries": {"10.1109/test": zero}})
        before = cache_path.read_bytes()
        with patch.dict(globals(), {"urlopen": MagicMock(side_effect=AssertionError("offline network"))}):
            with redirect_stdout(StringIO()):
                add_citations(records, cache_path, offline=True)
        assert all(row["citation count"] == 0 for row in records)
        assert cache_path.read_bytes() == before
        with redirect_stdout(StringIO()):
            sample_path = write_sample(records, 50, 701, folder)
        with sample_path.open(encoding="utf-8-sig", newline="") as handle:
            sample_rows = list(csv.DictReader(handle))
        assert len(sample_rows) == 1 and sample_rows[0]["id"] == "B"
        assert sample_rows[0]["R_likely_eligible (Y/N/unclear)"] == sample_rows[0]["R_note"] == ""
    # Optional independent parity checks use SciPy only on synthetic data.
    try:
        from scipy import stats
    except ImportError:
        stats = None
    if stats:
        for table in ([[10, 20], [20, 10]], [[3, 9, 2], [7, 1, 8]], [[1, 1], [1, 1]]):
            actual = chi_square_python(table)
            reference = stats.chi2_contingency(table, correction=False)
            assert math.isclose(actual[0], reference.statistic, abs_tol=1e-12)
            assert math.isclose(actual[1], reference.pvalue, abs_tol=1e-12)
        for first, second in (([1, 2], [3, 4]), ([1, 2], [2, 3]), ([1, 1], [1, 1])):
            actual = mann_whitney_python(first, second)
            reference = stats.mannwhitneyu(first, second, method="asymptotic", use_continuity=True)
            assert math.isclose(actual[0], reference.statistic, abs_tol=1e-12)
            assert math.isclose(actual[1], reference.pvalue, abs_tol=1e-12)
    print("retrieval_bias selftest OK")


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--offline", action="store_true", help="Use cached citations only; never access network")
    parser.add_argument("--sample", type=int, default=0, metavar="N")
    parser.add_argument("--seed", type=int, default=701)
    parser.add_argument("--extraction", type=Path, default=ROOT / "data/extraction/extraction_v2.xlsx")
    parser.add_argument("--corpus", type=Path, default=ROOT / "data/screening/corpus.xlsx")
    parser.add_argument("--cache", type=Path, default=ROOT / "data/fulltext/openalex_cites_cache.json")
    parser.add_argument("--output", type=Path, default=ROOT / "data/extraction/retrieval_bias.md")
    args = parser.parse_args(argv)
    if args.selftest:
        selftest()
        return 0
    if args.sample < 0:
        parser.error("--sample must be nonnegative")
    qa = read_sheet(args.extraction, "fulltext_qa", ("id", "retrieved (Y/N)"))
    status_csv = ROOT / "data/screening/record_status.csv"  # build_flow.py output; keep only PRISMA "sought" reports
    if status_csv.exists():
        with open(status_csv, encoding="utf-8") as fh:
            sought = {r["id"] for r in csv.DictReader(fh)
                      if r["stage"] in ("not_retrieved", "excluded_ft", "included")}
        dropped = [i for i in qa if i not in sought]
        qa = {i: row for i, row in qa.items() if i in sought}
        print(f"Kept {len(qa)} sought reports; dropped {len(dropped)} fulltext_qa rows not sought "
              "(title/abstract excluded or duplicate)", flush=True)
    corpus = read_sheet(args.corpus, "corpus", ("id", "title", "year", "venue", "doc_type",
                                               "doi", "abstract", "source_db"))
    records, skipped = join_records(qa, corpus)
    print(f"Joined {len(records)} reports: retrieved={sum(r['retrieved'] == 'Y' for r in records)}, "
          f"unretrieved={sum(r['retrieved'] == 'N' for r in records)}", flush=True)
    add_citations(records, args.cache, args.offline)
    try:
        from scipy import stats
    except ImportError:
        stats = None
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(make_report(records, skipped, stats), encoding="utf-8")
    print(f"Wrote {args.output}")
    if args.sample:
        write_sample(records, args.sample, args.seed, args.cache.parent)
    available = sum(row["citation count"] is not None for row in records)
    print(f"Citation counts available: {available}/{len(records)}; "
          f"statistics backend: {'SciPy' if stats else 'standard library'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
