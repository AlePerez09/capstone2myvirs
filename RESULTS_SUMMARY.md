# Results summary

**MyVIRS Team A** · Capstone 2 · final results, November 2026

Every result from the semester in one place, with links to the full write-ups.
Every number here comes from running the code in this repository; the commands
to re-run them are at the bottom.

**How we score a ranking.** Each CK-12 lesson is ranked on its own, with its
Vocabulary list removed from the text. That list is the answer key. Mean
average precision (MAP) rewards putting key words near the top; higher is
better. "Frequency only" (rank by VIRS frequency band) is the official
baseline every setting is compared against. p-values are Wilcoxon signed-rank
tests over lessons.

## The headline

![MAP on two fresh CK-12 books for four rankings](docs/figures/fresh_books_map.png)

On two CK-12 books never used to build or tune anything, the new default
ranking (subject-aware) beats the frequency-only baseline on both:

| Fresh book | Frequency only | Sprint 4 setting | Count only | **Subject-aware (default)** | Default vs frequency only |
|---|---|---|---|---|---|
| Earth Science, middle school (81 lessons, science) | 0.234 | 0.210 | 0.295 | **0.395** | better in 67 lessons, worse in 14, p < 0.001 |
| Adv. Probability & Statistics (51 lessons, math) | 0.189 | 0.227 | 0.201 | **0.298** | better in 39, worse in 10, p < 0.001 |

Average CK-12 vocabulary words in the top 10: Earth Science 1.80 → 2.74,
Probability & Statistics 1.20 → 1.57.

Number words are kept in all four, as the team asked. Source:
[`evaluation/results/showcase/summary.json`](evaluation/results/showcase/summary.json)
(`evaluation/showcase_results.py`), which reproduces the original pre-registered
test ([KEYNESS3_RESULTS.md](evaluation/KEYNESS3_RESULTS.md)).

What this does **and doesn't** show:

- It beats counting alone on both books too (61/20 and 40/9 lessons, p < 0.001),
  so the relevance part is the reason for the gain, not just better counting.
- On Probability & Statistics, the Sprint 4 setting also beats frequency-only
  (0.227), and subject-aware's lead over it there is **not significant**
  (better in 30 lessons, worse in 20, p = 0.11). On Earth Science the Sprint 4
  setting is below frequency-only, as in Sprint 4.
- Subject-aware was the third relevance idea we tried; the first two failed on
  math books (below). All answer keys are CK-12 vocabulary lists.

## Before and after on real lessons

Lessons were picked by rule, not by hand: for each fresh book, the lesson in
the middle when all lessons are sorted by how much the default improved over
frequency-only, and the lesson where it did worst. **Bold** = on that lesson's
CK-12 Vocabulary list. Full lists: [`evaluation/results/showcase/examples.json`](evaluation/results/showcase/examples.json).

**Earth Science, a lesson on the life of stars (typical lesson).** Key: star,
supernova, red, binary, black, main, neutron.

| Rank | Frequency only | Sprint 4 setting | Subject-aware (default) |
|---|---|---|---|
| 1 | sun | fuse | fuse |
| 2 | fuse | two | **star** |
| 3 | **red** | light | nebula |
| 4 | color | use | **supernova** |
| 5 | like | atom | constellation |
| 6 | temperature | **red** | dwarf |
| 7 | two | look | helium |
| 8 | white | time | orion |
| 9 | thousand | white | supergiant |
| 10 | atom | color | sun |

The default swaps everyday words (color, like, look, time) for the lesson's
topic words. Several (nebula, supergiant) aren't on CK-12's list but are words a
learner needs, which is closer to Prof. Dwyer's definition of relevant.

**Probability & Statistics, a lesson on regression residuals (typical lesson).**
Key: least, linear, outlier, predict, regression, residual, test, transform.

