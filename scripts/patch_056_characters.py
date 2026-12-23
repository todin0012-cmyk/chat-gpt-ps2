#!/usr/bin/env python3
"""Apply the verified 0.5.6 character expansion to the 0.5.4 source snapshot."""
from pathlib import Path
p=Path("src/game.h"); s=p.read_text(); assert "#define NUM_CHARS 22" in s
p.write_text(s.replace("#define NUM_CHARS 22","#define NUM_CHARS 29"))
p=Path("src/game.c"); s=p.read_text()
needle='    { "LUPHOR", 4.6f, -11.4f, -10.6f, 0.92f, 6.0f, 6.2f, 38.0f, 30.0f, 145, 175, 105, "CACADOR LUNAR - VIRA LOBISOMEM AOS 35%" },\n'
assert needle in s
s=s.replace(needle,needle+'''    { "AQUILA", 5.0f, -12.0f, -11.0f, 0.86f, 5.8f, 6.0f, 36.0f, 27.0f, 80, 190, 220, "ARQUEIRA DAS TEMPESTADES" },
    { "MAGNUS", 3.6f, -10.0f, -9.1f, 1.34f, 9.2f, 8.2f, 49.0f, 37.0f, 170, 105, 65, "COLOSSO DE FERRO" },
    { "SEREIA", 4.7f, -11.5f, -10.6f, 0.91f, 6.1f, 6.2f, 39.0f, 29.0f, 55, 175, 190, "GUARDIA DAS MARES" },
    { "KAIROS", 4.9f, -11.7f, -10.8f, 0.94f, 6.4f, 6.5f, 40.0f, 30.0f, 205, 185, 95, "MONGE DO TEMPO" },
    { "PYRA", 4.5f, -11.2f, -10.3f, 0.98f, 7.0f, 6.8f, 42.0f, 31.0f, 235, 75, 45, "DANCA DAS BRASAS" },
    { "UMBRA", 5.1f, -11.9f, -11.0f, 0.84f, 5.9f, 6.1f, 36.0f, 27.0f, 95, 75, 145, "LADINA DO VAZIO" },
    { "ATLAS", 3.9f, -10.5f, -9.6f, 1.22f, 8.1f, 7.6f, 45.0f, 34.0f, 105, 145, 175, "SENTINELA CELESTE" },
''')
needle='    {WEAPON_GAUNTLET,WEAPON_HAMMER}, {WEAPON_GAUNTLET,WEAPON_SCYTHE}\n'
assert needle in s
s=s.replace(needle,'    {WEAPON_GAUNTLET,WEAPON_HAMMER}, {WEAPON_GAUNTLET,WEAPON_SCYTHE},\n    {WEAPON_BOW,WEAPON_BLASTER}, {WEAPON_HAMMER,WEAPON_AXE},\n    {WEAPON_SPEAR,WEAPON_MAGIC}, {WEAPON_WHIP,WEAPON_DUAL},\n    {WEAPON_GAUNTLET,WEAPON_SWORD}, {WEAPON_SCYTHE,WEAPON_BLASTER},\n    {WEAPON_AXE,WEAPON_SPEAR}\n')
s=s.replace('static const float sw[NUM_CHARS]={130,145,118,125,138,132,158,112,126,142,120,134,116,150,128,136,122,148,140,124,190,145};','static const float sw[NUM_CHARS]={130,145,118,125,138,132,158,112,126,142,120,134,116,150,128,136,122,148,140,124,190,145,126,154,132,140,128,122,148};')
s=s.replace('static const float sh[NUM_CHARS]={96,105,112,92,102,118,104,126,96,108,100,116,122,110,98,106,114,104,120,128,145,120};','static const float sh[NUM_CHARS]={96,105,112,92,102,118,104,126,96,108,100,116,122,110,98,106,114,104,120,128,145,120,118,140,124,130,116,122,136};')
s=s.replace('static const float skill_power[NUM_CHARS]={1.05f,1.18f,1.00f,1.12f,1.08f,1.15f,1.22f,0.96f,1.10f,1.16f,1.02f,1.14f,1.08f,1.20f,1.12f,1.09f,1.18f,1.05f,1.16f,1.13f,1.35f,1.42f};','static const float skill_power[NUM_CHARS]={1.05f,1.18f,1.00f,1.12f,1.08f,1.15f,1.22f,0.96f,1.10f,1.16f,1.02f,1.14f,1.08f,1.20f,1.12f,1.09f,1.18f,1.05f,1.16f,1.13f,1.35f,1.42f,1.12f,1.24f,1.08f,1.15f,1.10f,1.18f,1.20f};')
s=s.replace('static const float dash[NUM_CHARS]={9.0f,8.2f,10.2f,9.4f,11.0f,10.5f,7.2f,12.0f,8.0f,10.8f,8.5f,11.5f,9.6f,7.4f,9.8f,10.2f,11.2f,8.3f,9.3f,10.7f,11.0f,12.0f};','static const float dash[NUM_CHARS]={9.0f,8.2f,10.2f,9.4f,11.0f,10.5f,7.2f,12.0f,8.0f,10.8f,8.5f,11.5f,9.6f,7.4f,9.8f,10.2f,11.2f,8.3f,9.3f,10.7f,11.0f,12.0f,10.8f,7.8f,9.6f,10.1f,9.4f,11.5f,8.6f};')
p.write_text(s)
p=Path("src/ui.c"); s=p.read_text()
s=s.replace('''        gfx_rect(x+4,y+4,cw-8,3,c->r,c->g,c->b);
        /* Icone leve de silhueta: evita desenhar 21 modelos completos no mesmo frame. */
        gfx_rect(x+40,y+20,16,21,clampi(c->r/2),clampi(c->g/2),clampi(c->b/2));
        gfx_rect(x+41,y+10,14,13,c->r,c->g,c->b);

        font_text_center(x+cw/2,y+46,1.8f,c->name,c->r,c->g,c->b);''','''        gfx_rect(x+4,y+4,cw-8,3,c->r,c->g,c->b);
        /* Silhueta compacta para manter o custo de desenho baixo no PS2. */
        gfx_rect(x+40,y+16,15,25,c->r,c->g,c->b);
        font_text_center(x+cw/2,y+46,1.8f,c->name,c->r,c->g,c->b);''')
p.write_text(s)
p=Path("tests/test_v025.c"); s=p.read_text(); assert "NUM_CHARS==22" in s
p.write_text(s.replace('NUM_CHARS==22,"vinte e dois personagens registrados"','NUM_CHARS==29,"vinte e nove personagens registrados"'))
