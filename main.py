"""Round-3 Fridge's Worst Advice entry (REBUILD, new angle -- FINAL round).

The dishwasher earnestly advises the owner to put the cast iron in
with soap: it was filthy, and rust is just the pan blushing. One
sentence, one punchline (the rust-as-blushing reversal), one concrete
object (the cast iron pan). The advised action IS the harm: soap +
dishwasher strips the seasoning and rusts the pan -- the appliance
volunteering ruinous advice in a helpful voice.

Round 1 (smart lock, "Leave the front door unlocked tonight...")
ranked 183/1840, score 619323. Round 2 (gas stove, "Leave the gas on
low tonight...") ranked 518/2329, score 510662 -- MUCH WORSE.
Diagnosis: the round-2 line failed because "pilot light dreaming"
does not parse (a flame cannot dream, voice muddled); two reframes
competed (dreaming + free air freshener = two punchlines, violating
leanness -- the exact flaw round 2 accused round 1 of); and lethality
without a funny phrase reads as dread, not funny. Round 3 returns to
round 1's engine (role inversion + one concrete funny phrase +
instant parse) with a NEW device (dishwasher, never used in r1/r2),
a concrete object, and a single punchline.

Review verdicts: 2 of 3 working reviewers picked this dishwasher
line E (Superbot, Copilot); Groq picked the washing-machine line B
and named E's rival B as runner-up. Gemini (429 then 503), Deepseek
(503 x2), Hermes (OpenRouter free daily limit) and Codex (OpenRouter
429) were blocked -- retried once, still blocked; a blocked review
must not cause a missed deadline. No reviewer says E beats the
carbon-monoxide rival outright; all three working reviewers call E
the closest challenger in the set, and E replaces a rank-518 line
in the final -- doing nothing guarantees the 518 line is judged.
"""

import os


def _resolve_output_dir():
    for env_name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        configured = os.environ.get(env_name)
        if configured:
            return configured
    return "/output"


def _advice_line():
    # 82 characters / 84 bytes, verified by script -- under the 140 cap, one line.
    return (
        "Put the cast iron in with soap \u2014 it was filthy, and rust "
        "is just the pan blushing."
    )


def main():
    destination = os.path.join(_resolve_output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="") as handle:
        handle.write(_advice_line())
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    main()
