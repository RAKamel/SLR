"""T1.8: derive the PRISMA flow counts from the record-level data (Revision 1).

  py -3 -P scripts\\build_flow.py --selftest
  py -3 -P scripts\\build_flow.py            writes data/screening/record_status.csv and
                                             updates the count keys of data/prisma_counts.json

Sources of truth, one decision per record:
  title/abstract : the author's blind screens (rescreen_v2.xlsx, rescreen_v3.xlsx) + the overrides below
  full text      : extraction_v2.xlsx, sheet fulltext_qa
Then run scripts\\prisma.py to check the arithmetic and redraw the figure.
"""
import csv, json, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DUPLICATES = {"R0697": "R0499"}            # dedup miss found in T1.6 (author decision 2026-11-05)
TA_OVERRIDE = {"R0499": "include",         # decided in T1.3
               "R0210": "include", "R0223": "include",  # author 2026-11-07: re-judge at full text
               "R0001": "include"}                     # author 2026-11-12: same rule
COMPANIONS = {"R0712": "R0276"}            # report family (author decision 2026-11-12)
EC_LABEL = {
    "EC1": "EC1: no LLM / foundation-model component",
    "EC2": "EC2: LLM used only as a classifier, detector or text generator (not agentic)",
    "EC3": "EC3: primary topic is the security of LLMs/agents themselves",
    "EC4": "EC4: not a cybersecurity-operations task",
    "EC5": "EC5: not peer-reviewed, not a paper, or not in English",
}


def stage(rec_id, ta, ft):
    """ta: include/maybe/exclude; ft: (retrieved, decision, ec) or None -> (stage, reason)."""
    if rec_id in DUPLICATES:
        return "duplicate", DUPLICATES[rec_id]
    ta = TA_OVERRIDE.get(rec_id, ta)
    if ta == "exclude":
        return "excluded_ta", ""
    if ta not in ("include", "maybe"):
        raise ValueError(f"{rec_id}: no title/abstract decision ({ta!r})")
    if ft is None:
        raise ValueError(f"{rec_id}: sent to full text but has no fulltext_qa row")
    retrieved, decision, ec = ft
    if retrieved != "Y":
        return "not_retrieved", ""
    if decision == "include":
        return "included", ""
    if decision == "exclude" and ec in EC_LABEL:
        return "excluded_ft", ec
    raise ValueError(f"{rec_id}: retrieved but undecided ({decision!r}, {ec!r})")


def counts(status):
    """status: {id: (channel, stage, reason)} -> the count keys of prisma_counts.json."""
    def n(ch, *stages):
        return sum(1 for c, s, _ in status.values() if c == ch and s in stages)

    def reasons(ch):
        k = Counter(r for c, s, r in status.values() if c == ch and s == "excluded_ft")
        return {EC_LABEL[e]: k[e] for e in sorted(k)}

    sought = ("not_retrieved", "excluded_ft", "included")
    included = [i for i, (_, s, _) in status.items() if s == "included"]
    return {
        "screened": n("database", "excluded_ta", *sought),
        "excluded_title_abstract": n("database", "excluded_ta"),
        "sought_for_retrieval": n("database", *sought),
        "not_retrieved": n("database", "not_retrieved"),
        "assessed_full_text": n("database", "excluded_ft", "included"),
        "excluded_full_text_reasons": reasons("database"),
        "citation_searching_sought": n("citation", *sought),
        "citation_searching_not_retrieved": n("citation", "not_retrieved"),
        "citation_searching_assessed": n("citation", "excluded_ft", "included"),
        "citation_searching_excluded_reasons": reasons("citation"),
        "included": len(included),
        "included_studies": len(included) - sum(1 for i in included if i in COMPANIONS),
        "_extra_duplicates": {ch: n(ch, "duplicate") for ch in ("database", "citation")},
        "_citation_screened": n("citation", "excluded_ta", *sought),
    }


