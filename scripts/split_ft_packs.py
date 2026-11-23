"""T1.12: split agy batch outputs (=====BEGIN id===== ... =====END id=====) into data/extraction/packs/<id>.md
(or <id>_ft.md if <id>.md already exists). Never overwrites an existing pack, except a previous *_ft.md / T1.12 pack
written by this script (tracked in data/screening/ai_screening/ft3_agy/written.txt)."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = ROOT / "data/screening/ai_screening/ft3_agy"
PACKS = ROOT / "data/extraction/packs"
LOG = BASE / "written.txt"


def split(text):
    out = {}
    for m in re.finditer(r"^=====BEGIN (R\d{4})=====\s*\n(.*?)^=====END \1=====", text, re.S | re.M):
        out[m.group(1)] = m.group(2).strip() + "\n"
    return out


def main(only=None):
    mine = set(LOG.read_text().split()) if LOG.exists() else set()
    done = []
    ap = BASE.parent
    for d in sorted(list(BASE.glob("s??")) + list((ap / "ft3_agy_b2").glob("s??")) + list((ap / "ft3_agy_r3").glob("s??")) + list((ap / "ft3_agy_rerun").glob("R????"))):
        f = d / "last.txt"
        if not f.exists():
            continue
        for i, body in split(f.read_text(encoding="utf-8", errors="replace")).items():
            if only and i not in only:
                continue
            tgt = PACKS / f"{i}.md"
            if tgt.exists() and tgt.name not in mine:
                tgt = PACKS / f"{i}_ft.md"
            tgt.write_text(body, encoding="utf-8")
            mine.add(tgt.name)
            done.append(tgt.name)
    LOG.write_text("\n".join(sorted(mine)), encoding="utf-8")
    print(len(done), "packs written:", " ".join(done))


if __name__ == "__main__":
    main(set(sys.argv[1:]) or None)
