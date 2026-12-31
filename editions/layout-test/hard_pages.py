"""Pages that YOLO boxes handle badly and that go to gemini_layout.py instead: title pages and other front or back
matter, and pages without ordinary running text. Read from each book's flags.tsv (run_layout.py).

A page is hard when
- it is one of the book's first 6 or last 3 pages AND looks unusual: no running head, no main text, a tall heading,
  large print inside main text, a heading with no lines, or >= 100 letters outside every box; or
- anywhere in the book: no main text, or >= 100 letters outside every box;
and it has more than 3 lines. Each book's first page with more than 3 lines (normally the title page) is always
included, flagged or not. Blank or near-blank pages are never included (blank and near-blank pages, e.g. empty pages padding a scan, are left out: 176 of the
first 291 candidates were such pages).

    python hard_pages.py > hard-pages.tsv        (docId, pageNr, why)
"""
import csv, re
from pathlib import Path

BOOKS = Path.home() / "Documents/Hasidigital-data/books"
ODD = ("no running-head", "no main-text", "tall heading", "large print inside main text", "heading without lines")


def outside(f):
    m = re.search(r"text outside boxes \((\d+)", f); return bool(m and int(m.group(1)) >= 100)


def main():
    print("docId\tpageNr\twhy")
    for d in sorted(p.name for p in BOOKS.iterdir() if (p / "uploaded.txt").exists()):
        rows = list(csv.DictReader(open(BOOKS / d / "flags.tsv"), delimiter="\t")); n = len(rows)
        first = True
        for i, r in enumerate(rows):
            f = r["flags"] or ""
            x = BOOKS / d / "layout" / f"{int(r['pageNr']):04d}.xml"
            if not x.exists() or x.read_text().count("<TextLine") <= 3: continue
            if first:
                first = False; print(f"{d}\t{r['pageNr']}\tfirst page with text (title page?): {f}"); continue
            if (i < 6 or i >= n - 3) and (any(s in f for s in ODD) or outside(f)):
                print(f"{d}\t{r['pageNr']}\tedge page: {f}")
            elif "no main-text" in f or outside(f):
                print(f"{d}\t{r['pageNr']}\t{f}")


if __name__ == "__main__":
    main()
