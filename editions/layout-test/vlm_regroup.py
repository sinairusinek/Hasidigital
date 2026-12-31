"""Regroup lines into regions with a vision model: for the pages YOLO boxes handle worst (title page, approbations,
opening pages with ornaments, large type, two columns), where retagging boxes (vlm_relabel.py) is not enough.

The model sees the page with every Kraken line outlined and numbered, the current grouping, and the book note, and
answers which lines form each region and its tag. Lines are kept as they are (Kraken's lines are good); only their
grouping and tags change. Region boxes are then the union of their lines; reading order comes from rules.reading_order.
Claude through `claude -p` on the Max plan, never the API.

    python vlm_regroup.py DOCID PAGES [--model opus] [--src layout] [--out layout-regroup]
PAGES like 1-8,12. Reads ~/Documents/Hasidigital-data/books/DOCID/<src>/NNNN.xml, writes <out>/NNNN.xml.
Answers are cached in ~/Documents/Hasidigital-data/vlm/regroup-*.json.
"""
import json, re, sys
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import cv2
import numpy as np
from vlm_relabel import ask, DEFS, CACHE, TAGS
from rules import page_xml

DATA = Path.home() / "Documents/Hasidigital-data"


def read_lines(f):
    """[(region_index, tag, poly, baseline)], W, H from one of our PAGE files."""
    root = ET.parse(f).getroot(); ns = root.tag.split("}")[0][1:]; q = lambda t: f"{{{ns}}}{t}"
    pts = lambda el: np.array([list(map(int, xy.split(","))) for xy in el.get("points").split()]) if el is not None else None
    out = []
    for k, r in enumerate(root.iter(q("TextRegion"))):
        m = re.search(r"type:([\w-]+)", r.get("custom", "")); tag = m.group(1) if m else "main-text"
        for l in r.iter(q("TextLine")):
            out.append((k, tag, pts(l.find(q("Coords"))), pts(l.find(q("Baseline")))))
    pg = root.find(q("Page"))
    return out, int(pg.get("imageWidth")), int(pg.get("imageHeight"))


