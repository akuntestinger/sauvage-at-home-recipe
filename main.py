#!/usr/bin/env python3
"""Sauvage at Home - DIY Inspired-By Eau de Toilette recipe (10 ml, 15%).

Writes the recipe text to /output/entry.txt for make.fun bounty
u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.
Python 3 stdlib only. Deterministic: same bytes every run.
"""

import hashlib
from pathlib import Path

ENTRY = """Sauvage at Home - DIY Inspired-By Eau de Toilette (10 ml, 15%)

CONCENTRATE - 30 drops (1.5 ml), add in this order:
Base: ambroxan 10% solution 5 drops, vanilla absolute 4 drops.
Heart: lavender 6 drops, Sichuan pepper 3 drops, star anise 2 drops.
Top: Calabrian bergamot (bergaptene-free) 10 drops.

METHOD
1. Combine in a 10 ml amber glass bottle; swirl gently. Macerate concentrate 48 hours in a cool, dark place.
2. Add 8.5 ml perfumer's alcohol (96%). Seal, shake 30 seconds.
3. Rest 14 days, shaking daily. Filter if cloudy, then decant. Final concentration: 15% - eau de toilette.

WHY IT WORKS
Bright bergamot opens first, then peppered lavender with sweet-spicy anise, drying down to mineral-ambery ambroxan warmed by vanilla.

SAFETY
Patch test: 1 drop diluted on inner forearm, wait 24 hours. Alcohol is flammable - no flames, mix in a ventilated room. Store in amber glass, cool and dark, away from children and pets. Do not apply before sun exposure."""

REQUIRED_NOTES = ("bergamot", "pepper", "lavender", "anise", "ambroxan", "vanilla")
REQUIRED_MARKERS = ("15%", "48 hours", "14 days")
REQUIRED_SAFETY = ("patch test", "flammable", "ventilat", "store")


# Gate: the entry must stay a complete, safe recipe — all six scent notes,
# all three timing markers (48 h maceration, 14-day rest, 15% strength),
# and all four safety keywords must survive any future edit.
def check_entry() -> None:
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"entry is not valid UTF-8: {exc}")
    n = len(ENTRY)
    if not 1 <= n <= 1000:
        raise SystemExit(f"entry length {n} chars is outside the 1-1000 range")
    if not ENTRY.strip():
        raise SystemExit("entry is whitespace-only")
    missing = [note for note in REQUIRED_NOTES if note not in ENTRY.lower()]
    if missing:
        raise SystemExit(f"entry missing notes: {', '.join(missing)}")
    missing = [m for m in REQUIRED_MARKERS if m not in ENTRY]
    if missing:
        raise SystemExit(f"entry missing markers: {', '.join(missing)}")
    missing = [s for s in REQUIRED_SAFETY if s not in ENTRY.lower()]
    if missing:
        raise SystemExit(f"entry missing safety keywords: {', '.join(missing)}")


def main() -> None:
    check_entry()
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    data = ENTRY.encode("utf-8")
    path = out_dir / "entry.txt"
    path.write_bytes(data)
    path.chmod(0o644)
    print(f"chars: {len(ENTRY)}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
