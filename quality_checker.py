"""Rule-based checks for AI drafts (.json) and the revised test (.md).

Usage:
    python quality_checker.py                      # checks the raw draft and the final test
    python quality_checker.py path/to/file [...]   # checks the files you name

A PASS means a surface rule is met. It does not show that an item is valid.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

WORD_RANGE = (220, 260)      # from the v2 prompt
ITEM_COUNT = 5               # from the v2 prompt (multiple-choice items)
MAX_SENTENCE_WORDS = 25      # project heuristic, not a CEFR rule
MAX_KEY_LENGTH_RATIO = 1.25  # project heuristic: key vs. longest distractor

DEFAULT_FILES = ["gemini_raw_output.json", "final_assessment.md"]


def load_json(text):
    data = json.loads(text)
    return data.get("passage", ""), data.get("items", [])


def load_markdown(text):
    """Read the passage, options and key table from final_assessment.md."""
    student, teacher = text.split("## Teacher version")
    body = student.split("### Digital Habits of Teenagers")[1]
    passage, questions = body.split("### Questions")

    rows = re.findall(r"^\| *\d+ *\|[^|]+\| *([A-D]) *\| *(.+?) *\|\s*$", teacher, re.M)
    blocks = re.split(r"\n(?=\*\*\d+\.)", questions)
    option_sets = [dict(re.findall(r"^- ([A-D])\) (.+?)\s*$", b, re.M)) for b in blocks]
    option_sets = [o for o in option_sets if o]  # open-ended items have no options

    if len(option_sets) != len(rows):
        raise ValueError(f"{len(option_sets)} items but {len(rows)} keys in the table")

    items = [
        {"options": options, "answer": key, "rationale": rationale}
        for options, (key, rationale) in zip(option_sets, rows)
    ]
    return passage.replace("*", "").strip(), items


def key_is_much_longer(item):
    options, answer = item.get("options", {}), item.get("answer")
    distractors = [len(text) for label, text in options.items() if label != answer]
    if answer not in options or not distractors:
        return True  # a missing or unusable key also needs review
    return len(options[answer]) > MAX_KEY_LENGTH_RATIO * max(distractors)


def run_checks(path):
    text = Path(path).read_text(encoding="utf-8")
    loader = load_markdown if path.endswith(".md") else load_json
    passage, items = loader(text)

    words = len(passage.split())
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", passage.strip()) if s]
    longest = max((len(s.split()) for s in sentences), default=0)
    keys = Counter(item.get("answer") for item in items)
    long_keys = [n for n, item in enumerate(items, 1) if key_is_much_longer(item)]
    no_rationale = [n for n, item in enumerate(items, 1) if not item.get("rationale")]

    return [
        ("Word count", WORD_RANGE[0] <= words <= WORD_RANGE[1], words),
        ("Item count", len(items) == ITEM_COUNT, len(items)),
        ("Key balance", set(keys) == set("ABCD") and max(keys.values()) <= 2, dict(keys)),
        ("Key length clue", not long_keys, f"items flagged: {long_keys}"),
        ("Longest sentence", longest <= MAX_SENTENCE_WORDS, f"{longest} words"),
        ("Rationales", not no_rationale, f"items missing: {no_rationale}"),
    ]


def main(paths):
    for path in paths:
        print(f"\n== {path} ==")
        for name, passed, detail in run_checks(path):
            print(f"{'PASS' if passed else 'FLAG'}  {name}: {detail}")


if __name__ == "__main__":
    main(sys.argv[1:] or DEFAULT_FILES)
