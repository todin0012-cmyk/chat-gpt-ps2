#!/usr/bin/env python3
from pathlib import Path
import sys
root=Path(sys.argv[1])
p=root/"src/audio_ps2.c"
s=p.read_text()
s=s.replace('static int ring_total;                    /* tamanho do buffer do audsrv (medido) */\n','')
s=s.replace('    ring_total = audsrv_available();\n    if (ring_total < CHUNK_BYTES * 2) { printf("arena: buffer de audio pequeno demais\\n"); return; }\n    target_bytes = CHUNK_BYTES * 4;\n    if (target_bytes > ring_total / 2) target_bytes = ring_total / 2;\n','    target_bytes = CHUNK_BYTES * 2;\n')
s=s.replace('    id = SifExecModuleBuffer(audsrv_irx, size_audsrv_irx, 0, NULL, &ret);\n    if (id < 0) { printf("arena: audsrv.irx falhou: %d\\n", id); return; }\n    if (audsrv_init() != 0) { printf("arena: audsrv_init falhou\\n"); return; }','    ret = 0;\n    id = SifExecModuleBuffer(audsrv_irx, size_audsrv_irx, 0, NULL, &ret);\n    if (id < 0 || ret < 0) { printf("arena: audsrv.irx falhou (id=%d status=%d)\\n", id, ret); return; }\n    ret = audsrv_init();\n    if (ret != 0) { printf("arena: audsrv_init falhou: %d\\n", ret); return; }')
s=s.replace('    for (guard = 0; guard < 8; guard++) {\n        int avail = audsrv_available();\n        if (avail < CHUNK_BYTES) break;\n        if (ring_total - avail >= target_bytes) break;','    for (guard = 0; guard < 2; guard++) {\n        int avail = audsrv_available();\n        if (avail < CHUNK_BYTES) break;')
if 'ring_total' in s or 'ret = audsrv_init();' not in s: raise SystemExit('audio 0.4.0 patch failed')
p.write_text(s)
main=root/"src/main.c"
m=main.read_text().replace("INICIANDO AUDIO...", "INICIANDO AUDIO 0.4.0...", 1)
main.write_text(m)
print("Audio 0.4.0: status de carregamento validado; buffer sem estimativa incorreta; fila limitada a dois blocos por frame.")
