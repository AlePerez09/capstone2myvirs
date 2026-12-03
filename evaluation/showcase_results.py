"""
Showcase results: the four rankings side by side on the two CK-12 books that
were never used to build or tune anything (Earth Science MS, Advanced
Probability & Statistics Concepts), plus real before/after top-10 lists.

Same method as run_evaluation.py and check_subject_aware.py: each lesson is
ranked on its own, its Vocabulary list (removed from the text) is the answer
key, and only the first word of a multiword term is checked.

Rankings compared (all with number words kept, as the team asked):
  frequency_only  VIRS band alone, the official Sprint 4 baseline
  sprint4         0.5 x VIRS band + 0.5 x TextRank (the setting Sprint 4 tested)
  counting        count in the lesson, generic verbs dropped, no relevance
  subject_aware   priority_ranking.DEFAULT_RANKING (the Sprint 5 default)

Example lessons are chosen by rule, not by hand: for each book, the lesson
where the default's improvement over frequency-only is the median of all
lessons, and the lesson where the default does worst against frequency-only.

    python3 evaluation/showcase_results.py
Writes evaluation/results/showcase/summary.json and examples.json.
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import wilcoxon

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import run_evaluation as ev  # noqa: E402
import pipeline  # noqa: E402
import priority_ranking as pr  # noqa: E402

BOOKS = {"earth_science": "Earth Science (middle school)",
         "prob_stats": "Advanced Probability & Statistics"}
RANKINGS = {
    "frequency_only": dict(frequency_only=True),
    "sprint4": dict(pr.SPRINT4),
    "counting": dict(score_by="count", drop_generic_verbs=True, drop_numbers=False,
                     frequency_weight=1.0, relevance_weight=0.0),
    "subject_aware": dict(pr.DEFAULT_RANKING),
}
OUT = HERE / "results" / "showcase"


def hits_at_10(ranked, gold):
    return sum(h in gold for h in ranked[:10])


def compare(a, b):
    """Wilcoxon signed-rank test of a vs b over lessons (ties dropped)."""
    a, b = np.array(a), np.array(b)
    better, worse = int((a > b).sum()), int((a < b).sum())
    p = float(wilcoxon(a, b).pvalue) if better + worse else 1.0
    return {"better": better, "worse": worse, "p": float(f"{p:.3g}")}


def main():
    lexicon = pr.load_default_lexicon(verbose=False)
    OUT.mkdir(parents=True, exist_ok=True)
    summary, examples = {}, {}
    for book, title in BOOKS.items():
        lessons = json.loads((HERE / "data" / "fresh" / f"{book}_lessons.json").read_text(encoding="utf-8"))
        ap = {k: [] for k in RANKINGS}
        p10 = {k: [] for k in RANKINGS}
        rows = []
        for lesson in lessons:
            records = pipeline.analyze_text(lesson["text"])
            gold = ev.gold_set(lesson["first_words"], ev.word_to_head(records))
            if not gold:
                continue
            tops = {}
            for name, opts in RANKINGS.items():
                if opts.get("relevance") == "subject":
                    opts = dict(opts, text=lesson["text"])
                heads = [r["headword"] for r in pr.rank_records(records, lexicon, **opts)]
                ap[name].append(ev.average_precision(heads, gold))
                p10[name].append(hits_at_10(heads, gold))
                tops[name] = heads[:10]
            first_line = lesson["text"].strip().splitlines()[0][:80]
            rows.append({"id": lesson["id"], "first_line": first_line, "gold": sorted(gold),
                         "top10": tops,
                         "ap": {k: round(v[-1], 4) for k, v in ap.items()},
                         "hits10": {k: v[-1] for k, v in p10.items()},
                         "math_text": pr.is_math(lesson["text"])})
        summary[book] = {
            "title": title, "lessons": len(rows),
            "map": {k: round(float(np.mean(v)), 4) for k, v in ap.items()},
            "avg_hits_in_top10": {k: round(float(np.mean(v)), 2) for k, v in p10.items()},
            "subject_aware_vs_frequency_only": compare(ap["subject_aware"], ap["frequency_only"]),
            "subject_aware_vs_sprint4": compare(ap["subject_aware"], ap["sprint4"]),
            "subject_aware_vs_counting": compare(ap["subject_aware"], ap["counting"]),
            "sprint4_vs_frequency_only": compare(ap["sprint4"], ap["frequency_only"]),
        }
        print(book, json.dumps(summary[book], indent=1), flush=True)

        gain = [r["ap"]["subject_aware"] - r["ap"]["frequency_only"] for r in rows]
        order = sorted(range(len(rows)), key=lambda i: (gain[i], rows[i]["id"]))
        median_row = rows[order[len(order) // 2]]
        worst_row = rows[order[0]]
        examples[book] = {"title": title,
                          "median_lesson": median_row,
                          "worst_lesson": worst_row}

    (OUT / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (OUT / "examples.json").write_text(json.dumps(examples, indent=2, ensure_ascii=False), encoding="utf-8")
    print("saved", OUT)


if __name__ == "__main__":
    main()
