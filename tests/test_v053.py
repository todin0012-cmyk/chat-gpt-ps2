#!/usr/bin/env python3
"""Regression test for Arena 0.5.3 Titan awakening threshold."""
from pathlib import Path
import sys
root = Path(sys.argv[1])
game = (root / "src" / "game.c").read_text(encoding="utf-8")
render = (root / "src" / "render.c").read_text(encoding="utf-8")
assert "p->damage>=20.0f" in game, "Titan must awaken at 20 damage"
assert "p->damage>=50.0f" not in game, "Old 50-damage threshold remains"
assert "20% PARA DESPERTAR" in game, "Character description is stale"
assert 'd>=20?"L1: DESPERTAR":"20: DESPERTAR"' in render, "HUD threshold is stale"
assert "50%: DESPERTAR" not in render, "HUD still advertises 50"
print("PASS: Titan 20-damage threshold, HUD and description.")
