#!/usr/bin/env python3
from pathlib import Path
import sys
p=Path(sys.argv[1])/"src/ui.c"
lines=p.read_text().splitlines()
clean=[line for line in lines if "Legacy update markers:" not in line]
p.write_text("\n".join(clean)+"\n")
print("Removed malformed legacy marker from ui.c")
