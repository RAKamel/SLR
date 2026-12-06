"""Append BibTeX entries for included studies (final_codes) that are missing from paper/included_studies.bib.

  py -3 -P -X utf8 scripts\\fetch_included_bib.py
With a DOI: the entry is the DOI registrar's own BibTeX (doi.org content negotiation, as for the first 60 entries);
the key is rewritten to R####_<registrar key>. Without a DOI: built from the Scopus export record in
data/screening/corpus.xlsx (authors, title, year, venue), marked note={Metadata from Scopus export}.
Nothing is written from memory; records that fail are listed and left out.
"""
import re, sys, time, urllib.request
from pathlib import Path
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
BIB = ROOT / "paper/included_studies.bib"
UA = "Mozilla/5.0 (compatible; slr-bibtex-fetch/1.0)"


def doi_bibtex(doi):
    req = urllib.request.Request(f"https://doi.org/{doi}", headers={"Accept": "application/x-bibtex", "User-Agent": UA})
    err = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                body = r.read().decode("utf-8").strip()
            if body.startswith("@"):
                return body
            err = "response is not BibTeX"
        except Exception as e:  # noqa: BLE001
            err = e
        time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"{doi}: {err}")


def scopus_entry(rid, rec):
    authors = " and ".join(a.strip() for a in rec["authors"].split(";"))
    surname = re.sub(r"[^A-Za-z]", "", rec["authors"].split(";")[0].split()[0]) or "Anon"
    kind = "inproceedings" if "onference" in (rec["doc_type"] or "") else "article"
    venue_field = "booktitle" if kind == "inproceedings" else "journal"
    return (f"@{kind}{{{rid}_{surname}_{rec['year']}, title={{{rec['title']}}}, author={{{authors}}}, "
            f"{venue_field}={{{rec['venue']}}}, year={{{rec['year']}}}, note={{Metadata from Scopus export}} }}")


def main():
    src = BIB.read_text(encoding="utf-8-sig")
    have = set(re.findall(r"@\w+\{(R\d+)_", src))
    wb = load_workbook(ROOT / "data/extraction/extraction_v2.xlsx", read_only=True)
    inc = [r[0] for r in wb["final_codes"].iter_rows(min_row=2, values_only=True) if r[0]]
    doi = {r[0]: r[3] for r in wb["fulltext_qa"].iter_rows(min_row=2, values_only=True) if r[0]}
    cw = load_workbook(ROOT / "data/screening/corpus.xlsx", read_only=True)["corpus"]
    rows = cw.iter_rows(values_only=True)
    hdr = next(rows)
    corpus = {r[0]: dict(zip(hdr, r)) for r in rows if r[0]}
    missing = sorted(set(inc) - have)
    out, failed = [], []
    for rid in missing:
        try:
            if doi.get(rid):
                body = doi_bibtex(doi[rid])
                body = re.sub(r"^(@\w+\{)", lambda m: m[1] + rid + "_", body, count=1)
            else:
                body = scopus_entry(rid, corpus[rid])
            out.append(body)
            print("ok", rid)
        except Exception as e:  # noqa: BLE001
            failed.append((rid, str(e)))
            print("FAIL", rid, e)
        time.sleep(0.5)
    if out:
        with BIB.open("a", encoding="utf-8", newline="\n") as f:
            f.write("\n\n" + "\n\n".join(out) + "\n")
    print(f"appended {len(out)}; failed {len(failed)}: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
