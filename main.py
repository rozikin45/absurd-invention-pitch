"""One-Sentence Absurd Invention Pitch entry.

The line is a constant string, so the program is fully deterministic:
no randomness, no clock, no network, no file reads. Every run writes
the exact same sentence to entry.txt in the output directory.

The pitch (one sentence, 1-220 characters):
  The GuiltTrip Charger shames your apps into closing themselves
  the moment your battery hits 1%, buying your phone the thirty
  seconds it needs to reach a plug.

Why this line: the annoyance is tiny and universal (phone dying at 1%),
the invention is absurd yet weirdly plausible (a charger that shames
your apps into quitting), and the laugh comes from the invention itself
— a charger that guilt-trips software — not from a joke bolted on at
the end. "Shames" is sharper than "sweet-talks": the charger does not
negotiate, it bullies, which is the funny mechanism.
"""

import os
from pathlib import Path

LINE = (
    "The GuiltTrip Charger shames your apps into closing themselves "
    "the moment your battery hits 1%, buying your phone the thirty "
    "seconds it needs to reach a plug."
)

# Gate guard: the entry must stay a single sentence of 1-220 characters.
assert 1 <= len(LINE) <= 220, "entry line must be 1-220 characters"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert LINE.strip(), "entry must not be whitespace-only"
assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be one sentence"

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

# Post-write verification: what landed must be exactly the line.
written = (output_dir / "entry.txt").read_text(encoding="utf-8")
assert written == LINE, "verification failed: entry.txt does not match the line"
print(f"wrote {len(LINE)} chars to {output_dir / 'entry.txt'}")
