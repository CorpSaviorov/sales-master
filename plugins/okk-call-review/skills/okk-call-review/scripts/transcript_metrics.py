"""Count tagged transcript turns and readable words without external services."""

import argparse
from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path
import re
import sys


TIMESTAMP = r"\d{1,2}:\d{2}(?::\d{2})?(?:[.,]\d{1,3})?"
TURN = re.compile(rf"^(?:(?:\[{TIMESTAMP}\]|{TIMESTAMP})\s+)?(?P<speaker>[^:]+):\s*(?P<text>.*)$")
BRACKETED_NOTE = re.compile(r"\[[^]\r\n]*\]")


def speaker_key(label):
    return " ".join(label.split()).casefold()


def measure(transcript, focus_labels, other_labels):
    labels = focus_labels + other_labels
    keys = [speaker_key(label) for label in labels]
    if not all(keys) or len(set(keys)) != len(keys):
        raise ValueError("Speaker labels must be distinct and nonempty.")

    counts = {key: {"label": label, "turns": 0, "words": 0} for key, label in zip(keys, labels)}
    turns_without_words = 0
    for line_number, raw_line in enumerate(transcript.splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue
        match = TURN.fullmatch(line)
        key = speaker_key(match["speaker"]) if match else ""
        if key not in counts or not match["text"].strip():
            raise ValueError(f"Line {line_number}: expected a known speaker label and turn text.")
        spoken_text = BRACKETED_NOTE.sub(" ", match["text"])
        words = sum(any(char.isalnum() for char in token) for token in spoken_text.split())
        counts[key]["turns"] += 1
        counts[key]["words"] += words
        turns_without_words += words == 0

    total_turns = sum(item["turns"] for item in counts.values())
    if total_turns == 0:
        raise ValueError("No transcript turns found.")
    total_words = sum(item["words"] for item in counts.values())
    focus_words = sum(counts[key]["words"] for key in keys[:len(focus_labels)])
    focus_turns = sum(counts[key]["turns"] for key in keys[:len(focus_labels)])
    share = (Decimal(100 * focus_words) / total_words).quantize(
        Decimal("0.1"), rounding=ROUND_HALF_UP
    ) if total_words else None

    return {
        "unit": "readable_words",
        "total_turns": total_turns,
        "turns_without_readable_words": turns_without_words,
        "total_words": total_words,
        "focus_turns": focus_turns,
        "focus_words": focus_words,
        "focus_word_share_percent": float(share) if share is not None else None,
        "speakers": list(counts.values()),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--focus", action="append", required=True, help="Speaker label to measure; repeat for aliases.")
    parser.add_argument("--speaker", action="append", required=True, help="Other speaker label; repeat as needed.")
    parser.add_argument("transcript", help="UTF-8 file; use - to read stdin.")
    options = parser.parse_args()
    try:
        if options.transcript == "-":
            transcript = sys.stdin.buffer.read().decode("utf-8-sig")
        else:
            transcript = Path(options.transcript).read_text(encoding="utf-8-sig")
        result = measure(transcript, options.focus, options.speaker)
    except (OSError, UnicodeError, ValueError) as error:
        parser.exit(2, f"Could not measure the transcript: {error}\n")

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
