#!/usr/bin/env python3
"""Corrige o carregamento dos módulos IOP de áudio do Arena 0.3.4."""
from pathlib import Path
import sys

root = Path(sys.argv[1])
path = root / "src/audio_ps2.c"
src = path.read_text()

old = """    id = SifExecModuleBuffer(freesd_irx, size_freesd_irx, 0, NULL, &ret);
    if (id < 0) { printf("arena: freesd falhou: %d\\n", id); return; }"""
new = """    id = SifExecModuleBuffer(freesd_irx, size_freesd_irx, 0, NULL, &ret);
    /* SifExecModuleBuffer devolve o status real pelo ponteiro ret.
       Conferir somente o ID pode deixar o jogo chamar audsrv sem servidor IOP,
       bloqueando indefinidamente dentro do RPC de inicializacao. */
    if (id < 0 || ret < 0) {
        printf("arena: freesd falhou (id=%d, status=%d)\\n", id, ret);
        snd_ok = 0;
        return;
    }"""
if old not in src:
    raise SystemExit("nao encontrou bloco freesd esperado")
src = src.replace(old, new)

old = """    id = SifExecModuleBuffer(audsrv_irx, size_audsrv_irx, 0, NULL, &ret);
    if (id < 0) { printf("arena: audsrv.irx falhou: %d\\n", id); return; }
    if (audsrv_init() != 0) { printf("arena: audsrv_init falhou\\n"); return; }"""
new = """    ret = 0;
    id = SifExecModuleBuffer(audsrv_irx, size_audsrv_irx, 0, NULL, &ret);
    /* O ID e o status sao campos distintos da API PS2SDK. */
    if (id < 0 || ret < 0) {
        printf("arena: audsrv.irx falhou (id=%d, status=%d)\\n", id, ret);
        snd_ok = 0;
        return;
    }
    ret = audsrv_init();
    if (ret != 0) {
        printf("arena: audsrv_init falhou: %d\\n", ret);
        snd_ok = 0;
        return;
    }"""
if old not in src:
    raise SystemExit("nao encontrou bloco audsrv esperado")
src = src.replace(old, new)
path.write_text(src)
print("audio_ps2.c corrigido: status de SifExecModuleBuffer validado antes do RPC audsrv")