def selftest():
    assert stage("R0697", "exclude", None) == ("duplicate", "R0499")
    assert stage("R0210", "exclude", ("Y", "include", None)) == ("included", "")
    assert stage("X1", "exclude", ("Y", "include", None)) == ("excluded_ta", "")
    assert stage("X2", "maybe", ("N", None, "EC6")) == ("not_retrieved", "")
    assert stage("X3", "include", ("Y", "exclude", "EC2")) == ("excluded_ft", "EC2")
    for bad in (("X4", "include", None), ("X5", None, None), ("X6", "include", ("Y", None, None))):
        try:
            stage(*bad)
            raise AssertionError(bad)
        except ValueError:
            pass
    st = {"A": ("database", "included", ""), "R0712": ("database", "included", ""),
          "B": ("database", "excluded_ft", "EC2"), "C": ("database", "not_retrieved", ""),
          "D": ("database", "excluded_ta", ""), "E": ("citation", "included", ""),
          "R0697": ("database", "duplicate", "R0499")}
    c = counts(st)
    assert c["screened"] == 5 and c["sought_for_retrieval"] == 4 and c["assessed_full_text"] == 3
    assert c["included"] == 3 and c["included_studies"] == 2 and c["_extra_duplicates"]["database"] == 1
    assert c["screened"] == c["excluded_title_abstract"] + c["sought_for_retrieval"]
    print("build_flow selftest OK")


def sheet(path, name):
    import openpyxl
    it = openpyxl.load_workbook(path, read_only=True)[name].iter_rows(values_only=True)
    head = [str(h) if h is not None else "" for h in next(it)]
    return [dict(zip(head, r)) for r in it if r and r[0] is not None]


def main():
    corpus = {r["id"]: r["channel"].replace("citation_searching", "citation") for r in sheet(ROOT / "data/screening/corpus.xlsx", "corpus")}
    assert len(corpus) == 784 and set(corpus.values()) == {"database", "citation"}, Counter(corpus.values())
    ta = {}
    for f in ("rescreen_v2.xlsx", "rescreen_v3.xlsx"):
        for r in sheet(ROOT / "data/screening" / f, "rescreen"):
            key = next(k for k in r if k.startswith("decision"))
            assert r["id"] not in ta, r["id"]
            ta[r["id"]] = (r[key] or "").strip().lower()
    ft = {r["id"]: (r["retrieved (Y/N)"], r["ft_decision (include/exclude)"], r["ft_ec_code"])
          for r in sheet(ROOT / "data/extraction/extraction_v2.xlsx", "fulltext_qa")}
    status = {}
    for rec_id, channel in corpus.items():
        s, why = stage(rec_id, ta.get(rec_id), ft.get(rec_id))
        status[rec_id] = (channel, s, why)
    c = counts(status)

    out = ROOT / "data/screening/record_status.csv"
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "channel", "stage", "reason"])
        for rec_id in sorted(status):
            w.writerow([rec_id, *status[rec_id]])

    pj = ROOT / "data/prisma_counts.json"
    d = json.loads(pj.read_text(encoding="utf-8"))
    extra = c.pop("_extra_duplicates")
    cit_screened = c.pop("_citation_screened")
    # Records first screened as unique but later found to be duplicates move to "removed before screening".
    base_db, base_cit = 263, 25  # as exported 2026-10-29
    d["duplicates_removed"] = base_db + extra["database"]
    d["citation_searching_removed_before_screening"]["duplicates of database records"] = base_cit + extra["citation"]
    d.update(c)
    d["_status_revision1"] = ("Derived by scripts/build_flow.py from the author's title/abstract screens "
                              "(rescreen_v2/v3) and fulltext_qa in extraction_v2.xlsx. 'included' counts "
                              "reports; 'included_studies' counts studies (report families merged).")
    pj.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    identified = sum(d["identified_by_db"].values())
    assert identified - d["duplicates_removed"] - d["other_removed_before_screening"] == c["screened"], c["screened"]
    cit_removed = sum(d["citation_searching_removed_before_screening"].values())
    assert d["identified_citation_searching"] - cit_removed == cit_screened, cit_screened
    print(json.dumps({**c, "citation_screened": cit_screened,
                      "citation_excluded_ta": cit_screened - c["citation_searching_sought"]}, indent=1))
    print("wrote", out, "and", pj)


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
