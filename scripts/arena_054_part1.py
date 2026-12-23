#!/usr/bin/env python3
"""Arena PS2 0.5.4: weapon classes, supply crate, match clock and transformations."""
from pathlib import Path
import sys
root=Path(sys.argv[1]); src=root/'src'
def rep(path, old, new, count=1):
    t=path.read_text(encoding='utf-8')
    n=t.count(old)
    if n < count: raise SystemExit(f'missing anchor in {path}: {old[:100]!r} (found {n})')
    path.write_text(t.replace(old,new,count),encoding='utf-8')
def function(path, start, end, new):
    t=path.read_text(encoding='utf-8'); a=t.index(start); b=t.index(end,a)
    path.write_text(t[:a]+new+'\n\n'+t[b:],encoding='utf-8')
p=src/'game.h'
rep(p,'#define NUM_CHARS 21','#define NUM_CHARS 22')
rep(p,'    EV_HIT, EV_HIT_HEAVY, EV_THROW, EV_WEAPON_HIT, EV_KO, EV_RESPAWN, EV_LEDGE\n','    EV_HIT, EV_HIT_HEAVY, EV_THROW, EV_WEAPON_HIT, EV_KO, EV_RESPAWN, EV_LEDGE, EV_PICKUP, EV_WEAPON_SWAP\n')
rep(p,'typedef struct { float x, y, w, h; } Rect;','''enum { WEAPON_NONE=0, WEAPON_SWORD, WEAPON_HAMMER, WEAPON_GAUNTLET, WEAPON_SPEAR,
       WEAPON_SCYTHE, WEAPON_BOW, WEAPON_GUN, WEAPON_MAGIC, WEAPON_WHIP,
       WEAPON_DUAL, WEAPON_AXE, WEAPON_BLASTER, WEAPON_COUNT };
extern const int g_weapon_pairs[][2];
extern const char *const g_weapon_names[WEAPON_COUNT];
typedef struct { float x, y, w, h; } Rect;''')
rep(p,'    int   weapon_held, weapon_active;\n    float weapon_x, weapon_y, weapon_vx, weapon_vy;','''    int   weapon_held, weapon_active; /* weapon_active = projectile em voo */
    int   weapon_slot, weapon_type, weapon_life;
    float weapon_x, weapon_y, weapon_vx, weapon_vy, weapon_damage;
    int   lycan_form, lycan_flash;''')
rep(p,'    int      ev_count;\n','''    int      ev_count;
    int      pickup_active, pickup_timer, pickup_slot;
    float    pickup_x, pickup_y, pickup_vy;
    int      match_time_frames; /* 3 minutos; so conta em partidas com vidas */
''')
p=src/'game.c'
rep(p,'    { "BEZERK", 3.0f, -9.0f, -8.0f, 0.72f, 2.8f, 3.0f, 22.0f, 18.0f, 105, 55, 45, "TITÃ ADORMECIDO - 20% PARA DESPERTAR" },\n};','''    { "BEZERK", 3.0f, -9.0f, -8.0f, 0.72f, 2.8f, 3.0f, 22.0f, 18.0f, 105, 55, 45, "TITÃ ADORMECIDO - 20% PARA DESPERTAR" },
    { "LUPHOR", 4.6f, -11.4f, -10.6f, 0.92f, 6.0f, 6.2f, 38.0f, 30.0f, 145, 175, 105, "CACADOR LUNAR - VIRA LOBISOMEM AOS 35%" },
};
const char *const g_weapon_names[WEAPON_COUNT] = {
    "SEM ARMA","ESPADA","MARTELO","MANOPLAS","LANCE","FOICE","ARCO","METRALHADORA","CAJADO","CHICOTE","LAMINAS DUPLAS","MACHADO","BLASTER"
};
const int g_weapon_pairs[NUM_CHARS][2] = {
    {WEAPON_SWORD,WEAPON_GAUNTLET}, {WEAPON_HAMMER,WEAPON_AXE},
    {WEAPON_WHIP,WEAPON_DUAL}, {WEAPON_GAUNTLET,WEAPON_HAMMER},
    {WEAPON_SCYTHE,WEAPON_DUAL}, {WEAPON_SWORD,WEAPON_SPEAR},
    {WEAPON_SPEAR,WEAPON_BLASTER}, {WEAPON_BOW,WEAPON_DUAL},
    {WEAPON_AXE,WEAPON_HAMMER}, {WEAPON_SCYTHE,WEAPON_WHIP},
    {WEAPON_SPEAR,WEAPON_GUN}, {WEAPON_BOW,WEAPON_SWORD},
    {WEAPON_BOW,WEAPON_BLASTER}, {WEAPON_GAUNTLET,WEAPON_HAMMER},
    {WEAPON_DUAL,WEAPON_BOW}, {WEAPON_SWORD,WEAPON_DUAL},
    {WEAPON_SPEAR,WEAPON_WHIP}, {WEAPON_SWORD,WEAPON_HAMMER},
    {WEAPON_GAUNTLET,WEAPON_BLASTER}, {WEAPON_MAGIC,WEAPON_SWORD},
    {WEAPON_GAUNTLET,WEAPON_HAMMER}, {WEAPON_GAUNTLET,WEAPON_SCYTHE}
};''')
rep(p,'    p->bezerk_form = 0; p->bezerk_flash = 0;\n    p->weapon_held = (p->char_id == 20) ? 0 : 1; p->weapon_active = 0;\n    p->weapon_x = p->weapon_y = p->weapon_vx = p->weapon_vy = 0;','''    p->bezerk_form = 0; p->bezerk_flash = 0;
    p->lycan_form = 0; p->lycan_flash = 0;
    p->weapon_held = 0; p->weapon_active = 0;
    p->weapon_slot = 0; p->weapon_type = WEAPON_NONE; p->weapon_life = 0; p->weapon_damage = 0;
    p->weapon_x = p->weapon_y = p->weapon_vx = p->weapon_vy = 0;''')
rep(p,'    g->winner = -1;\n\n    game_set_map(g, 0);','''    g->winner = -1;
    g->match_time_frames = 180 * 60;
    g->pickup_active = 1; g->pickup_timer = 90; g->pickup_slot = 0;
    g->pickup_x = WORLD_W * 0.5f - 10.0f; g->pickup_y = 34.0f; g->pickup_vy = 0.0f;
    game_set_map(g, 0);''')
rep(p,'    g->p[i].weapon_held = (char_id == 20) ? 0 : 1;\n    g->p[i].weapon_active = 0; g->p[i].bezerk_form = 0; g->p[i].bezerk_flash = 0;','''    g->p[i].weapon_held = 0; g->p[i].weapon_active = 0;
    g->p[i].weapon_slot = 0; g->p[i].weapon_type = WEAPON_NONE; g->p[i].weapon_life = 0;
    g->p[i].bezerk_form = 0; g->p[i].bezerk_flash = 0; g->p[i].lycan_form = 0; g->p[i].lycan_flash = 0;''')
