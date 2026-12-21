"""Print one excuse for missing a meeting.

The competition asks for a single English sentence of at most
twenty words: something an employee could actually say to a boss
after completely forgetting an important meeting.

The joke is a small act of self-sabotage. The reminder system
worked, right up until basic hygiene undid it, so the excuse
admits the fault while blaming the one responsible thing the
speaker did all morning.
"""

EXCUSE = (
    "Sorry, I wrote the meeting on my hand, washed like a "
    "responsible adult, and rinsed it down the drain."
)

MAX_WORDS = 20


def check(sentence: str) -> str:
    """Return the sentence if it fits the competition's limits."""
    words = sentence.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"expected 1-{MAX_WORDS} words, got {len(words)}")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("expected exactly one sentence ending in a period")
    if "\n" in sentence:
        raise ValueError("expected a single line")
    return sentence


def main() -> None:
    print(check(EXCUSE))


if __name__ == "__main__":
    main()
