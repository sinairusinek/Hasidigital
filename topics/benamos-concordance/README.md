# Ben-Amos concordance — ATU/TMI numbers for IFA tales

Calibration set: published scholarly type/motif assignments for Jewish tales,
including Hasidic ones. The first *external* validation available to us —
everything in the tag audit so far has been model-judged.

**Tracked in git.** Safe to track: the tale-type data was harvested from the
Haifa IFA's *public* catalogue API (no login, no paywall), the numbers are
factual index assignments rather than creative expression, and the archive's
required attribution is carried in the data itself (see below). Nothing from
the copyrighted Ben-Amos volumes is reproduced here.

Contrast `private/motif-indexes/` (TMI, Noy), which stays git-excluded: those
are transcriptions of in-copyright indexes, and Noy's carries an explicit
no-redistribution notice.

## Part 1 — AT tale types (DONE, open source)

`ifa_benamos_at_types.tsv`, 78 rows, harvested 2026-12-06 by `parse_fj.py`
from the **public** Haifa IFA Primo API (no login, no institutional access):

```
https://haifa.primo.exlibrisgroup.com/primaws/rest/pub/pnxs
  ?vid=972HAI_MAIN:IFA&tab=IFA&scope=IFA
  &q=any,contains,Folktales of the Jews&limit=50&offset=0&lang=en&pcAvailability=false
```

Columns: `ifa_number`, `title_he`, `at_types`, `n_at_types`, `genre_raw`,
`benamos_volume`, `benamos_tale_no`, `benamos_pages`, `citation`, `narrator`,
`origin`, `year`. Multiple types in `at_types` are separated by ` ;; `.

Coverage: 24 rows cite vol. 1, 51 cite vol. 2, 3 unparsed. 60 rows carry at
least one AT type (98 type strings total). The 18 without a type are **not**
missing data — the archive records `genre = אין` ("none"), i.e. no type was
assignable.

### The finding worth keeping

Typed rates, vol. 2:

| group | typed |
|---|---|
| Hasidic Tales section (tales 8–18) | 3/8 = **38%** |
| rest of vol. 2 | 35/43 = 81% |
| vol. 1 | 19/24 = 79% |

Trained folklorists, working with the full AT index *plus* IFA's own
oicotypes, left most of the Hasidic tales untyped — at roughly half the rate
of their neighbours. Independent corroboration of our pilot's 9% exact-match
rate and Propp fit of 1.7/5: the mismatch is **genre, not method**. The
caveat: n=8 in the Hasidic section, far too small to carry alone. Treat it as
corroboration, never as a standalone statistic.

### Caveats

- These are **AT (1973) plus IFA oicotypes**, not clean ATU 2004 (Uther).
  IFA pages claim annotation includes Uther's updates; expect inconsistency.
- IFA tales are **oral recordings**; ours are **printed editions**. Where a
  number transfers that is evidence; where it does not, it may be the
  oral/print difference rather than a tagging error.
- Records are largely in Hebrew.

### Required attribution

The archive's own terms (field `lds20`) require citing:

> ארכיון הסיפור העממי בישראל ע"ש דב נוי (אסע"י), באוניברסיטת חיפה

plus collector, narrator, community of origin and the tale's serial number —
all present in the TSV.

## Part 2 — TMI motif numbers (PENDING, needs the PDF)

**No open route exists.** The IFA catalogue carries no motif numbers (`D1711`
returns 0 hits). Google Books reaches the motif index pages but caps every
query at ten snippets, so it can only verify numbers already held.

Needs: *Folktales of the Jews* vol. 2, **Motif Indexes, pp. 589–607** (and
optionally Tale Type Indexes, pp. 608–618 as a cross-check).

**The MUSE route is closed.** Checked 2026-12-06: Haifa has no subscription to
these volumes. The MUSE page reports `Open Access: No`, shows a
restricted-access icon, and the chapter titles carry *no links at all* — MUSE
generates none for unsubscribed books — so signing in does not help. The SFX
link-resolver fallback (`p9003-libmlsfx.haifa.ac.il`) did not load either.

