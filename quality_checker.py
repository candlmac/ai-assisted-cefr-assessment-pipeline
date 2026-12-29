import json
import re
from pathlib import Path

def analyze_assessment(path="sample_ai_output.json"):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    passage = data.get("passage", "")
    words = re.findall(r"\b\w+\b", passage)
    sentences = [s for s in re.split(r"[.!?]+", passage) if s.strip()]

    word_count = len(words)
    avg_sentence_len = round(word_count / max(len(sentences), 1), 2)

    items = data.get("items", [])
    answer_counts = {}
    missing_rationale = 0
    for item in items:
        ans = item.get("answer")
        answer_counts[ans] = answer_counts.get(ans, 0) + 1
        if not item.get("rationale"):
            missing_rationale += 1

    print(f"Word count: {word_count}")
    print(f"Avg sentence length: {avg_sentence_len} words")
    print(f"Item count: {len(items)} (target: 5)")
    print(f"Answer key distribution: {answer_counts}")
    print(f"Items missing rationale: {missing_rationale}")

if __name__ == "__main__":
    analyze_assessment()