| Rank | Frequency only | Sprint 4 setting | Subject-aware (default) |
|---|---|---|---|
| 1 | point | **regression** | hundred |
| 2 | two | point | thousand |
| 3 | one | two | five |
| 4 | three | line | **regression** |
| 5 | thousand | one | nine |
| 6 | five | value | **residual** |
| 7 | four | data | gpa |
| 8 | nine | **linear** | score |
| 9 | **regression** | **predict** | zero |
| 10 | line | **outlier** | sixty |

Here the Sprint 4 setting does best. Number words, which the team chose to
keep, crowd every list in math lessons; with `--drop-numbers` the default
scores 0.377 instead of 0.298 on this book.

**Worst cases.** In an Earth Science lesson on water use whose only key word is
"water," frequency-only ranks it 1st and the default 6th (behind drip,
pollute, irrigation, gallon, rationing). In a Probability & Statistics lesson
on box plots (key: box, five), the default ranks "box" 10th and misses "five."

Try any lesson or passage yourself:

```bash
python3 demo.py --lesson earth-81          # the stars lesson above
python3 demo.py "Paste any passage here."
```

## How we got here

| Sprint | What we tried | Result | Details |
|---|---|---|---|
| 2–3 | TextRank relevance vs frequency, then a 50/50 mix with VIRS bands, on CK-12 Biology | Frequency alone ranked key terms best; the mix came last | [baseline-comparison/RESULTS.md](baseline-comparison/RESULTS.md) |
| 4 (official) | 0.5 × band + 0.5 × TextRank, criterion fixed in advance | **Not met.** Biology 0.143 vs 0.164 (significantly worse); Trigonometry 0.162 vs 0.192 (lower, p = 0.09) | [evaluation/RESULTS.md](evaluation/RESULTS.md), [evaluation_report.md](evaluation_report.md) |
| 4 (follow-up) | Count words in the lesson instead of the VIRS band; drop generic verbs | Biology 0.209 vs 0.164 (p < 0.001, tuned here); Trigonometry 0.220 vs 0.193 (not significant). TextRank itself added nothing | [COUNT_RANKING_RESULTS.md](evaluation/COUNT_RANKING_RESULTS.md) |
| 5, try 1 | Keyness: how much more the lesson uses a word than everyday English | **Failed** pre-registered test: held-out Trigonometry 0.254 vs 0.293 for counting | [KEYNESS_RESULTS.md](evaluation/KEYNESS_RESULTS.md) |
| 5, try 2 | Keyness vs everyday English and vs other textbooks | **Failed:** won on Chemistry, tied on Geometry and Algebra; pooled 0.424 vs 0.406, p = 0.10 | [KEYNESS2_RESULTS.md](evaluation/KEYNESS2_RESULTS.md) |
| 5, try 3 | Subject-aware: detect math vs science text, compare math only against other textbooks | **Passed** on two fresh books (above). Learner key: 0.755 vs 0.642 for counting | [KEYNESS3_RESULTS.md](evaluation/KEYNESS3_RESULTS.md) |
| 5 | Make subject-aware the default (`--sprint4` keeps the old one) | Done; Team B samples regenerated, 180 tests pass | [ranking_default_decision.md](ranking_default_decision.md) |

Each relevance try had its plan committed before scoring (the
`evaluation/*_PROTOCOL.md` files), so a failure counted as a failure.

## Limits

- All answer keys except one are CK-12 vocabulary lists, which favor words the
  book repeats. The learner-focused key (13 Biology passages) has one labeler.
- Seven CK-12 books in total; nothing from other publishers, no learners or
  teachers have used the system yet.
- More in [limitations.md](limitations.md).

## Re-run everything

```bash
python -m pytest tests                          # 180 tests
python3 evaluation/run_evaluation.py --out evaluation/results   # Sprint 4 official
python3 evaluation/check_count_ranking.py       # Sprint 4 follow-up
python3 evaluation/check_subject_aware.py       # subject-aware on the fresh books
python3 evaluation/showcase_results.py          # this page's table and examples
python3 evaluation/make_figures.py              # this page's chart (needs matplotlib)
```
