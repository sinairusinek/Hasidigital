# References — open-access sources on narrative classification

**Open-licensed or freely published PDFs only.** Copyrighted indexes (Thompson
TMI, Noy) live in `private/`, git-excluded. Nothing paywalled or of uncertain
provenance belongs here.

Companion to the survey spreadsheet:
https://docs.google.com/spreadsheets/d/12-W0NO9H2tvkZ1RMLXzPsTYjhlUdqIW-6DNYEH_aTHk/edit

| file | what it is | why we keep it |
|---|---|---|
| `Uther-2024_FFC284-286-Introductions_OPEN.pdf` | Hans-Jörg Uther, Introductions to *The Types of International Folktales*, FFC 284–286 (2004, rev. 2024). Free from Folklore Fellows; the catalogue itself is paywalled. | The only openly readable statement of ATU's editorial policy. Source of the three-ethnic-groups inclusion threshold, the admission that asterisks and letters carry no consistent meaning, and Uther's defence of leaving "type" deliberately imprecise. |
| `Yarlott-Finlayson-2016_ProppML-Annotation-Scheme_CC-BY.pdf` | W. Victor H. Yarlott & Mark A. Finlayson, "ProppML: A Complete Annotation Scheme for Proppian Morphologies", CMN 2016. CC-BY. | **The best methodological template we have.** The only folk-narrative system with a published training protocol, tie-break rules, adjudication workflow and measured inter-annotator agreement. |
| `Rehr-Polo-de-Beaulieu-2021_ThEMA-collaborative-database_HN4.pdf` | Jean-Paul Rehr & Marie-Anne Polo de Beaulieu, "Thesaurus Exemplorum Medii Aevi", *Humanités numériques* 4 (2021). DOI 10.4000/revuehn.2630. | Exempla are the structural analogue of the Hasidic mayse, and ThEMA is TEI-XML on eXist-db like our own site. Source for their indexing principle (index each exemplum individually, do not force it to a type) and their keyword rule. Also the only way in: the live site 403s all automated access. |
| `Ben-Amos_The-Hebrew-Folktale-A-Review-Essay_on-Yassif.pdf` | Dan Ben-Amos, review essay on Eli Yassif, *The Hebrew Folktale*. | Yassif's book is paywalled on Project MUSE; this is the open assessment of his genre typology, which is our authority for calling a Hasidic tale a sacred/hagiographic legend rather than a Märchen. |
| `Eklund-Hagedorn-Daranyi-2023_Teaching-Tale-Types-to-a-Computer_Fabula.pdf` | Eklund, Hagedorn & Darányi, "Teaching Tale Types to a Computer", *Fabula* (2023). | Pre-existing in the repo. Computational tale-type assignment. |

## Licence notes

- ProppML: CC-BY.
- ThEMA article: the page's own licence line says CC BY 4.0 for the text, but
  the Dublin Core metadata gives CC BY-NC-SA 4.0 for the TEI data.
  **Unresolved — check before redistributing.**
- Uther Introductions: freely downloadable from folklorefellows.fi; no explicit
  licence statement found.
- Ben-Amos review: downloaded by Sinai; licence unverified, kept for internal
  reference.

## Not held, and why

- **Jason, FFC 273** (*Motif, Type and Genre: A Manual for Compilation of
  Indices*, 2000) — paywalled, €23 paperback, no PDF. **The highest-value
  acquisition on the list.** pp. 22–23 give what a review calls an unusually
  precise definition of motif; pp. 71–75 cover assigning texts to types and
  minting new ones; Part D gives three worked analyses of *IFA* texts, i.e. a
  typing procedure from inside our own archival tradition. The page numbers
  come from the review, not from the book.
- **ProppLearner annotation guides** — CC BY 4.0 at
  https://dspace.mit.edu/handle/1721.1/100054, so reusable with attribution,
  but the 8.15 MB archive.zip did not download cleanly in testing. Retry from
  a browser. Contains annotator *and* adjudicator training guides.
- **Tubach, Index Exemplorum** (FFC 204, 1969) — print only. A scan circulates
  at dokumen.pub with unverified provenance; **not used, and not to be used**
  without resolving the rights question, as with the `private/` material.
- **Thompson, Motif-Index** and **Noy** — held as parsed data in
  `private/motif-indexes/`, git-excluded. Thompson's 1955–58 revision is
  almost certainly still in copyright; Noy's carries an explicit
  no-redistribution notice from the copyright holders.

## Resolved: ThEMA keywords are labels, not definitions

Checked in a browser by Sinai, 2026-12-06: clicking a keyword in the ThEMA
thesaurus leads to the records tagged with it, **not** to a definition or
scope note. The thesaurus governs which terms exist and how they group, not
what each term means.

This matters for how we cite ThEMA. It is the best *technical* model in the
survey — TEI-XML, CC BY-NC-SA, a real editorial workflow, and the right unit
of analysis for Hasidic mayses — but on per-category definitions it is
weaker than our own scheme. The two should not be conflated when we write
this up.
