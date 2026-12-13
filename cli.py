#!/usr/bin/env python3
"""Quiz yourself on the IDS flashcards.

Pick a lecture, then answer shuffled multiple-choice questions.
Wrong options are other answers from the same lecture (same card type first).

Usage:
    python3 cli.py
    python3 cli.py --lecture 06
    python3 cli.py --lecture 02 --must
"""

from __future__ import annotations

import argparse
import csv
import random
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "output" / "flashcards.csv"
OPTIONS = 4

LECTURE_TITLES = {
    "02": "Attributes",
    "03": "Visualization",
    "05": "Relations, clustering, dim. reduction",
    "06": "Supervised learning",
    "07": "Models, validation, pipeline",
    "08": "Evaluation and regression",
    "09": "Deep learning and foundation models",
    "10": "Sample and population",
    "11": "CRISP-DM and statistical pitfalls",
    "12": "Data sources, privacy, ethics",
}


def paint(text: str, code: str) -> str:
    if not sys.stdout.isatty():
        return text
    return f"\033[{code}m{text}\033[0m"


def load_cards(path: Path = CSV_PATH) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    required = {"question", "answer", "lecture", "priority", "type"}
    missing = required - set(rows[0] if rows else [])
    if missing:
        raise SystemExit(f"Flashcard file is missing columns: {', '.join(sorted(missing))}")
    return rows


def lecture_title(code: str) -> str:
    return LECTURE_TITLES.get(code, f"Lecture {code}")


def lectures_in(cards: list[dict[str, str]]) -> list[str]:
    return sorted({card["lecture"] for card in cards})


def choices_for(
    card: dict[str, str],
    pool: list[dict[str, str]],
    rng: random.Random,
    n: int = OPTIONS,
) -> list[str]:
    """Return up to n shuffled options. The correct answer is always included.

    Distractors prefer the same lecture and the same card type, so a
    classify question is paired with other classify answers.
    """
    correct = card["answer"].strip()
    buckets: list[list[str]] = [[], [], [], []]
    seen = {correct}
    for other_card in pool:
        if other_card is card:
            continue
        answer = other_card["answer"].strip()
        if not answer or answer in seen:
            continue
        seen.add(answer)
        same_lecture = other_card["lecture"] == card["lecture"]
        same_type = other_card["type"] == card["type"]
        if same_lecture and same_type:
            rank = 0
        elif same_lecture:
            rank = 1
        elif same_type:
            rank = 2
        else:
            rank = 3
        buckets[rank].append(answer)

    distractors: list[str] = []
    for bucket in buckets:
        rng.shuffle(bucket)
        for answer in bucket:
            distractors.append(answer)
            if len(distractors) == n - 1:
                break
        if len(distractors) == n - 1:
            break

    options = distractors + [correct]
    rng.shuffle(options)
    return options


def wrap(text: str, indent: str) -> str:
    width = 88
    return textwrap.fill(
        text,
        width=width,
        initial_indent=indent,
        subsequent_indent=" " * len(indent),
    )


def prompt(message: str) -> str:
    try:
        return input(message).strip()
    except EOFError:
        print()
        raise SystemExit(0)


def choose_lecture(cards: list[dict[str, str]]) -> list[dict[str, str]]:
    codes = lectures_in(cards)
    counts = {code: sum(card["lecture"] == code for card in cards) for code in codes}
    print(paint(f"\nIDS flashcards  ({len(cards)} cards)\n", "1"))
    print(f"  {paint('0', '1')}   all lectures{' ' * 42}{len(cards):>4}")
    for index, code in enumerate(codes, start=1):
        title = lecture_title(code)
        label = f"{code}  {title}"
        print(f"  {paint(str(index), '1')}   {label:<48}{counts[code]:>4}")
    print("\nType a number, a lecture code (e.g. 06), or q to quit.")

    by_index = {str(i): code for i, code in enumerate(codes, start=1)}
    while True:
        raw = prompt("Lecture: ").lower()
        if raw in {"q", "quit", "exit"}:
            raise SystemExit(0)
        if raw in {"0", "all", "a"}:
            return cards
        if raw in by_index:
            code = by_index[raw]
            return [card for card in cards if card["lecture"] == code]
        normalized = raw.zfill(2)
        if normalized in counts:
            return [card for card in cards if card["lecture"] == normalized]
        print("Unknown lecture. Use the menu number or a code like 02.")


