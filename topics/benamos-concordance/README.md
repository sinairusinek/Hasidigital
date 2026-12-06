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

## CORRECTION to the Ben-Amos finding above

The n=8 result (38% of Hasidic-section tales untyped vs ~20% elsewhere) led
me to suggest sacred legend is distinctively hard to type. **The full
distribution does not support that.** Untyped share by Hebrew genre:

| genre | n | untyped | % |
|---|---|---|---|
| נובלה (novella) | 2,958 | 0 | **0%** |
| מעשיה (tale) | 1,633 | 194 | 12% |
| **אגדת קדושים (saints' legend)** | 1,888 | 387 | **20%** |
| אגדה ריאליסטית | 2,457 | 519 | 21% |
| משל (parable) | 296 | 69 | 23% |
| **אגדת קודש (sacred legend)** | 2,949 | 726 | **25%** |
| אגדת שדים (demon legend) | 522 | 177 | 34% |
| אגדת מקום (place legend) | 562 | 210 | 37% |
| אנקדוטה ובדיחה (anecdote/joke) | 8,100 | 3,850 | **48%** |
| סיפור אישי (personal narrative) | 1,742 | 1,186 | **68%** |

Sacred legend sits at 20–25% untyped — **mid-range, and far better typed
than anecdotes (48%) or personal narratives (68%)**. So the AT system is not
peculiarly bad at sacred legend; it is worst at short-form humour and
first-person memorate.

What survives of the original claim: tale-type indexing covers Hasidic-like
material only partially, and the Ben-Amos Hasidic section (38%) is somewhat
worse than the sacred-legend baseline. But 38% on n=8 is within noise of the
25% baseline, and the "genre, not method" argument must now rest on our own
pilot numbers plus the *kind* of mismatch, not on a claim that folklorists
systematically fail to type sacred legend. **Do not use the 38% figure
without this context.**

A sharper open question this raises: much Hasidic material is memorate-like
(eyewitness testimony, "I heard from my teacher") — and סיפור אישי is the
*worst*-typed genre at 68%. That may be the better line of argument, but it
is untested and would need the per-record harvest to check.
