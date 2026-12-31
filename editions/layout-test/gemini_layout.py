"""Layout for hard pages (title pages, front matter) from Gemini's boxes, fitted to the ink by our own code.

Gemini returns one rough box per block of print, with a tag and the text it reads. Then, without any model:
- each box shrinks to the ink inside it (Otsu threshold, specks ignored);
- Kraken's lines (from <src>/NNNN.xml) go to the block holding their centre, clipped to the block's width;
- a block with ink but no Kraken line gets lines cut from its ink rows (the big title words Kraken misses);
- blocks tagged "none" (stamps, ornaments, the hebrewbooks.org notice) are dropped with their lines.
Reading order and PAGE XML come from rules.page_xml. Paid API: run only on a few pages, after a pilot.

    python gemini_layout.py DOCID:PAGE [DOCID:PAGE ...] [--model gemini-3.8-flash] [--src layout] [--out layout-gemini]
Answers are cached in ~/Documents/Hasidigital-data/vlm/gemini-layout-*.json, token counts in usage.tsv beside them.
"""
import json, re, sys, time
import xml.etree.ElementTree as ET
from pathlib import Path
import cv2
import numpy as np
from rules import page_xml
from vlm_relabel import DEFS, CACHE

DATA = Path.home() / "Documents/Hasidigital-data"
TAGS = ["main-text", "heading", "imprint", "running-head", "page-number", "catch-word", "footnote", "none"]

PROMPT = f"""This is a page of a printed Hebrew book (right to left), often a title page or front matter.
Find every block of print and give one box for each, with its tag and its text.
- A block is one paragraph of running text, one heading or title line group, one running head, one page number, one
  catch-word, one block of footnotes. On a title page each separately set group is its own block: the word ספר, the
  book title, the subtitle, the description paragraph, the year line, the place, the printer's imprint, and each
  foreign-language (Latin or Cyrillic letter) imprint line group.
- Tag "imprint": the publication details of a title page (or its back): place and year of printing, the printer or
  press, the publisher, "printed at the expense of", censorship and reprint notices, and every foreign-language
  (Latin or Cyrillic letter) imprint, even when it repeats the book's title.
- Tag "heading": the word ספר, the book title, the subtitle, the author's names and titles. A running prose
  paragraph (the book's description) is "main-text".
- Tag "none": library stamps, ornaments and borders, the scanning notice (הועתק והוכנס לאינטרנט / www.hebrewbooks.org /
  ע"י חיים תשס"ד), stains.
- Boxes must not overlap. Draw each box tightly around its print.

{DEFS}

- imprint: publication details on a title page (place, year, printer, publisher, foreign-language imprint).

Answer with JSON only: a list of {{"box_2d": [ymin, xmin, ymax, xmax], "tag": "...", "text": "..."}}, coordinates
on a 0-1000 grid of the image, blocks in reading order."""


def ask_gemini(key, img, model):
    f = CACHE / f"gemini-layout-v2-{key}-{model}.json"  # v2: imprint tag
    if f.exists(): return json.loads(f.read_text())
    from google import genai
    from google.genai import types
    client = genai.Client()
    # a fixed answer schema: free JSON broke on Hebrew abbreviations (מו"ה) left unescaped in "text"
    schema = types.Schema(type="ARRAY", items=types.Schema(type="OBJECT", required=["box_2d", "tag", "text"], properties={
        "box_2d": types.Schema(type="ARRAY", items=types.Schema(type="INTEGER")),
        "tag": types.Schema(type="STRING", enum=TAGS), "text": types.Schema(type="STRING")}))
    err = None
    for _ in range(3):  # an empty or broken answer is asked again (each try is billed)
        t0 = time.time()
        r = client.models.generate_content(model=model, contents=[
            types.Part.from_bytes(data=Path(img).read_bytes(), mime_type="image/jpeg"), PROMPT],
            config=types.GenerateContentConfig(response_mime_type="application/json", response_schema=schema, temperature=0))
        u = r.usage_metadata
        with open(CACHE / "usage.tsv", "a") as uf:
            uf.write(f"{key}\t{model}\t{u.prompt_token_count}\t{u.candidates_token_count or 0}\t{getattr(u, 'thoughts_token_count', 0) or 0}\t{time.time() - t0:.0f}s\n")
        try:
            blocks = json.loads(r.text)
            f.write_text(json.dumps(blocks, ensure_ascii=False, indent=1)); return blocks
        except Exception as e: err = e
    raise RuntimeError(f"no usable JSON after 3 tries: {err}")


def read_lines(f):
    root = ET.parse(f).getroot(); ns = root.tag.split("}")[0][1:]; q = lambda t: f"{{{ns}}}{t}"
    pts = lambda el: np.array([list(map(int, xy.split(","))) for xy in el.get("points").split()]) if el is not None else None
    lines = [(pts(l.find(q("Coords"))), pts(l.find(q("Baseline")))) for l in root.iter(q("TextLine"))]
    pg = root.find(q("Page")); return lines, int(pg.get("imageWidth")), int(pg.get("imageHeight"))


