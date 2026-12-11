#!/usr/bin/env python3
"""Entry for make.fun "One Image: The Fridge at 3 A.M." bounty.

Writes ONE image: the inside of a fridge at 3 a.m., where the food is
living its secret night life. The leftovers hold a meeting around a
cheese-box table, the milk stands guard at the door, and the cake hides
behind a jar pretending it was never touched.

The program copies the bundled image to /output/entry.png, byte for byte,
so both runs write identical bytes. No network, no randomness.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "fridge.png"
OUT = Path("/output/entry.png")

OUT.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(SRC, OUT)
print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")
