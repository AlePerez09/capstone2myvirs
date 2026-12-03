"""
MyVIRS Team A showcase demo: paste a passage, see which words to teach first.

Prints the top words three ways, side by side:
  frequency only   the VIRS band alone (the baseline)
  Sprint 4         0.5 x VIRS band + 0.5 x TextRank relevance
  default          subject-aware ranking (Sprint 5)

Run:
    python3 demo.py                                   # built-in sample passage
    python3 demo.py "Paste any passage here."
    python3 demo.py --text-file data/samples/photosynthesis.txt --top 15
    python3 demo.py --lesson earth-81                 # a CK-12 lesson from the evaluation,
                                                      # with its Vocabulary words marked *
"""

import argparse
import json
from pathlib import Path

import priority_ranking as pr

HERE = Path(__file__).resolve().parent
FRESH = HERE / "evaluation" / "data" / "fresh"
SAMPLE = HERE / "data" / "samples" / "photosynthesis.txt"


def find_lesson(lesson_id):
    for path in sorted(FRESH.glob("*_lessons.json")):
        for lesson in json.loads(path.read_text(encoding="utf-8")):
            if lesson["id"] == lesson_id:
                return lesson
    raise SystemExit(f"no lesson {lesson_id!r} in {FRESH} (ids look like earth-81, prob_stats-41)")


def main():
    parser = argparse.ArgumentParser(description="MyVIRS demo: three rankings side by side")
    parser.add_argument("text", nargs="*", help="passage to rank")
    parser.add_argument("--text-file", help="rank a saved .txt file")
    parser.add_argument("--lesson", help="a CK-12 lesson id from evaluation/data/fresh, e.g. earth-81")
    parser.add_argument("--top", type=int, default=10)
    args = parser.parse_args()

    gold = set()
    if args.lesson:
        lesson = find_lesson(args.lesson)
        text, gold = lesson["text"], set(lesson["first_words"])
    elif args.text_file:
        text = Path(args.text_file).read_text(encoding="utf-8")
    elif args.text:
        text = " ".join(args.text)
    else:
        text = SAMPLE.read_text(encoding="utf-8")

    import pipeline
    lexicon = pr.load_default_lexicon(verbose=False)
    records = pipeline.analyze_text(text)
    columns = {
        "frequency only": pr.rank_records(records, lexicon, frequency_only=True),
        "Sprint 4 (band + TextRank)": pr.rank_records(records, lexicon, **pr.SPRINT4),
        "default (subject-aware)": pr.rank_records(records, lexicon, text=text, **pr.DEFAULT_RANKING),
    }

    def mark(rec):
        forms = {rec["headword"], *rec.get("forms", [])}
        return ("*" if gold & forms else " ") + rec["headword"]

    words = sum(r["count"] for r in records)
    kind = "math" if pr.is_math(text) else "science"
    print(f"{words:,} words, {len(records):,} word families, read as {kind} text\n")
    width = 28
    print("rank  " + "".join(f"{name:<{width}}" for name in columns))
    print("      " + "".join("-" * (width - 2) + "  " for _ in columns))
    for i in range(args.top):
        cells = [mark(col[i]) if i < len(col) else "" for col in columns.values()]
        print(f"{i + 1:>4}  " + "".join(f"{c:<{width}}" for c in cells))
    if gold:
        print("\n* = in the lesson's CK-12 Vocabulary list")
        for name, col in columns.items():
            hits = sum(1 for r in col[: args.top] if gold & {r["headword"], *r.get("forms", [])})
            print(f"  {name:<28}{hits} of {len(gold)} vocabulary words in the top {args.top}")


if __name__ == "__main__":
    main()