Remaining routes:
- interlibrary loan / document delivery (~19 pp. sits inside normal scan limits)
- a print copy on Haifa's shelves (worth checking first — Haifa hosts the IFA)
- asking the IFA directly: `ifarchives@univ.haifa.ac.il`, same institution,
  and the volumes are built from their holdings

**If the motif pages are ever obtained, they are NOT to be committed here.**
Put the scanned pages in `private/`; only a derived motif↔IFA-number table
would belong in this folder, and that judgement should be made at the time.

Useful property: the printed motif index maps each motif to **IFA tale
numbers, not page numbers** — so it joins straight onto `ifa_number` above.

Other volumes: vol. 1 = MUSE `/book/1088`, Motif Indexes pp. 723–749, Tale
Type Indexes pp. 750–762. Vol. 3 is not on MUSE; motif index from p. 798.

## Intended use, and the trap to avoid

1. **Prompt grounding** — few-shot examples of real type/motif assignments on
   Jewish material, which our pilot lacked.
2. **Calibration** — measuring our automatic assignment against trained
   folklorists.

Keep these uses **separate in the data**. If the same tales seed the prompts
and score the output, the evaluation is circular. Hold back a portion that
never enters a prompt.

---

# IFA facet distributions (added 2026-12-06)

`ifa_facet_counts.tsv` (612 rows) and `ifa_facets.json` — **aggregate counts
only, no per-record data**, from the same public Primo API. Scripts:
`facets.py` (distributions), `xsec.py` (genre × untyped cross-section).

Corpus size for query `אסעי`: **25,123 records**.

Harvest constraint: the API caps guests at **offset 500** per query, and
facet lists at **50 values**. Fields marked `truncated_at_50` in the TSV have
longer tails. Two axes came back complete: Hebrew genre (28 values) and
AT-class.

## IFA's annotation scheme is deeper than our survey row said

Not just "genre + keywords". Multi-axis, applied across ~25,000 tales:

| field | axis | note |
|---|---|---|
| `lds70` | Hebrew genre | 28 values, complete |
| `genre` | AT type class | English |
| `lds73` | character types (generic) | sum 43,436 — multi-valued |
| `lds72` | named characters | |
| `lds77` | spatial setting | sum 24,338 — near-universal |
| `lds76` | customs | compare our `practice` tags |
| `lds79` | time setting | compare our `times` |
| `lds84` | narrative formulae/devices | |
| `lds71` | opening formula | |
| `lds78` | historical period | |

`lds76` (customs) and `lds77` (spaces) are the direct comparanda for our own
`practice` and `spaces` categories.

## Hebrew genre distribution (complete)

אנקדוטה ובדיחה 8,099 (32.2%) · נובלה 2,957 (11.8%) · **אגדת קודש 2,937
(11.7%)** · אגדה ריאליסטית 1,951 (7.8%) · **אגדת קדושים 1,867 (7.4%)** ·
מעשיה 1,510 (6.0%) · סיפור אישי 1,466 (5.8%) · אגדת שדים 484 · סיפור בעלי
חיים 350 · אגדת מקום 337 · …

The two sacred-legend classes (אגדת קודש + אגדת קדושים) are **4,804 tales,
19% of the archive** — the nearest IFA genre to Hasidic hagiography.

## Untyped counts — recorded, not interpreted

The TSV carries counts of records whose AT-type field is `אין` / `חסר` /
`עדיין לא נקבע`. **We do not know why any given record is untyped** — no
expert available, backlog, arbitrary workflow reasons, or genuine
unclassifiability are all possible, and the archive documents no cause.

An earlier draft of this file built an argument on these counts (that sacred
legend is distinctively hard to type). That has been removed: it was not
supportable. **No argument rests on the untyped counts.** The same caution
applies to any axis whose facet list is truncated at 50 values — absence in
the data is not evidence of absence in the archive.

What the facets ARE good for: the shape of IFA's annotation scheme (above),
and the comparanda for our own categories (`lds76` customs, `lds77` spaces).
