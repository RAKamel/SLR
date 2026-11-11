r"""Check cached full-text identity against fulltext_qa without changing decisions.

PowerShell (from the repository root):
    py -3 -P scripts\identity_check.py [--selftest]

Title matching normalizes Unicode/case and removes punctuation and whitespace
from the first 3,000 characters (tolerating word-wrap hyphens). DOI evidence uses
the first two form-feed-delimited pages. Version markers use only page-one front
matter (before the abstract/body/references), plus standalone page-one arXiv
side stamps with a subject class and date. A cache without page boundaries is
re-extracted in memory for the two-page DOI window.

DOI matching is case-insensitive and ignores resolver prefixes and trailing
sentence punctuation. It is Y if any extracted DOI matches, N if both sides
have DOIs but none match, and absent if either side has no DOI.

Version guesses are heuristics: submission/review/revision notices take priority,
then acceptance/camera-ready notices, then arXiv stamps or generic preprint
notices. Otherwise a matching non-arXiv DOI suggests published; all other cases
are unknown. An absent DOI alone does not trigger CHECK. OK is not a verified
publication or venue determination: the workbook has no venue column.

One row is written per workbook record with a PDF. If both PDF folders contain
an ID, the main folder takes priority. Existing text is never overwritten. Only
missing text caches and the dated output CSV are written. Invalid UTF-8 byte
sequences in caches or pdftotext output are replaced with U+FFFD in memory and
reported. No network access is used.
"""

import argparse
import csv
import re
import subprocess
import sys
import unicodedata
from collections import Counter
from datetime import date
from html import unescape
from pathlib import Path
from urllib.parse import unquote

from openpyxl import load_workbook


ROOT = Path(__file__).resolve().parents[1]
WORKBOOK = ROOT / "data" / "extraction" / "extraction_v2.xlsx"
FULLTEXT_DIR = ROOT / "data" / "fulltext"
CSV_FIELDS = (
    "id", "pdf_path", "record_doi", "title_match", "doi_in_text",
    "doi_match", "arxiv_id", "preprint_markers", "version_guess", "flag",
)
DOI_PATTERN = re.compile(r'\b10\.\d{4,9}/[^\s<>"{}\\]+', re.IGNORECASE)
ARXIV_STAMP = re.compile(
    r"^[ \t]*arxiv\s*:\s*(?P<id>(?:\d{4}\.\d{4,5}|"
    r"[a-z-]+(?:\.[a-z]{2})?/\d{7})(?:v\d+)?)"
    r"\s*\[[a-z][a-z.\- ]*\]\s*"
    r"\d{1,2}\s+[a-z]{3,9}\s+\d{4}[ \t]*$",
    re.IGNORECASE | re.MULTILINE,
)
FRONT_MATTER_END = re.compile(
    r"^[ \t]*(?:abstract\b|(?:\d+|[ivx]+)[.\s]+introduction\b|"
    r"introduction\b|(?:\d+[.\s]+)?references\b|bibliography\b)",
    re.IGNORECASE | re.MULTILINE,
)
REFERENCES_START = re.compile(
    r"^[ \t]*(?:(?:\d+|[ivx]+)[.\s]+)?(?:references|bibliography)\b",
    re.IGNORECASE | re.MULTILINE,
)
MARKER_PATTERNS = (
    ("submitted to", re.compile(r"\bsubmitted\s+to\b", re.IGNORECASE)),
    ("under review", re.compile(r"\bunder\s+review\b", re.IGNORECASE)),
    ("may be revised", re.compile(r"\bmay\s+be\s+revised\b", re.IGNORECASE)),
    ("preprint", re.compile(r"\bpreprint\b", re.IGNORECASE)),
    ("accepted for publication", re.compile(
        r"\baccepted\s+for\s+publication\b", re.IGNORECASE)),
    ("camera-ready", re.compile(r"\bcamera[\s\-\u2010-\u2015]+ready\b", re.IGNORECASE)),
)


def normalise_title(value):
    """Normalize ligatures, case, punctuation, and layout whitespace."""
    text = unicodedata.normalize("NFKC", unescape(str(value or ""))).casefold()
    text = text.replace("\u00ad", "").replace("\u200b", "")
    return "".join(c for c in text if c.isalnum())


