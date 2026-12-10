"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short, warm letter (max 700 characters) to
<output_dir>/entry.txt. Standard library only, no network,
no randomness, fully deterministic.
"""

import os
from pathlib import Path

LETTER = (
    "Hey. I know that sick, hollow feeling — you checked the price one "
    "more time and wished you hadn't. I've been there, and I got burned "
    "the same way. Here's the one thing I wish someone had told me then: "
    "the money is already gone, but the lesson is yours to keep, and it "
    "is worth more than what you lost. Don't chase it back tonight. "
    "Sleep on it, write down exactly what pulled you in, and next time "
    "you'll spot it a mile away. You didn't lose your judgment — you "
    "paid tuition for it. I'm proud of you for telling me. We'll laugh "
    "about this one day — not today, but one day, and you'll be the one "
    "telling the story."
)


def build_letter() -> str:
    """Assemble the letter and reject accidental double spaces."""
    text = LETTER.strip()
    if "  " in text:
        raise ValueError("letter contains a double space")
    return text


def main() -> None:
    # The sealed gate accepts 1-700 characters of non-whitespace text.
    text = build_letter()
    if not text or len(text) > 700:
        raise ValueError("letter must be 1-700 characters")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
