#!/usr/bin/env python3
"""Arena PS2 0.3.6: restaura a sequencia audsrv padrao e instrumenta cada etapa."""
from pathlib import Path
import sys

root = Path(sys.argv[1])
audio = root / "src/audio_ps2.c"
src = audio.read_text()

# O sample oficial do PS2SDK inicializa SIF RPC, carrega LIBSD da ROM,
# carrega audsrv e so entao chama audsrv_init. Nao usa FREESD.
if '#include "gfx.h"' not in src:
    src = src.replace('#include "audio.h"', '#include "audio.h"\n#include "gfx.h"\n#include "font.h"')

# Remove declarations of the optional FREESD module; 0.3.6 uses BIOS LIBSD.
fre_block = """#ifdef HAVE_FREESD
extern unsigned char freesd_irx[];
extern unsigned int  size_freesd_irx;
#endif
"""
if fre_block in src:
    src = src.replace(fre_block, "", 1)

helper = '''
static void snd_stage(const char *message)
{
    gfx_begin();
    font_text_center(320, 210, 3, message, 255, 255, 255);
    gfx_end();
}
'''
if "static void snd_stage(" not in src:
    marker = "static int target_bytes;"
    if marker not in src:
        raise SystemExit("nao encontrou declaracoes de estado do audio")
    end = src.index("\n", src.index(marker)) + 1
    src = src[:end] + helper + src[end:]

# Reativa a inicializacao RPC como no exemplo oficial do PS2SDK.
if "    /* RPC ja inicializado por pad_init(); nao reinicializar aqui. */" in src:
    src = src.replace("    /* RPC ja inicializado por pad_init(); nao reinicializar aqui. */",
                      '    snd_stage("0.3.6: INICIANDO RPC");\n    SifInitRpc(0);', 1)
elif "    SifInitRpc(0);" in src:
    src = src.replace("    SifInitRpc(0);",
                      '    snd_stage("0.3.6: INICIANDO RPC");\n    SifInitRpc(0);', 1)
else:
    raise SystemExit("nao encontrou ponto de inicializacao SIF RPC")

# Remove o ramo FREESD, que era carregado automaticamente pelo ambiente de build.
start = src.find("#ifdef HAVE_FREESD", src.find("void snd_init"))
end = src.find("#endif", start)
if start < 0 or end < 0:
    raise SystemExit("nao encontrou ramo HAVE_FREESD em snd_init")
end += len("#endif")
replacement = '''    snd_stage("0.3.6: CARREGANDO LIBSD");
    id = SifLoadModule("rom0:LIBSD", 0, NULL);
    if (id < 0) {
        printf("arena: LIBSD da ROM falhou: %d\\n", id);
        snd_stage("ERRO AO CARREGAR LIBSD");
        snd_ok = 0;
        return;
    }
'''
src = src[:start] + replacement + src[end:]

# Estagios visiveis isolam a chamada exata que bloqueia, se houver.
old = '''    ret = 0;
    id = SifExecModuleBuffer(audsrv_irx, size_audsrv_irx, 0, NULL, &ret);'''
new = '''    snd_stage("0.3.6: CARREGANDO AUDSRV");
    ret = 0;
    id = SifExecModuleBuffer(audsrv_irx, size_audsrv_irx, 0, NULL, &ret);'''
if old not in src: raise SystemExit("nao encontrou carregamento audsrv")
src = src.replace(old, new, 1)

old = '''    ret = audsrv_init();
    if (ret != 0) {'''
new = '''    snd_stage("0.3.6: INICIANDO AUDSRV");
    ret = audsrv_init();
    if (ret != 0) {'''
if old not in src: raise SystemExit("nao encontrou audsrv_init")
src = src.replace(old, new, 1)
src = src.replace('''        snd_ok = 0;
        return;
    }

    fmt.freq = AUDIO_RATE;''',
'''        snd_ok = 0;
        snd_stage("FALHA NA INICIALIZACAO DO AUDIO");
        return;
    }
    snd_stage("0.3.6: CONFIGURANDO AUDIO");

    fmt.freq = AUDIO_RATE;''', 1)

# audsrv_available() mede espaco livre, nao capacidade total do ring buffer.
# O codigo antigo usava esse valor como capacidade e podia abortar o audio.
old = '''    ring_total = audsrv_available();
    if (ring_total < CHUNK_BYTES * 2) { printf("arena: buffer de audio pequeno demais\\n"); return; }
    target_bytes = CHUNK_BYTES * 4;
    if (target_bytes > ring_total / 2) target_bytes = ring_total / 2;

    audio_core_init();
    snd_ok = 1;
    snd_frame();'''
new = '''    target_bytes = CHUNK_BYTES * 4;

    audio_core_init();
    snd_ok = 1;
    snd_stage("0.3.6: AUDIO PRONTO");
    snd_frame();'''
if old not in src: raise SystemExit("nao encontrou calculo antigo do buffer")
src = src.replace(old, new, 1)

old = '''        int avail = audsrv_available();
        if (avail < CHUNK_BYTES) break;
        if (ring_total - avail >= target_bytes) break;'''
new = '''        int avail = audsrv_available();
        int queued = audsrv_queued();
        if (avail < CHUNK_BYTES) break;
        if (queued >= target_bytes) break;'''
if old not in src: raise SystemExit("nao encontrou logica de preenchimento")
src = src.replace(old, new, 1)
src = src.replace("static int ring_total;                    /* tamanho do buffer do audsrv (medido) */\n", "", 1)
audio.write_text(src)

main = root / "src/main.c"
m = main.read_text()
m = m.replace("INICIANDO AUDIO...", "INICIANDO AUDIO 0.3.6...", 1)
if "INICIANDO AUDIO 0.3.6" not in m:
    raise SystemExit("nao conseguiu atualizar marcador de versao na tela inicial")
main.write_text(m)

mk = root / "Makefile"
s = mk.read_text()
old = '''FREESD_IRX = $(PS2SDK)/iop/irx/freesd.irx
BIN2C ?= $(PS2SDK)/bin/bin2c'''
new = '''BIN2C ?= $(PS2SDK)/bin/bin2c'''
if old not in s: raise SystemExit("nao encontrou definicao FREESD_IRX")
s = s.replace(old, new, 1)
old = '''ifneq ($(wildcard $(FREESD_IRX)),)
EE_OBJS += src/freesd_irx.o
EE_CFLAGS += -DHAVE_FREESD
endif'''
if old not in s: raise SystemExit("nao encontrou ativacao automatica FREESD")
s = s.replace(old, '''# 0.3.6 usa LIBSD da ROM (sequencia padrao do PS2SDK); FREESD fica desativado.''', 1)
old = '''src/freesd_irx.c: $(FREESD_IRX)
	$(BIN2C) $< $@ freesd_irx
'''
s = s.replace(old, "", 1)
s = s.replace("src/freesd_irx.c src/freesd_irx.o ", "", 1)
mk.write_text(s)

print("0.3.6: LIBSD da ROM + SifInitRpc restaurado + marcadores por etapa + fila audsrv corrigida.")
