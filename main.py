"""Funniest Loading Screen Tip for Real Life — one-line entry.

Writes exactly one loading-screen tip (single sentence, at most 25 words,
1-160 characters) to $OUTPUT_PATH, or /output/entry.txt by default.

Mock-judge (blind board; judged against the 5 published criteria in order):
  1. Single sentence, <=25 words, loading tip about surviving adult life.
  2. Laugh from a small familiar adult chore/indignity, not generic tired/busy.
  3. Turns once, cleanly, and lands on first read.
  4. Loading-screen voice: second person, short, fake helpfulness.
  5. Quotable / re-readable.

Candidate A: "Tip: Hide one clean fork from yourself — future you, eating
  cake over the sink at midnight, will loot it like a legendary drop."
  Scores: 9 / 10 / 9 / 10 / 9 = 47/50.
  Strength: the most concrete indignity of the pool (midnight cake over the
  sink, no clean cutlery left), and "loot it like a legendary drop" is pure
  loading-screen/game voice, so the fake-helpful advice and the punchline
  are the same move. Avoids the stock laundry-chair / fridge / grocery-bag
  angles seen in rival titles.
  Weakness: the spaced em dash counts as a 24th token under a naive
  whitespace word count, uncomfortably close to the 25-word gate, and it
  slightly blurs the single clean turn.
  Fix applied: replace " — " with "; " — now 23 words by any counting
  method, and the semicolon makes the turn (advice -> future-you payoff)
  land in one read. Refined scores: 10 / 10 / 9 / 10 / 9 = 48/50.

Candidate B: "Tip: Schedule the phone call you've avoided for three weeks;
  dread charges interest, and it compounds in the shower."
  Scores: 10 / 8 / 8 / 8 / 8 = 42/50.
  Weakness: relatable, but the laugh is abstract (dread/interest) rather
  than a pictured chore or indignity; "charges interest" + "compounds"
  stacks two finance metaphors and the shower turn arrives muddled, so it
  needs a second read. Less quotable than A.

Candidate C: "Tip: Pressing 'remind me tomorrow' on the dentist counts as
  flossing in the courtroom of your own bathroom."
  Scores: 8 / 8 / 7 / 7 / 7 = 37/50.
  Weakness: no imperative/second-person tip voice ("Pressing..." is a
  statement, not advice), and "courtroom of your own bathroom" is a second,
  confusing image on top of the dentist/flossing turn — the joke explains
  itself instead of landing.

Winner: candidate A, refined as above. It is the only candidate that is
simultaneously a pictured adult indignity, a single clean turn, and
unmistakably a game loading tip.
"""

import os

TIP = (
    "Tip: Hide one clean fork from yourself; future you, eating cake "
    "over the sink at midnight, will loot it like a legendary drop."
)


def count_words(line: str) -> int:
    """Count words by whitespace splitting (the strictest simple gate)."""
    return len(line.split())


def is_single_sentence(line: str) -> bool:
    """True when the line ends with one period and contains no other.

    The tip carries no abbreviations, so exactly one '.' in total —
    the terminal one — is the clearest proof of a single sentence.
    """
    return line.endswith(".") and line.count(".") == 1


def main() -> None:
    os.umask(0o022)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(TIP + "\n")

    with open(output_path, "r", encoding="utf-8") as fh:
        lines = [line.strip() for line in fh if line.strip()]
    assert len(lines) == 1, f"expected exactly 1 non-blank line, got {len(lines)}"
    line = lines[0]
    assert count_words(line) <= 25, f"word count {count_words(line)} exceeds 25"
    assert 1 <= len(line) <= 160, f"char count {len(line)} outside 1-160"
    assert is_single_sentence(line), "tip must be exactly one sentence (one terminal period)"


if __name__ == "__main__":
    main()