def normalise_doi(value):
    text = unicodedata.normalize("NFKC", unescape(unquote(str(value or "")))).strip()
    text = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi\s*:\s*)", "", text,
                  flags=re.IGNORECASE)
    text = text.strip().rstrip(".,;:!?\u3002")
    # Keep balanced parentheses/brackets that are part of a DOI suffix.
    while text and text[-1] in ")]":
        closer = text[-1]
        opener = {")": "(", "]": "["}[closer]
        if text.count(closer) <= text.count(opener):
            break
        text = text[:-1].rstrip(".,;:!?")
    return text.casefold()


def first_two_pages(text):
    return "\f".join(text.split("\f", 2)[:2])


def find_dois(text):
    """Return unique normalized DOI strings in encounter order."""
    text = unicodedata.normalize("NFKC", text)
    return list(dict.fromkeys(normalise_doi(m.group(0))
                              for m in DOI_PATTERN.finditer(text)))


def version_front_matter(text):
    page_one = text.split("\f", 1)[0]
    boundary = FRONT_MATTER_END.search(page_one)
    return page_one[:boundary.start()] if boundary else page_one[:3000]


def find_markers(text):
    """Use page-one front matter and full arXiv side stamps, never citations."""
    page_one = text.split("\f", 1)[0]
    # pdftotext may emit a vertical side stamp after the body text. Requiring
    # a standalone ID + class + date distinguishes it from a cited arXiv ID.
    references = REFERENCES_START.search(page_one)
    stamp_area = page_one[:references.start()] if references else page_one
    stamps = list(ARXIV_STAMP.finditer(stamp_area))
    arxiv_ids = list(dict.fromkeys(m.group("id") for m in stamps))
    labels, matches = set(), []
    if stamps:
        labels.add("arxiv")
        matches.extend(" ".join(m.group(0).split()) for m in stamps)
    front_matter = version_front_matter(text)
    for label, pattern in MARKER_PATTERNS:
        for match in pattern.finditer(front_matter):
            labels.add(label)
            value = " ".join(match.group(0).split())
            if value.casefold() not in {item.casefold() for item in matches}:
                matches.append(value)
    return arxiv_ids, labels, matches


def guess_version(marker_labels, doi_match, record_doi):
    if marker_labels & {"submitted to", "under review", "may be revised"}:
        return "preprint"
    if marker_labels & {"accepted for publication", "camera-ready"}:
        return "accepted"
    if marker_labels & {"arxiv", "preprint"}:
        return "preprint"
    if doi_match == "Y":
        return "preprint" if record_doi.startswith("10.48550") else "published"
    return "unknown"


def check_reasons(row):
    reasons = []
    if row["title_match"] == "N":
        reasons.append("title mismatch in first 3000 characters")
    if row["doi_match"] == "N":
        reasons.append(f"DOI mismatch (found {row['doi_in_text']})")
    record_doi = normalise_doi(row["record_doi"])
    if (record_doi and not record_doi.startswith("10.48550")
            and row["version_guess"] in {"preprint", "accepted"}):
        reasons.append(f"{row['version_guess']} version for non-arXiv record DOI "
                       f"{row['record_doi']} (markers: {row['preprint_markers']})")
    return reasons


def check_identity(record, pdf_path, text, page_text=None):
    """Pure identity check; optional page_text supplies an exact two-page window."""
    title = normalise_title(record["title"])
    title_match = "Y" if title and title in normalise_title(text[:3000]) else "N"
    evidence = first_two_pages(text if page_text is None else page_text)
    record_doi = str(record.get("doi") or "").strip()
    canonical_doi = normalise_doi(record_doi)
    dois = find_dois(evidence)
    doi_match = ("absent" if not canonical_doi or not dois
                 else "Y" if canonical_doi in dois else "N")
    arxiv_ids, labels, markers = find_markers(evidence)
    version_doi_match = "Y" if canonical_doi in find_dois(version_front_matter(evidence)) else "absent"
    row = {
        "id": str(record["id"]).strip(),
        "pdf_path": str(pdf_path),
        "record_doi": record_doi,
        "title_match": title_match,
        "doi_in_text": "; ".join(dois),
        "doi_match": doi_match,
        "arxiv_id": "; ".join(arxiv_ids),
        "preprint_markers": "; ".join(markers),
        "version_guess": guess_version(labels, version_doi_match, canonical_doi),
    }
    row["flag"] = "CHECK" if check_reasons(row) else "OK"
    return row


