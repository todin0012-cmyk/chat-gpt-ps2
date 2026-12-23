#!/usr/bin/env python3
"""Arena PS2 0.5.3: make the Bezerk/Titan awakening reachable at 20 damage."""
from pathlib import Path
import sys

root = Path(sys.argv[1])
game = root / "src" / "game.c"
render = root / "src" / "render.c"

def replace_exact(path, old, new):
    text = path.read_text(encoding="utf-8")
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"expected exactly one occurrence in {path}: {old!r}; found {count}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")

# Keep L1 as the deliberate activation input; only lower the damage requirement.
replace_exact(game, "p->damage>=50.0f", "p->damage>=20.0f")
replace_exact(game, "50% PARA DESPERTAR", "20% PARA DESPERTAR")
replace_exact(game, "receber 50% de dano", "receber 20 pontos de dano")
replace_exact(render, 'd>=50?"L1: DESPERTAR":"50%: DESPERTAR"', 'd>=20?"L1: DESPERTAR":"20: DESPERTAR"')

# Guard against a partial patch or stale HUD threshold.
g = game.read_text(encoding="utf-8")
r = render.read_text(encoding="utf-8")
assert "p->damage>=20.0f" in g
assert "p->damage>=50.0f" not in g
assert "20% PARA DESPERTAR" in g
assert 'd>=20?"L1: DESPERTAR":"20: DESPERTAR"' in r
assert "50%: DESPERTAR" not in r
print("0.5.3 Titan balance verified: awakening threshold is 20 damage; L1 activation preserved.")
