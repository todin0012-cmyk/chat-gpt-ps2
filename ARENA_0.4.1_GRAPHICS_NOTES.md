# Arena PS2 0.4.1 — graphics rebuild

- Replaces only the fighter renderer in `src/render.c` after extracting `arena-ps2-0.4.0.zip`.
- Keeps game logic, controls, gameplay, and every `src/audio*` source unchanged.
- The build pipeline checks audio-source SHA-256 before/after the patch, runs host regression tests, and compiles both SOUND=1 and SOUND=0 PS2 ELFs.
- The known-good 0.3.8 ELF is not modified.