def ink_mask(img, W, H):
    g = cv2.imread(str(img), cv2.IMREAD_GRAYSCALE); g = cv2.resize(g, (W, H))
    _, b = cv2.threshold(g, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    n, lab, st, _ = cv2.connectedComponentsWithStats(b, 8)
    keep = np.zeros(n, bool); keep[1:] = st[1:, cv2.CC_STAT_AREA] >= max(12, W * H // 400000)  # drop specks
    return keep[lab]


def fit(box, ink, W, H, pad=0.01):
    """The box grown by pad, then shrunk to the ink inside it; None if it holds no ink."""
    y0, x0, y1, x1 = box
    X0, X1 = int(max(0, (x0 / 1000 - pad) * W)), int(min(W, (x1 / 1000 + pad) * W))
    Y0, Y1 = int(max(0, (y0 / 1000 - pad) * H)), int(min(H, (y1 / 1000 + pad) * H))
    ys, xs = np.nonzero(ink[Y0:Y1, X0:X1])
    if len(xs) < 20: return None
    return X0 + xs.min(), Y0 + ys.min(), X0 + xs.max(), Y0 + ys.max()


def row_lines(b, ink):
    """Lines from the ink rows of a block with no Kraken line: one per band of inked rows."""
    x0, y0, x1, y1 = b; prof = ink[y0:y1 + 1, x0:x1 + 1].sum(1) > 2
    out, start = [], None
    for i, on in enumerate(list(prof) + [False]):
        if on and start is None: start = i
        if not on and start is not None:
            if i - start >= 6:
                a, c = y0 + start, y0 + i - 1; base = int(a + 0.85 * (c - a))
                out.append((np.array([[x0, a], [x1, a], [x1, c], [x0, c]]), np.array([[x0, base], [x1, base]])))
            start = None
    return out


def build(blocks, lines, ink, W, H):
    regs, dropped, made = [], [], 0
    fitted = [(b.get("tag") or b.get("label"), fit(b["box_2d"], ink, W, H), b.get("text", "")) for b in blocks if len(b.get("box_2d", [])) == 4]
    owner = {}
    for i, (p, bl) in enumerate(lines):
        cx, cy = p[:, 0].mean(), p[:, 1].mean()
        hits = [k for k, (t, b, _) in enumerate(fitted) if b and b[0] - 5 <= cx <= b[2] + 5 and b[1] - 5 <= cy <= b[3] + 5]
        if hits: owner.setdefault(min(hits, key=lambda k: (fitted[k][1][2] - fitted[k][1][0]) * (fitted[k][1][3] - fitted[k][1][1])), []).append(i)
        else: dropped.append(i)
    for k, (t, b, txt) in enumerate(fitted):
        if not b or t not in TAGS or t == "none": continue
        ls = []
        for i in owner.get(k, []):
            p, bl = lines[i]; p = p.copy(); p[:, 0] = p[:, 0].clip(b[0], b[2])
            if bl is not None: bl = bl.copy(); bl[:, 0] = bl[:, 0].clip(b[0], b[2])
            ls.append((p, bl))
        # Kraken often holds only fragments of very large type: if its lines cover under 60% of the block's width,
        # cut lines from the block's ink rows instead
        cover = np.zeros(b[2] - b[0] + 1, bool)
        for p, _ in ls: cover[max(0, p[:, 0].min() - b[0]):p[:, 0].max() - b[0] + 1] = True
        if not ls or cover.mean() < 0.6: ls = row_lines(b, ink); made += len(ls)
        if not ls: continue
        q = np.vstack([p for p, _ in ls])
        box = (min(b[0], q[:, 0].min()), min(b[1], q[:, 1].min()), max(b[2], q[:, 0].max()), max(b[3], q[:, 1].max()))
        regs.append((t, box, ls))
    return regs, dropped, made


def main():
    args = [a for a in sys.argv[1:] if ":" in a]
    opt = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
    model, src, dst = opt("--model", "gemini-3.8-flash"), opt("--src", "layout"), opt("--out", "layout-gemini")
    if "--list" in sys.argv:  # hard_pages.py output: docId, pageNr, why
        import csv
        args += [f"{r['docId']}:{r['pageNr']}" for r in csv.DictReader(open(opt("--list", "")), delimiter="\t")]

    def one(a):
        doc, n = a.split(":"); n = int(n); base = DATA / "books" / doc; (base / dst).mkdir(exist_ok=True)
        img = base / "img" / f"{n:04d}.jpg"
        lines, W, H = read_lines(base / src / f"{n:04d}.xml")
        try: blocks = ask_gemini(f"{doc}_{n:04d}", img, model)
        except Exception as e: return f"{doc} p{n}: FAILED {str(e)[:120]}"
        regs, dropped, made = build(blocks, lines, ink_mask(img, W, H), W, H)
        # a block list that leaves much of the page's text out is worse than the YOLO layout: keep that one
        if not regs or len(dropped) > max(2, 0.2 * len(lines)):
            return f"{doc} p{n}: KEPT YOLO layout ({len(regs)} regions, {len(dropped)} of {len(lines)} lines outside every block)"
        (base / dst / f"{n:04d}.xml").write_text(page_xml(regs, W, H, f"{n:04d}.jpg"))
        return (f"{doc} p{n}: {len(blocks)} blocks → {len(regs)} regions ({', '.join(t for t, _, _ in regs)}); "
                f"{len(dropped)} Kraken lines outside every block dropped; {made} lines made from ink rows")
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as ex:
        for msg in ex.map(one, args): print(msg, flush=True)


if __name__ == "__main__":
    main()
