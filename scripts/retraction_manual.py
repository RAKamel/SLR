"""T1.10: resolve the records retraction_check.py could not check by DOI (no_doi / not_found).

For each one: find the work by title on OpenAlex and Crossref (normalised-title match only), then read
OpenAlex `is_retracted` and Crossref `update-to`/`updated-by` retraction notices. Writes the evidence URL per record.
Rami spot-checks 5 rows by hand; rows with verdict `unresolved` need a manual publisher-page look.

  py -3 -P scripts\retraction_manual.py [--selftest]
"""
import csv, datetime, re, sys, time
from pathlib import Path
import requests

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data/screening/retraction_check_2026-10-30.csv"
TODAY = datetime.date.today().isoformat()
OUT = ROOT / f"data/screening/retraction_manual_{TODAY}.csv"
H = {"User-Agent": "DAI701-SLR retraction check"}


def norm(t):
    t = re.split(r";\s*\[", t or "")[0]  # drop the bracketed translated title Scopus appends
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()


def get(url, **params):
    for i in range(3):
        try:
            r = requests.get(url, params=params, headers=H, timeout=60)
            if r.status_code == 200:
                return r.json()
        except requests.RequestException:
            pass
        time.sleep(2 ** i)
    return None


def openalex(title, doi):
    if doi:
        w = get(f"https://api.openalex.org/works/doi:{doi}")
        if w:
            return w
    j = get("https://api.openalex.org/works", search=norm(title), per_page=10)
    for w in (j or {}).get("results", []):
        if norm(w.get("title")) == norm(title):
            return w


def crossref(title, doi):
    if doi:
        j = get(f"https://api.crossref.org/works/{doi}")
        if j:
            return j["message"]
    j = get("https://api.crossref.org/works", **{"query.bibliographic": norm(title), "rows": 10})
    for m in ((j or {}).get("message") or {}).get("items", []):
        if norm((m.get("title") or [""])[0]) == norm(title):
            return m


def cr_retracted(m):
    notes = (m.get("update-to") or []) + (m.get("updated-by") or [])
    return any("retract" in (n.get("type") or "").lower() for n in notes) or (m.get("type") == "retraction")


def verdict(oa_ret, cr_ret, found):
    if oa_ret or cr_ret:
        return "RETRACTED"
    return "not_retracted" if found else "unresolved"


def main():
    rows = [r for r in csv.DictReader(open(SRC, encoding="utf-8-sig")) if r["status"] in ("no_doi", "not_found")]
    assert len(rows) == 27, len(rows)
    out = []
    for r in rows:
        w, m = openalex(r["title"], r["doi"]), crossref(r["title"], r["doi"])
        oa_ret = bool(w and w.get("is_retracted"))
        cr_ret = bool(m and cr_retracted(m))
        doi = (w or {}).get("doi", "") or (("https://doi.org/" + m["DOI"]) if m else "")
        ev = doi or (w or {}).get("id", "")
        out.append({"id": r["id_at_check"], "title": r["title"], "status_before": r["status"],
                    "match_doi": doi, "match_title": (w or {}).get("title") or ((m or {}).get("title") or [""])[0],
                    "openalex_is_retracted": oa_ret if w else "", "crossref_retraction": cr_ret if m else "",
                    "verdict": verdict(oa_ret, cr_ret, bool(w or m)), "evidence_url": ev, "checked_on": TODAY})
        print(out[-1]["id"], out[-1]["verdict"], ev)
        time.sleep(0.3)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=list(out[0]))
        wr.writeheader(); wr.writerows(out)
    print({v: sum(o["verdict"] == v for o in out) for v in ("RETRACTED", "not_retracted", "unresolved")}, "->", OUT.name)


def selftest():
    assert norm("CYBENCH: A Framework") == norm("Cybench -- a framework")
    assert norm("Review on X; [卫星网络]") == "review on x"
    assert cr_retracted({"updated-by": [{"type": "retraction"}]})
    assert not cr_retracted({"update-to": [{"type": "correction"}]})
    assert verdict(False, False, False) == "unresolved" and verdict(True, False, True) == "RETRACTED"
    print("selftest ok")


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
