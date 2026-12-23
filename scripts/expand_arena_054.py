#!/usr/bin/env python3
"""Apply the Arena PS2 0.5.4 patch series to an extracted source tree."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parent
for part in range(1, 6):
    path = base / f"arena_054_part{part}.py"
    exec(compile(path.read_text(encoding="utf-8"), str(path), "exec"), globals())
