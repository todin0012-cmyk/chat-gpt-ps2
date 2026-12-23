#!/usr/bin/env python3
"""Aplica a atualizacao 0.3.2: novo lutador GELO, sem alterar o ZIP original."""
from pathlib import Path
import sys

root = Path(sys.argv[1])
def edit(rel, replacements):
    path = root / rel
    text = path.read_text(encoding="utf-8")
    for old, new in replacements:
        if old not in text:
            raise SystemExit(f"Trecho esperado nao encontrado em {rel}: {old[:90]!r}")
        text = text.replace(old, new, 1)
    path.write_text(text, encoding="utf-8")

edit("src/game.h", [
    ("#define NUM_CHARS 5", "#define NUM_CHARS 6")
])

edit("src/game.c", [
    ('    { "VESPER", 4.9f, -11.4f, -10.8f, 0.88f, 5.5f, 6.0f, 35.0f, 26.0f, 135, 105, 220, "LAMINAS SOMBRIAS" },',
     '    { "VESPER", 4.9f, -11.4f, -10.8f, 0.88f, 5.5f, 6.0f, 35.0f, 26.0f, 135, 105, 220, "LAMINAS SOMBRIAS" },\n'
     '    { "GELO",   3.7f, -10.2f,  -9.4f, 1.28f, 7.2f, 7.4f, 43.0f, 34.0f,  80, 220, 245, "GELO ETERNO" },')
])

edit("src/render.c", [
    ('    }else{ /* Vesper: capuz violeta e franja */\n'
     '        sprite_rect(x+5*scale,y-5*scale,23*scale,11*scale,35,25,75); sprite_rect(x+7*scale,y-9*scale,18*scale,7*scale,75,55,145);\n'
     '        sprite_rect(x+5*scale,y+5*scale,6*scale,11*scale,55,40,110); sprite_rect(x+23*scale,y+5*scale,6*scale,11*scale,55,40,110);\n'
     '    }',
     '    }else if(char_id==4){ /* Vesper: capuz violeta e franja */\n'
     '        sprite_rect(x+5*scale,y-5*scale,23*scale,11*scale,35,25,75); sprite_rect(x+7*scale,y-9*scale,18*scale,7*scale,75,55,145);\n'
     '        sprite_rect(x+5*scale,y+5*scale,6*scale,11*scale,55,40,110); sprite_rect(x+23*scale,y+5*scale,6*scale,11*scale,55,40,110);\n'
     '    }else{ /* Gelo: elmo cristalino, ombreiras e nucleo de gelo */\n'
     '        sprite_rect(x+5*scale,y-5*scale,22*scale,8*scale,35,105,145);\n'
     '        sprite_rect(x+8*scale,y-10*scale,5*scale,10*scale,170,245,255);\n'
     '        sprite_rect(x+18*scale,y-10*scale,5*scale,10*scale,170,245,255);\n'
     '        sprite_rect(x+8*scale,y+20*scale,17*scale,7*scale,25,115,155);\n'
     '        sprite_rect(x+13*scale,y+18*scale,7*scale,9*scale,190,250,255);\n'
     '        sprite_rect(x+1*scale,y+23*scale,8*scale,8*scale,90,205,235);\n'
     '        sprite_rect(x+24*scale,y+23*scale,8*scale,8*scale,90,205,235);\n'
     '    }'),
    ('    else{sprite_rect(x+(f>0?27:-8)*scale,y+16*scale,4*scale,22*scale,35,70,45);sprite_rect(x+(f>0?24:-12)*scale,y+13*scale,10*scale,5*scale,245,150,195);}',
     '    else if(char_id==5){sprite_rect(x+(f>0?27:-9)*scale,y+13*scale,5*scale,26*scale,90,205,235);sprite_rect(x+(f>0?25:-13)*scale,y+8*scale,10*scale,9*scale,185,250,255);sprite_rect(x+(f>0?28:-8)*scale,y+5*scale,4*scale,7*scale,255,255,255);}\n'
     '    else{sprite_rect(x+(f>0?27:-8)*scale,y+16*scale,4*scale,22*scale,35,70,45);sprite_rect(x+(f>0?24:-12)*scale,y+13*scale,10*scale,5*scale,245,150,195);}')
])

edit("src/ui.c", [
    ('"V0.3.1 BUGFIX + SOM"', '"V0.3.2 - NOVO LUTADOR"'),
    ('"ARENA PS2 - VERSAO 0.3.1"', '"ARENA PS2 - VERSAO 0.3.2"')
])

edit("tests/test_v025.c", [
    ('C(NUM_CHARS==5,"cinco personagens registrados");',
     'C(NUM_CHARS==6,"seis personagens registrados incluindo GELO");'),
    ('for(i=2;i<5;i++) {', 'for(i=2;i<NUM_CHARS;i++) {')
])

edit("tests/test_app.c", [
    ('a.sel[0] == 1 && a.sel[1] == 0', 'a.sel[0] == 1 && a.sel[1] != a.sel[0]')
])

edit("README.md", [
    ('# ARENA PS2 — v0.3.1 (correção de bugs + som)',
     '# ARENA PS2 — v0.3.2 (novo personagem GELO)'),
    ('- **Seleção de personagens** (NIMBO e TORRÃO) com atributos;',
     '- **Seleção de seis personagens** (NIMBO, TORRÃO, LILY, BRASA, VESPER e GELO) com atributos;')
])

changelog = root / "docs/CHANGELOG.md"
old = changelog.read_text(encoding="utf-8")
changelog.write_text(
    "## v0.3.2 — Novo personagem: GELO\n"
    "- Adicionado GELO à seleção, galeria, CPU e partidas de 1 ou 2 jogadores.\n"
    "- Lutador de gelo com elmo cristalino, ombreiras e cajado de cristal desenhados por primitivas.\n"
    "- Atributos próprios: mais resistente e forte, porém mais lento.\n"
    "- Atualizados os testes para validar os seis personagens.\n\n" + old,
    encoding="utf-8"
)

print("Atualizacao 0.3.2 aplicada: GELO registrado e renderizado.")
