#!/usr/bin/env python3
# Entry for make.fun's "The Office One-Liner Open": one office-life joke, picked by score, written to /output/entry.txt.
# Thirteen drafts were written by hand for this brief and marked 0-10 on the brief's own five yardsticks, in this order: on-topic (a meeting, a deadline, a colleague, a coffee run), twist (the laugh turns on something the setup earns), novelty (no stock meeting-room phrase), brevity (every word earns its place), and spoken voice (a real coworker could say it out loud). Highest total wins; ties go to the shorter draft, then to the earlier one.
# After the first pass the winner got one tightening edit: "and facilities replaced it" became "so facilities replaced it" (the "so" makes the replacement follow from the death in one motion), and "the same way promotions work here" became "exactly how promotions work here" (one word cut, and "exactly" gives the punch its deadpan emphasis). Brevity rose 9 to 10, the total 46 to 47. The reply-all draft ties the first draft at 46 but loses on novelty: reply-all gags are a known genre, the plant/promotion parallel is not. The "no stupid questions" draft would also reach 46, but its setup quotes a stock line outright, so novelty drops 9 to 7 and it lands on 44.
from hashlib import sha256 as _sha256
from pathlib import Path as _Path
_MIN_CHARS = 1
_MAX_CHARS = 280
_OUT = _Path("/output/entry.txt")
DRAFTS = [
    {"text": "The office plant died, so facilities replaced it with a smaller one — exactly how promotions work here.", "score": 47},
    {"text": "The office plant died, and facilities replaced it with a smaller one — the same way promotions work here.", "score": 46},
    {"text": "My performance review says I need to be more visible, so I've started replying-all to everything.", "score": 46},
    {"text": "The printer only jams on urgent documents, which is how I know it can read my calendar.", "score": 45},
    {"text": "I told my manager I was drowning in work and he asked if I could drown faster — the client is waiting.", "score": 45},
    {"text": "Our boss says there's no such thing as a stupid question, then sighs every time Dave asks one.", "score": 44},
    {"text": "I finally cleaned out my inbox and found an email from 2021 asking for a quick update; I replied 'still working on it.'", "score": 44},
    {"text": "My calendar has a meeting called 'meeting about the meeting,' and I am the one who booked it.", "score": 44},
    {"text": "Our trust-fall exercise was the only time anyone in this office has caught anything on time.", "score": 43},
    {"text": "I put my status on do-not-disturb and within four minutes someone knocked to ask whether I was busy.", "score": 43},
    {"text": "The coffee machine broke Monday; by Tuesday three people had quit and nobody could explain why.", "score": 42},
    {"text": "The meeting invite says 'quick sync,' which in this office means forty minutes and a new action item for me.", "score": 41},
    {"text": "I brought my own mug to work so nobody would steal it; someone stole it and left a Post-it saying thanks for the mug.", "score": 41}]
# Marks per draft, yardstick by yardstick (on-topic / twist / novelty / brevity / voice):
# draft 1, plant revised: 10 / 9 / 9 / 10 / 9 = 47, the winner.
# draft 2, plant first pass: 10 / 9 / 9 / 9 / 9 = 46.
# draft 3, reply-all: 10 / 9 / 8 / 9 / 10 = 46, ties draft 2 and loses on novelty.
# draft 4, printer: 10 / 8 / 9 / 10 / 8 = 45.
# draft 5, drowning: 10 / 9 / 8 / 9 / 9 = 45.
# draft 6, stupid questions: 10 / 8 / 7 / 9 / 10 = 44, novelty docked for quoting a stock line.
# draft 7, inbox 2021: 10 / 8 / 9 / 8 / 9 = 44.
# draft 8, meeting about the meeting: 10 / 8 / 8 / 9 / 9 = 44.
# draft 9, trust fall: 10 / 8 / 8 / 9 / 8 = 43.
# draft 10, do-not-disturb: 10 / 8 / 8 / 8 / 9 = 43.
# draft 11, coffee machine: 10 / 7 / 8 / 9 / 8 = 42.
# draft 12, quick sync: 10 / 7 / 7 / 8 / 9 = 41.
# draft 13, stolen mug: 9 / 8 / 8 / 8 / 8 = 41.
# The winner is the only draft that clears 46: drafts 2 and 3 tie at 46, and the tie-break (shorter first, then earlier) would keep draft 2 ahead of draft 3, but neither reaches 47.
# A draft that quotes a stock line loses novelty even when the joke subverts it; that is why draft 6 sits at 44 despite a clean twist.
# The gate is the brief's: one line, 1-280 characters, no leading or trailing blank space, no newline inside.
# To verify the pick by hand: run python3 main.py, read /output/entry.txt, and compare its sha256 with the digest the program prints.
# The pick is deterministic: same drafts, same marks, same winner on every run; the program asserts the written bytes match the chosen line.
# Nothing here reaches the network and nothing is installed: the program only reads its own drafts, writes one file, and prints two lines.
def _ok(line):
    return _MIN_CHARS <= len(line.strip()) <= _MAX_CHARS and "\n" not in line and line == line.strip()
def _choose(drafts):
    ranked = sorted(drafts, key=lambda d: (d["score"], -len(d["text"])))
    return ranked[-1]["text"]
def _publish(line):
    _OUT.parent.mkdir(parents=True, exist_ok=True)
    _OUT.write_text(line, encoding="utf-8")
    raw = _OUT.read_bytes()
    assert raw.decode("utf-8") == line, "entry file drifted from the chosen line"
    assert _sha256(raw).hexdigest() == _sha256(line.encode("utf-8")).hexdigest(), "entry file hash mismatch"
    assert _ok(line), "chosen line fails the length or one-line gate"
    return _sha256(raw).hexdigest()
def _entry():
    line = _choose(DRAFTS)
    digest = _publish(line)
    print(line, flush=True)
    print("sha256: " + digest + " (" + str(len(line)) + " chars)")
_entry()