def ask(card: dict[str, str], options: list[str], index: int, total: int) -> str:
    """Return 'correct', 'wrong', or 'skip'."""
    header = f"[{index}/{total}]  L{card['lecture']} {lecture_title(card['lecture'])}  ·  {card['priority']}"
    print("\n" + paint(header, "36"))
    print(wrap(card["question"], ""))
    print()
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    for letter, option in zip(letters, options):
        print(wrap(option, f"  {letter}) "))
    print(paint("\nA–D, s = skip, q = quit", "2"))

    correct_letter = letters[options.index(card["answer"].strip())]
    while True:
        raw = prompt("Answer: ").lower()
        if raw in {"q", "quit", "exit"}:
            raise KeyboardInterrupt
        if raw in {"s", "skip", ""}:
            if raw == "":
                print("Type A–D, s, or q.")
                continue
            print(paint(f"Skipped. Answer: {correct_letter}) {card['answer'].strip()}", "33"))
            return "skip"
        if raw.upper() in letters[: len(options)]:
            picked = raw.upper()
            if picked == correct_letter:
                print(paint("Correct.", "32"))
                return "correct"
            print(paint(f"Wrong. Correct answer: {correct_letter}) {card['answer'].strip()}", "31"))
            return "wrong"
        print(f"Type a letter from A to {letters[len(options) - 1]}, s, or q.")


def run_quiz(cards: list[dict[str, str]], rng: random.Random) -> None:
    order = cards[:]
    rng.shuffle(order)
    correct = wrong = skipped = 0
    missed: list[tuple[dict[str, str], str]] = []
    total = len(order)
    try:
        for index, card in enumerate(order, start=1):
            options = choices_for(card, cards, rng)
            result = ask(card, options, index, total)
            if result == "correct":
                correct += 1
            elif result == "wrong":
                wrong += 1
                missed.append((card, "wrong"))
            else:
                skipped += 1
                missed.append((card, "skip"))
    except KeyboardInterrupt:
        print(paint("\nStopped early.", "33"))

    answered = correct + wrong
    print("\n" + paint("Score", "1"))
    if answered:
        pct = 100 * correct / answered
        print(f"  {correct}/{answered} correct ({pct:.0f}%),  {wrong} wrong,  {skipped} skipped")
    else:
        print(f"  no answers yet,  {skipped} skipped")

    if missed:
        print(paint("\nReview", "1"))
        for card, kind in missed:
            tag = "wrong" if kind == "wrong" else "skipped"
            print(f"\n  [{tag}] {card['question']}")
            print(wrap(card["answer"].strip(), "    "))


def filter_cards(cards: list[dict[str, str]], lecture: str | None, must: bool) -> list[dict[str, str]]:
    chosen = cards
    if lecture:
        code = "all" if lecture.lower() in {"all", "0"} else lecture.zfill(2)
        known = set(lectures_in(cards))
        if code != "all" and code not in known:
            known_list = ", ".join(sorted(known))
            raise SystemExit(f"Unknown lecture {lecture!r}. Known: {known_list}, or all.")
        if code != "all":
            chosen = [card for card in cards if card["lecture"] == code]
    if must:
        chosen = [card for card in chosen if card["priority"] == "Must"]
    if not chosen:
        raise SystemExit("No cards match that filter.")
    return chosen


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Multiple-choice quiz over output/flashcards.csv")
    parser.add_argument("--lecture", help="Lecture code, e.g. 06. Omit to choose from a menu.")
    parser.add_argument("--must", action="store_true", help="Only Must-know cards.")
    parser.add_argument("--seed", type=int, help="Shuffle seed, for a repeatable order.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if not CSV_PATH.exists():
        raise SystemExit(f"Cannot find {CSV_PATH}")
    cards = load_cards()
    rng = random.Random(args.seed)
    try:
        if args.lecture or args.must:
            selected = filter_cards(cards, args.lecture, args.must)
        else:
            selected = choose_lecture(cards)
    except KeyboardInterrupt:
        print()
        raise SystemExit(0)
    codes = lectures_in(selected)
    if len(codes) == 1:
        label = f"L{codes[0]} {lecture_title(codes[0])}"
    else:
        label = "all lectures"
    print(paint(f"\n{len(selected)} cards from {label}. Shuffled.\n", "1"))
    run_quiz(selected, rng)


if __name__ == "__main__":
    main()
