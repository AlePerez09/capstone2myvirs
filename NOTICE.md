# Credits and licenses

**MyVIRS Team A** · what this project is built on, and under what terms.
Licenses for Python packages were read from each installed package's own
metadata (November 2026), not taken from memory.

## Textbook content: CK-12 Foundation

This repository includes text extracted from CK-12 FlexBooks, and files
derived from them:

| Files | From |
|---|---|
| `data/biology.txt`, `data/biology.json`, `data/contract/ck12-biology.json`, `data/samples/photosynthesis-intro.txt`, `data/contract/sample-photosynthesis.json` | *CK-12 Biology* |
| `data/trigonometry.txt`, `data/trigonometry.json`, `evaluation/data/trigonometry_*` | *CK-12 Trigonometry* |
| `evaluation/data/fresh/*.json`, `data/reference_pile.json.gz` | other CK-12 FlexBooks (Chemistry, Earth Science, Life Science, Physics, Calculus, Probability & Statistics, Basic Algebra and Geometry Concepts), PDFs from [github.com/smile-pi/ck12_textbooks](https://github.com/smile-pi/ck12_textbooks) |
| CK-12 vocabulary lists used as answer keys in `evaluation/` | the same books |

CK-12 content is © CK-12 Foundation, [www.ck12.org](https://www.ck12.org),
and is made available under the Creative Commons
[Attribution-NonCommercial-ShareAlike 3.0 Unported](https://creativecommons.org/licenses/by-nc-sa/3.0/)
license (CC BY-NC-SA 3.0), as stated in the front matter of each book.
Referral link required by CK-12: <http://www.ck12.org/saythanks>.

What that means for us:

- **Credit:** this file and the README credit CK-12 and link the license.
- **NonCommercial:** the CK-12 text and anything derived from it may not be
  used commercially.
- **ShareAlike:** the CK-12-derived files listed above are shared under the
  same CC BY-NC-SA 3.0 terms.
- "CK-12" and "FlexBook" are CK-12 Foundation trademarks. This project is
  not affiliated with or endorsed by CK-12.

`data/samples/photosynthesis.txt` is a short passage written for the
walkthrough, not copied from CK-12.

## Word list

`data/virs_words.csv` (30,259 words) is the word list from the previous
MyVIRS site, saved and shared by Team B, from Professor Dwyer's research
group. Its license and the original source of the BAW list have not been
confirmed; ask the Product Owner before reusing it outside this course.
`word_categories.json` is the older ~2,300-word piece of the same list.

## Method

`preprocessing.py`, `textrank.py`, and the pre-processing and TextRank
steps in `pipeline.py` are adapted from Beatriz Cariello's dissertation
code (Appendix A and B, originally for Portuguese STEM textbooks), ported
to English.

## Software

| Package | License | Used for |
|---|---|---|
| spaCy 3.8, `en_core_web_sm` 3.8 | MIT | tokens, parts of speech, lemmas |
| NumPy | BSD-3-Clause (and others, see package) | TextRank math |
| SciPy | BSD | sparse matrices, Wilcoxon tests |
| pypdf | BSD-3-Clause | PDF text extraction |
| num2words | LGPL | spelling out numbers |
| wordfreq | Apache-2.0 (code); its word frequency **data** is CC BY-SA 4.0 | keyness and subject-aware ranking |
| jsonschema | MIT | checking Team B output |
| openpyxl | MIT | reading Eric's Excel lists |
| pytest | MIT | tests |
| PyMuPDF | AGPL-3.0 | only `evaluation/fresh_books.py` (reading the fresh CK-12 PDFs for the evaluation); not needed to run the pipeline, so it is not in `requirements.txt` |

wordfreq's data is by Robyn Speer and contributors; see
[wordfreq's README](https://github.com/rspeer/wordfreq) for its sources.

## This repository's own code

The team has not chosen a license for its own code yet, so by default all
rights are reserved by the authors. Adding a `LICENSE` file is a team
decision.