def read_records(workbook_path):
    workbook = load_workbook(workbook_path, read_only=True, data_only=True)
    try:
        rows = workbook["fulltext_qa"].iter_rows(values_only=True)
        headers = [str(value or "").strip().casefold() for value in next(rows)]
        required = {"id", "title", "doi"}
        if not required.issubset(headers):
            raise ValueError(f"fulltext_qa missing columns: {sorted(required - set(headers))}")
        records = {}
        for values in rows:
            record = dict(zip(headers, values))
            record_id = str(record.get("id") or "").strip()
            if not record_id:
                continue
            if record_id in records:
                raise ValueError(f"Duplicate workbook ID: {record_id}")
            record["id"] = record_id
            records[record_id] = record
        return records
    finally:
        workbook.close()


def discover_pdfs(fulltext_dir):
    pdfs = {}
    for folder in (fulltext_dir, fulltext_dir / "recovered"):
        for pdf_path in sorted(folder.glob("*.pdf")):
            if pdf_path.stem in pdfs:
                print(f"Warning: {pdf_path.stem}: using {pdfs[pdf_path.stem]} "
                      f"instead of duplicate {pdf_path}", file=sys.stderr)
            else:
                pdfs[pdf_path.stem] = pdf_path
    return pdfs


def extract_pdf_text(pdf_path, two_pages=False):
    command = ["pdftotext", "-layout", "-enc", "UTF-8"]
    if two_pages:
        command.extend(["-f", "1", "-l", "2"])
    command.extend([str(pdf_path), "-"])
    # Decode explicitly: Windows subprocess text-reader threads can lose output
    # when pdftotext emits malformed UTF-8 (e.g. PDF font surrogate mappings).
    result = subprocess.run(command, capture_output=True, check=True, timeout=120)
    try:
        text = result.stdout.decode("utf-8")
    except UnicodeDecodeError:
        print(f"Warning: {pdf_path.name}: pdftotext emitted invalid UTF-8; "
              "replacing invalid byte sequences with U+FFFD", file=sys.stderr)
        text = result.stdout.decode("utf-8", errors="replace")
    return text.replace("\r\n", "\n").replace("\r", "\n")