def numbered_lines(img, key, lines, W):
    """Page image with each line outlined (colour by current region) and numbered at its right end; long side 2000 px."""
    im = cv2.imread(str(img)); r = 2000 / max(im.shape[:2]); im = cv2.resize(im, None, fx=r, fy=r)
    s = im.shape[1] / W
    pal = [(0, 0, 220), (0, 140, 0), (200, 0, 0), (0, 120, 200), (160, 0, 160), (0, 160, 160)]
    for i, (k, _, p, _) in enumerate(lines, 1):
        c = pal[k % len(pal)]; q = (p * s).astype(int)
        x0, y0, x1, y1 = q[:, 0].min(), q[:, 1].min(), q[:, 0].max(), q[:, 1].max()
        cv2.rectangle(im, (x0, y0), (x1, y1), c, 2)
        lab = str(i); tw = 14 * len(lab) + 8
        cv2.rectangle(im, (x1 + 2, y0), (x1 + 2 + tw, y0 + 24), c, -1)
        cv2.putText(im, lab, (x1 + 5, y0 + 19), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    f = CACHE / "img" / f"{key}.jpg"; cv2.imwrite(str(f), im, [cv2.IMWRITE_JPEG_QUALITY, 85]); return f


def ask_groups(key, img, lines, W, H, note, model):
    f = CACHE / f"regroup-{key}-{model}.json"
    if not f.exists():
        now = {}
        for i, (k, t, _, _) in enumerate(lines, 1): now.setdefault((k, t), []).append(i)
        cur = "\n".join(f"- {t}: lines {', '.join(map(str, ids))}" for (k, t), ids in now.items())
        out = ask(f"""Read the image. It is a page of a printed Hebrew book (right to left). An automatic tool found the text
lines and outlined each one, with its number in a small box at the line's right end. It also grouped the lines into
regions and tagged them; the grouping and tags are often wrong, above all on title pages, approbations and opening pages.

Group the lines into regions as a careful editor would, and tag each region.
- A region is one block: one paragraph of main text, one heading (all its lines), one running head, one page number,
  one catch-word, one block of footnotes. On a title page, each separate block of print is its own region: the book
  title, the subtitle, the description paragraph, the author's names, the place and year, the printer's imprint,
  a foreign-language (German/Latin-letter) imprint. Use "heading" for title-page blocks other than running prose.
- Lines of two columns never share a region. A heading never shares a region with the paragraph under it.
- Large opening words that run on into the paragraph belong to the paragraph.
- Put a line under "none" if it holds no printed text of the book: ornaments, stamps, library marks, the
  "hebrewbooks.org" scanning notice, stains.
- Keep regions in reading order (top to bottom, columns right to left), lines inside each in reading order.
- Every line number must appear exactly once.
- If you see printed text that has no outlined line at all, describe it under "missing" (a few words each).

{DEFS}

What we know about this book:
{note}

Current grouping (often wrong):
{cur}

Answer with JSON only, e.g. {{"regions": [{{"tag": "heading", "lines": [1, 2]}}, {{"tag": "main-text", "lines": [3, 4, 5]}}],
"none": [6], "missing": ["the large title word at the top"]}}""", [numbered_lines(img, key, lines, W)], model)
        m = re.search(r"\{.*\}", out, re.S)
        if not m: raise RuntimeError("no JSON in answer: " + out[:200])
        json.loads(m.group(0)); f.write_text(m.group(0))
    return json.loads(f.read_text())


def regroup(lines, ans):
    """Regions [(tag, box, [(poly, baseline)])] from the answer; lines it leaves out keep their old region and tag."""
    seen, regions = set(), []
    for g in ans.get("regions", []):
        ids = [i for i in g.get("lines", []) if isinstance(i, int) and 1 <= i <= len(lines) and i not in seen]
        if not ids or g.get("tag") not in TAGS or g["tag"] == "none": continue
        seen.update(ids); regions.append([g["tag"], [lines[i - 1] for i in ids]])
    seen.update(i for i in ans.get("none", []) if isinstance(i, int))
    left = {}
    for i, l in enumerate(lines, 1):
        if i not in seen: left.setdefault((l[0], l[1]), []).append(l)
    regions += [[t, ls] for (k, t), ls in left.items()]
    out = []
    for t, ls in regions:
        q = np.vstack([l[2] for l in ls])
        out.append((t, (q[:, 0].min(), q[:, 1].min(), q[:, 0].max(), q[:, 1].max()), [(l[2], l[3]) for l in ls]))
    return out, len(left)


def pages_arg(s):
    out = []
    for part in s.split(","):
        a, _, b = part.partition("-"); out += range(int(a), int(b or a) + 1)
    return out


def main():
    doc, pages = sys.argv[1], pages_arg(sys.argv[2])
    opt = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
    model, src, dst = opt("--model", "opus"), opt("--src", "layout"), opt("--out", "layout-regroup")
    base = DATA / "books" / doc; (base / dst).mkdir(exist_ok=True)
    note = (base / "book-note.txt").read_text() if (base / "book-note.txt").exists() else "(no note)"

    def one(n):
        lines, W, H = read_lines(base / src / f"{n:04d}.xml")
        try: ans = ask_groups(f"{doc}_{n:04d}", base / "img" / f"{n:04d}.jpg", lines, W, H, note, model)
        except Exception as e: return n, f"failed: {e}"
        regions, kept = regroup(lines, ans)
        (base / dst / f"{n:04d}.xml").write_text(page_xml(regions, W, H, f"{n:04d}.jpg"))
        return n, f"{len(lines)} lines → {len(regions)} regions ({', '.join(t for t, _, _ in regions)}); none {ans.get('none', [])}; " \
                  f"unassigned {kept}; missing {ans.get('missing', [])}"
    with ThreadPoolExecutor(4) as ex:
        for n, msg in ex.map(one, pages): print(n, msg, flush=True)


if __name__ == "__main__":
    main()
