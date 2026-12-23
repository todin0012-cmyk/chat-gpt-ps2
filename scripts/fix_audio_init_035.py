#!/usr/bin/env python3
"""Arena PS2 0.3.5: evita reinicializar o SIF RPC depois do pad_init."""
from pathlib import Path
import sys

root = Path(sys.argv[1])
audio = root / "src/audio_ps2.c"
src = audio.read_text()

# pad_init() ja faz SifInitRpc(0) depois do reset do IOP. Repetir a inicializacao
# do RPC dentro de snd_init() pode deixar a chamada RPC subsequente presa.
needle = "    SifInitRpc(0);"
if src.count(needle) != 1:
    raise SystemExit(f"esperava exatamente uma chamada SifInitRpc em audio_ps2.c; encontrei {src.count(needle)}")
src = src.replace(needle, "    /* RPC ja inicializado por pad_init(); nao reinicializar aqui. */", 1)
audio.write_text(src)

main = root / "src/main.c"
m = main.read_text()
old = '"INICIANDO AUDIO..."'
new = '"INICIANDO AUDIO 0.3.5..."'
if old not in m:
    raise SystemExit("nao encontrou tela de inicializacao de audio")
m = m.replace(old, new, 1)
main.write_text(m)

print("0.3.5: removida segunda inicializacao do SIF RPC; inicializacao do pad continua como proprietaria do RPC.")