def load_text(pdf_path, text_path):
    """Return full text, preserving cached bytes and writing only missing files."""
    if text_path.exists():
        try:
            return text_path.read_text(encoding="utf-8-sig")
        except UnicodeDecodeError:
            print(f"Warning: {text_path.name}: invalid UTF-8 cache; "
                  "replacing invalid byte sequences with U+FFFD in memory", file=sys.stderr)
            return text_path.read_text(encoding="utf-8-sig", errors="replace")
    text = extract_pdf_text(pdf_path)
    text_path.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive creation also protects a cache created concurrently.
    with text_path.open("x", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return text


def run_check():
    records = read_records(WORKBOOK)
    pdfs = discover_pdfs(FULLTEXT_DIR)
    for record_id in sorted(pdfs.keys() - records.keys()):
        print(f"Warning: PDF {record_id} has no fulltext_qa record; skipped", file=sys.stderr)
    rows, errors = [], 0
    for record_id in sorted(records.keys() & pdfs.keys()):
        pdf_path = pdfs[record_id]
        try:
            text = load_text(pdf_path, FULLTEXT_DIR / "text" / f"{record_id}.txt")
            page_text = (extract_pdf_text(pdf_path, two_pages=True)
                         if "\f" not in text else None)
        except (OSError, UnicodeError, subprocess.SubprocessError) as exc:
            detail = (exc.stderr.strip() if isinstance(exc, subprocess.CalledProcessError)
                      and exc.stderr else str(exc))
            if isinstance(detail, bytes):
                detail = detail.decode("utf-8", errors="replace")
            print(f"Error: {record_id}: text unavailable: {detail}", file=sys.stderr)
            text, page_text = "", None
            errors += 1
        rows.append(check_identity(records[record_id], pdf_path.relative_to(ROOT).as_posix(),
                                   text, page_text))
    output_path = FULLTEXT_DIR / f"identity_check_{date.today().isoformat()}.csv"
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    counts = Counter(row["flag"] for row in rows)
    print(f"Wrote {output_path.relative_to(ROOT).as_posix()} ({len(rows)} records)")
    print(f"OK: {counts['OK']}; CHECK: {counts['CHECK']}")
    checks = [row for row in rows if row["flag"] == "CHECK"]
    print("CHECK ids: " + (", ".join(row["id"] for row in checks) or "none"))
    for row in checks:
        print(f"{row['id']}: {'; '.join(check_reasons(row))}")
    return 1 if errors else 0


def selftest():
    from contextlib import redirect_stderr
    from io import StringIO
    from tempfile import TemporaryDirectory
    from unittest.mock import patch

    title = "AutoPentester: An LLM Agent-based Framework for Automated Pentesting"
    published_doi = "10.1109/trustcom66490.2025.00026"
    record = {"id": "R0057", "title": title, "doi": published_doi}

    # (a) Matching published DOI, including URL prefix/case/punctuation normalization.
    published = check_identity(record, "R0057.pdf",
                               f"{title}\nhttps://doi.org/{published_doi.upper()}.\fPage 2\f")
    assert (published["flag"], published["doi_match"], published["version_guess"]) == (
        "OK", "Y", "published"), published

    # (b) The real preprint-versus-published mismatch, even if a matching DOI appears.
    preprint_text = (f"{title}\narXiv:2510.05605v1 [cs.CR] 9 Apr 2026\n"
                     "This paper is submitted to TrustCom 2025 and may be revised "
                     "following the review process.\fPage 2\f")
    preprint = check_identity(record, "R0057.pdf", preprint_text)
    assert (preprint["flag"], preprint["version_guess"], preprint["arxiv_id"]) == (
        "CHECK", "preprint", "2510.05605v1"), preprint
    assert "may be revised" in preprint["preprint_markers"]
    assert check_identity(record, "R0057.pdf", f"{published_doi}\n" + preprint_text)[
        "flag"] == "CHECK"

    # (c) An arXiv stamp is consistent with an arXiv DOI, which need not be printed.
    arxiv_record = dict(record, doi="10.48550/arXiv.2510.05605")
    arxiv = check_identity(arxiv_record, "R0057.pdf", preprint_text)
    assert (arxiv["flag"], arxiv["doi_match"], arxiv["version_guess"]) == (
        "OK", "absent", "preprint"), arxiv

    # (d) Title mismatch and the raw 3,000-character boundary.
    mismatch = check_identity(record, "R0057.pdf", f"A different title\n{published_doi}\f")
    assert mismatch["title_match"] == "N" and mismatch["flag"] == "CHECK", mismatch
    assert check_identity(record, "R0057.pdf", "x" * 3000 + title)["title_match"] == "N"
    assert check_identity(dict(record, title=""), "R0057.pdf", published_doi)["flag"] == "CHECK"

    # (e) A different DOI is a mismatch; any matching DOI among several suffices.
    different = check_identity(record, "R0057.pdf", f"{title}\n10.1234/different.\f")
    assert different["doi_match"] == "N" and different["flag"] == "CHECK", different
    multiple = check_identity(record, "R0057.pdf", f"{title}\n10.1234/other; {published_doi}\f")
    assert multiple["doi_match"] == "Y" and len(multiple["doi_in_text"].split("; ")) == 2

    # Page-three references must not supply either a DOI or a version marker.
    limited = check_identity(record, "R0057.pdf",
                             f"{title}\fPage 2\f10.1234/other preprint arXiv:2510.05605v1")
    assert (limited["doi_match"], limited["version_guess"], limited["flag"]) == (
        "absent", "unknown", "OK"), limited
    assert limited["preprint_markers"] == ""
    # Publisher first-page references may cite arXiv IDs and preprint notices.
    publisher_references = check_identity(record, "R0057.pdf", (
        f"{title}\n{published_doi}\nAbstract\nPublisher abstract.\nReferences\n"
        "[1] Smith. A preprint, arXiv:2508.05674v2 [cs.CR], 2026.\n"
        "arXiv:2508.05674v2 [cs.CR] 9 Apr 2026\fPage 2\f"))
    assert (publisher_references["version_guess"], publisher_references["flag"],
            publisher_references["arxiv_id"]) == ("published", "OK", ""), publisher_references
    # A real standalone page-one stamp can follow the abstract in extracted order.
    stamped = check_identity(record, "R0057.pdf", (
        f"{title}\n{published_doi}\nAbstract\nAn abstract.\n"
        "arXiv:2508.05674v2 [cs.CR] 9 Apr 2026\fPage 2"))
    assert (stamped["version_guess"], stamped["arxiv_id"]) == (
        "preprint", "2508.05674v2"), stamped
    page_two_stamp = check_identity(record, "R0057.pdf", (
        f"{title}\n{published_doi}\f"
        "arXiv:2508.05674v2 [cs.CR] 9 Apr 2026\npreprint"))
    assert page_two_stamp["version_guess"] == "published", page_two_stamp
    reference_doi = check_identity(arxiv_record, "R0057.pdf", (
        f"{title}\nAbstract\nPublisher abstract.\nReferences\n"
        "[1] Related work. 10.48550/arXiv.2510.05605\f"))
    assert reference_doi["doi_match"] == "Y" and reference_doi["version_guess"] == "unknown"
    accepted = check_identity(record, "R0057.pdf",
                              f"{title}\narXiv:2510.05605v2 Accepted for\npublication; camera-ready")
    assert accepted["version_guess"] == "accepted" and accepted["flag"] == "CHECK", accepted
    assert check_identity(record, "R0057.pdf", f"{title}\nunder\nreview")[
        "version_guess"] == "preprint"
    assert check_identity(record, "R0057.pdf", f"{title}\nPreprint")["flag"] == "CHECK"
    assert check_identity(dict(record, doi=None), "R0057.pdf", preprint_text)["flag"] == "OK"
    assert normalise_title("An E\ufb03cient\nAGENT-based Framework") == (
        normalise_title("An Efficient Agent based Framework"))
    assert normalise_title("CYBER-\nSECURITY FourLayer") == normalise_title("Cybersecurity Four-Layer")
    assert find_dois("(10.1234/abc(1)). DOI:10.1234/ABC(1); ") == ["10.1234/abc(1)"]

    # Malformed pdftotext output must not lose the document on Windows.
    raw_result = subprocess.CompletedProcess([], 0, stdout=b"Title \xed\xa0\x80\f", stderr=b"")
    with patch.object(subprocess, "run", return_value=raw_result) as command:
        with redirect_stderr(StringIO()):
            extracted = extract_pdf_text(Path("R0057.pdf"), two_pages=True)
    assert extracted.startswith("Title ") and "\ufffd" in extracted and extracted.endswith("\f")
    assert command.call_args.args[0] == [
        "pdftotext", "-layout", "-enc", "UTF-8", "-f", "1", "-l", "2", "R0057.pdf", "-"]

    # Test missing-cache creation and preservation of both valid and invalid caches.
    with TemporaryDirectory(prefix="identity_check_") as temporary:
        folder = Path(temporary)
        pdf = folder / "R0057.pdf"
        pdf.touch()
        text_path = folder / "text" / "R0057.txt"
        with patch.object(sys.modules[__name__], "extract_pdf_text", return_value=preprint_text):
            assert load_text(pdf, text_path) == preprint_text
        original = text_path.read_bytes()
        with patch.object(sys.modules[__name__], "extract_pdf_text",
                          side_effect=AssertionError("Valid cache must be reused")):
            assert load_text(pdf, text_path) == preprint_text
        assert text_path.read_bytes() == original
        text_path.write_bytes(b"invalid UTF-8: \xff")
        with patch.object(sys.modules[__name__], "extract_pdf_text",
                          side_effect=AssertionError("Existing cache must be preserved")):
            with redirect_stderr(StringIO()):
                assert load_text(pdf, text_path) == "invalid UTF-8: \ufffd"
        assert text_path.read_bytes() == b"invalid UTF-8: \xff"
        recovered = folder / "recovered"
        recovered.mkdir()
        (recovered / "R0057.pdf").touch()
        (recovered / "R0001.pdf").touch()
        with redirect_stderr(StringIO()):
            discovered = discover_pdfs(folder)
        assert len(discovered) == 2 and discovered["R0057"] == pdf
    print("selftest ok")


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--selftest", action="store_true", help="Run assert-based offline tests")
    args = parser.parse_args(argv)
    if args.selftest:
        selftest()
        return 0
    return run_check()


if __name__ == "__main__":
    raise SystemExit(main())
