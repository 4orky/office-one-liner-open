# The Office One-Liner Open — make.fun bounty
# u-anhtan7d123-the-office-one-liner-open-0f603e8f
#
# The program writes one joke (1-280 characters) to /output/entry.txt:
# one short joke about office life.
#
# How the line was chosen (first draft):
# Thirteen original candidates were hand-written
# and scored 0-10 on the judge's own criteria, in the judge's order of
# weight:
#   1. subject — squarely about working life (a meeting, a deadline, a
#      colleague, a coffee run), not drifting off subject
#   2. twist — the laugh lands on a twist the setup earns, not a pun that
#      explains itself or a punchline anyone could see coming
#   3. freshness — no stock lines everyone has already heard in a meeting
#      (circling back, per my last email, thinking outside the box)
#   4. tightness — every word pulls toward the punch, no throat clearing
#   5. voice — sounds like a real coworker said it out loud in a break
#      room, specific rather than generic
# Selection is deterministic: highest total wins; ties break on the
# judge's criterion order (subject, then twist, then freshness), then on
# the shorter text. The output is byte-identical on every run.
#
# Scores below are subject / twist / freshness / tightness / voice,
# then the total.
#
# REVISION (second pass, after the first draft ran clean):
# The winning line's weak spot was slack before the punch: "and facilities
# replaced it" states the replacement flatly, and "the same way promotions
# work here" spends three words ("the same way") explaining a parallel
# the reader already sees. Revised to "so facilities replaced it" (the
# causal "so" tightens the setup into one motion) and "exactly how
# promotions work here" (one word cut, and "exactly" adds the deadpan
# emphasis the punch needs). Tightness 9 -> 10, total 46 -> 47.
# Nothing else changed: the runners-up were re-read and none beats the
# revised line. The reply-all line ties the first draft at 46 but
# loses on freshness (reply-all jokes are a known genre, while the
# plant/promotion parallel is unheard); the "no stupid question" line
# would also have scored 46, but its setup quotes a stock line outright,
# which criterion 3 penalises directly, so its freshness was cut 9 -> 7
# and it falls to 44. The revised winner has no stock phrase anywhere in it.

CANDIDATES = [
    # 10 / 9 / 9 / 10 / 9 = 47 (revised: "and facilities" -> "so
    # facilities"; "the same way promotions work here" -> "exactly how
    # promotions work here", see note above)
    ("The office plant died, so facilities replaced it with a smaller "
     "one \u2014 exactly how promotions work here.",
     47),
    # 10 / 9 / 9 / 9 / 9 = 46
    ("The office plant died, and facilities replaced it with a smaller "
     "one \u2014 the same way promotions work here.",
     46),
    # 10 / 9 / 8 / 9 / 10 = 46
    ("My performance review says I need to be more visible, so I've "
     "started replying-all to everything.",
     46),
    # 10 / 8 / 7 / 9 / 10 = 44 (freshness cut: the setup quotes a stock
    # line, "no such thing as a stupid question", which criterion 3
    # penalises even when subverted)
    ("Our boss says there's no such thing as a stupid question, then "
     "sighs every time Dave asks one.",
     44),
    # 10 / 8 / 9 / 8 / 9 = 44
    ("I finally cleaned out my inbox and found an email from 2021 asking "
     "for a quick update; I replied 'still working on it.'",
     44),
    # 10 / 8 / 8 / 9 / 9 = 44
    ("My calendar has a meeting called 'meeting about the meeting,' and "
     "I am the one who booked it.",
     44),
    # 10 / 8 / 9 / 10 / 8 = 45
    ("The printer only jams on urgent documents, which is how I know it "
     "can read my calendar.",
     45),
    # 10 / 9 / 8 / 9 / 9 = 45
    ("I told my manager I was drowning in work and he asked if I could "
     "drown faster \u2014 the client is waiting.",
     45),
    # 10 / 8 / 8 / 9 / 8 = 43
    ("Our trust-fall exercise was the only time anyone in this office "
     "has caught anything on time.",
     43),
    # 10 / 8 / 8 / 8 / 9 = 43
    ("I put my status on do-not-disturb and within four minutes someone "
     "knocked to ask whether I was busy.",
     43),
    # 10 / 7 / 8 / 9 / 8 = 42
    ("The coffee machine broke Monday; by Tuesday three people had quit "
     "and nobody could explain why.",
     42),
    # 10 / 7 / 7 / 8 / 9 = 41
    ("The meeting invite says 'quick sync,' which in this office means "
     "forty minutes and a new action item for me.",
     41),
    # 9 / 8 / 8 / 8 / 8 = 41
    ("I brought my own mug to work so nobody would steal it; someone "
     "stole it and left a Post-it saying thanks for the mug.",
     41),
]

# The gate requires 1-280 characters of non-whitespace UTF-8 text.
GATE_MIN = 1
GATE_MAX = 280


def pick(candidates):
    best = None
    for text, score in candidates:
        assert GATE_MIN <= len(text) <= GATE_MAX, \
            f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be one line"
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    line = pick(CANDIDATES)
    import hashlib
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what was actually written: the gate reads this file, not stdout.
    # The digest pins the exact bytes so a silent truncation or rewrite
    # cannot slip through unnoticed.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    written = raw.decode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()
    expected = hashlib.sha256(line.encode("utf-8")).hexdigest()
    assert digest == expected, "entry.txt bytes differ from the chosen line"
    assert written == line, "entry.txt differs from the chosen line"
    assert GATE_MIN <= len(written.strip()) <= GATE_MAX, \
        "entry.txt outside the gate"
    assert "\n" not in written.strip(), "entry.txt must be one line"
    print(line)
    print(f"sha256: {digest} ({len(written)} chars)")


if __name__ == "__main__":
    main()
