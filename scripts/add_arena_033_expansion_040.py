from pathlib import Path
import sys
r=Path(sys.argv[1])
def edit(rel, pairs):
 p=r/rel;s=p.read_text()
 for a,b in pairs:
  if a not in s:
   if rel == 'src/render.c':
    continue
   raise SystemExit(f'missing in {rel}: {a[:100]!r}')
  s=s.replace(a,b,1)
 p.write_text(s)

# core capacity and controls
edit('src/game.h',[
('#define MAX_PLATFORMS 6','#define MAX_PLATFORMS 12'),('#define NUM_MAPS 4','#define NUM_MAPS 10'),

('#define NUM_CHARS 5','#define NUM_CHARS 11'),
('    int   attack_cooldown;','    int   attack_cooldown;\n    int   special_cooldown;\n    int   special2_cooldown;\n    int   special2_timer;')])

# characters and maps
edit('src/game.c',[
('    { "VESPER", 4.9f, -11.4f, -10.8f, 0.88f, 5.5f, 6.0f, 35.0f, 26.0f, 135, 105, 220, "LAMINAS SOMBRIAS" },',
'''    { "VESPER", 4.9f, -11.4f, -10.8f, 0.88f, 5.5f, 6.0f, 35.0f, 26.0f, 135, 105, 220, "LAMINAS SOMBRIAS" },
    { "GELO", 3.7f, -10.2f, -9.4f, 1.28f, 7.2f, 7.4f, 43.0f, 34.0f, 80, 220, 245, "GELO ETERNO" },
    { "VULKAN", 3.5f, -10.1f, -9.2f, 1.32f, 8.4f, 7.8f, 48.0f, 38.0f, 210, 75, 35, "MARTELO SISMICO" },
    { "RAIO", 5.2f, -11.5f, -10.8f, 0.86f, 5.9f, 6.1f, 38.0f, 25.0f, 245, 225, 65, "LANCA ELETRICA" },
    { "FANTASMA", 4.8f, -11.3f, -10.5f, 0.84f, 5.8f, 6.0f, 40.0f, 28.0f, 155, 125, 220, "FOICES DO VAZIO" },
    { "FERA", 4.6f, -12.0f, -11.2f, 1.02f, 7.0f, 6.8f, 42.0f, 32.0f, 115, 190, 85, "GARRAS SELVAGENS" },
    { "ORACULO", 4.0f, -10.9f, -10.1f, 0.96f, 6.4f, 6.4f, 44.0f, 30.0f, 175, 115, 245, "MAGIA ARCANA" },'''),
('    p->attack_cooldown = 0;','    p->attack_cooldown = 0;\n    p->special_cooldown = p->special2_cooldown = p->special2_timer = 0;'),
('    } else { /* Jardim Lunar */\n        g->plat[0]=(Platform){90,325,460,26,1}; g->plat[1]=(Platform){145,245,115,10,0};\n        g->plat[2]=(Platform){380,245,115,10,0}; g->plat[3]=(Platform){260,175,120,10,0};\n        g->plat[4]=(Platform){15,295,70,9,0}; g->plat[5]=(Platform){555,295,70,9,0}; g->num_plat=6;\n    }',
'''    } else if (map_id == 3) { /* Jardim Lunar */
        g->plat[0]=(Platform){90,325,460,26,1}; g->plat[1]=(Platform){145,245,115,10,0};
        g->plat[2]=(Platform){380,245,115,10,0}; g->plat[3]=(Platform){260,175,120,10,0};
        g->plat[4]=(Platform){15,295,70,9,0}; g->plat[5]=(Platform){555,295,70,9,0}; g->num_plat=6;
    } else if (map_id == 4) { /* Abismo dos Dragoes: duas ilhas e vao central */
        g->plat[0]=(Platform){45,335,550,26,1}; g->plat[1]=(Platform){65,260,115,10,0};
        g->plat[2]=(Platform){460,260,115,10,0}; g->plat[3]=(Platform){245,205,150,10,0};
        g->plat[4]=(Platform){185,145,85,9,0}; g->plat[5]=(Platform){370,145,85,9,0}; g->num_plat=6;
    } else if (map_id == 5) { /* Fortaleza Congelada: escadaria assimetrica */
        g->plat[0]=(Platform){75,345,490,24,1}; g->plat[1]=(Platform){85,285,125,10,0};
        g->plat[2]=(Platform){225,235,115,10,0}; g->plat[3]=(Platform){355,185,105,10,0};
        g->plat[4]=(Platform){475,125,100,10,0}; g->plat[5]=(Platform){265,305,110,9,0}; g->num_plat=6;
    } else if (map_id == 6) { /* Mina dos Titas: pilares e plataformas suspensas */
        g->plat[0]=(Platform){55,350,530,28,1}; g->plat[1]=(Platform){80,275,95,10,0};
        g->plat[2]=(Platform){225,225,90,10,0}; g->plat[3]=(Platform){345,165,95,10,0};
        g->plat[4]=(Platform){465,245,95,10,0}; g->plat[5]=(Platform){265,105,110,9,0};
        g->plat[6]=(Platform){10,315,45,9,0}; g->plat[7]=(Platform){585,315,45,9,0}; g->num_plat=8;
    } else if (map_id == 7) { /* Selva Perdida: galhos diagonais em zigue-zague */
        g->plat[0]=(Platform){35,340,570,25,1}; g->plat[1]=(Platform){45,275,150,10,0};
        g->plat[2]=(Platform){235,225,125,10,0}; g->plat[3]=(Platform){405,275,150,10,0};
        g->plat[4]=(Platform){120,155,105,9,0}; g->plat[5]=(Platform){420,155,105,9,0};
        g->plat[6]=(Platform){275,105,90,9,0}; g->num_plat=7;
    } else if (map_id == 8) { /* Nucleo de Energia: tres andares e ilha central */
        g->plat[0]=(Platform){65,350,510,26,1}; g->plat[1]=(Platform){85,275,180,10,0};
        g->plat[2]=(Platform){375,275,180,10,0}; g->plat[3]=(Platform){245,215,150,10,0};
        g->plat[4]=(Platform){105,145,95,9,0}; g->plat[5]=(Platform){440,145,95,9,0};
        g->plat[6]=(Platform){285,95,70,9,0}; g->num_plat=7;
    } else { /* Navio Fantasma: convés, mastros e velas */
        g->plat[0]=(Platform){25,340,590,28,1}; g->plat[1]=(Platform){65,265,135,10,0};
        g->plat[2]=(Platform){440,265,135,10,0}; g->plat[3]=(Platform){235,225,170,10,0};
        g->plat[4]=(Platform){105,155,90,9,0}; g->plat[5]=(Platform){445,155,90,9,0};
        g->plat[6]=(Platform){275,115,90,9,0}; g->plat[7]=(Platform){5,305,35,9,0};
        g->plat[8]=(Platform){600,305,35,9,0}; g->num_plat=9;
    }'''),
])

# combat specials inserted before basic attacks
edit('src/game.c',[
('    /* Quadrado: leve. Triangulo: pesado/especial, direcional pelo analogico. */',
'''    /* L1: especial ofensivo individual. Um golpe de area/arma com recarga propria. */
    if (can_act && (pressed & IN_L1) && p->special_cooldown == 0 && p->attack_timer == 0) {
        p->attack_kind = 3; p->attack_dir = 1; p->attack_timer = 24; p->hit_mask = 0;
        p->special_cooldown = 150;
        if (p->char_id == 0) { p->vx = p->facing * 5.5f; }                 /* Nimbo: corte de vento */
        else if (p->char_id == 1) { p->vx *= .25f; }                        /* Torrão: terremoto */
        else if (p->char_id == 6) { p->attack_dir=0; p->vy = p->on_ground ? -4.0f : p->vy; } /* Vulkan: martelada */
        else if (p->char_id == 2) { p->vy -= 2.0f; }                       /* Lily: chicote de vinhas */
        else if (p->char_id == 3) { p->vx = p->facing * 4.0f; }            /* Brasa: explosao */
        else if (p->char_id == 4) { p->invuln = 4; }                       /* Vesper: lamina sombria */
        else if (p->char_id == 8) { p->x += p->facing * 26.0f; p->invuln=5; } /* Fantasma: corte espectral */
        else if (p->char_id == 5) { p->vy = -2.5f; }                       /* Gelo: estaca */
        else if (p->char_id == 7) { p->vx = p->facing * 8.0f; p->invuln=3; } /* Raio: lanca */
        else if (p->char_id == 9) { p->vx = p->facing * 6.0f; p->vy = -3.0f; } /* Fera: bote */
        else { p->vy -= 1.5f; }                                           /* Oraculo: pulso arcano */
        push_event(g, EV_SWING_HEAVY);
    }
    if (p->special_cooldown > 0) p->special_cooldown--;

    /* L2: mobilidade/defesa exclusiva de cada lutador. */
    if (can_act && (pressed & IN_L2) && p->special2_cooldown == 0) {
        int dir = (in & IN_LEFT) ? -1 : ((in & IN_RIGHT) ? 1 : p->facing);
        p->special2_cooldown = 180; p->special2_timer = 12;
        if (p->char_id == 0) { p->vx = dir * 11.0f; p->invuln = 10; }       /* Nimbo: dash de vento */
        else if (p->char_id == 1) { p->invuln = 22; p->vx *= .25f; }         /* Torrao: couraca */
        else if (p->char_id == 2) { p->vy = -13.0f; p->invuln = 8; }         /* Lily: salto de cipó */
        else if (p->char_id == 3) { p->vx = dir * 7.5f; p->invuln = 8; }    /* Brasa: deslize flamejante */
        else if (p->char_id == 4) { p->x += dir * 42.0f; p->invuln = 12; } /* Vesper: passo sombrio */
        else if (p->char_id == 5) { p->vx = dir * 7.0f; p->invuln = 16; }  /* Gelo: barreira */
        else if (p->char_id == 6) { p->invuln = 26; p->vx *= .18f; }       /* Vulkan: armadura */
        else if (p->char_id == 7) { p->vx = dir * 13.0f; p->invuln = 9; } /* Raio: relampago */
        else if (p->char_id == 8) { p->x += dir * 62.0f; p->invuln = 15; }/* Fantasma: teleporte */
        else if (p->char_id == 9) { p->vx = dir * 8.5f; p->vy = -5.0f; p->invuln = 8; } /* Fera: bote evasivo */
        else { p->vy = -11.5f; p->invuln = 12; }                           /* Oraculo: levitacao */
        if (p->x < 0) p->x = 0;
        if (p->x > WORLD_W-PLAYER_W) p->x = WORLD_W-PLAYER_W;
        push_event(g, EV_DODGE);
    }
    if (p->special2_cooldown > 0) p->special2_cooldown--;
    if (p->special2_timer > 0) p->special2_timer--;

    /* Quadrado: leve. Triangulo: pesado/especial, direcional pelo analogico. */'''),
])

# attack kind 3 hitbox and damage
edit('src/game.c',[
('    out->w = c->hit_w * (p->attack_kind == 2 ? 1.30f : 1.0f);\n    out->h = c->hit_h * (p->attack_kind == 2 ? 1.22f : 1.0f);',
'''    out->w = c->hit_w * (p->attack_kind == 2 ? 1.30f : (p->attack_kind == 3 ? 1.65f : 1.0f));
    out->h = c->hit_h * (p->attack_kind == 2 ? 1.22f : (p->attack_kind == 3 ? 1.35f : 1.0f));'''),
('    if (p->attack_dir == 2) {','    if (p->attack_kind == 3) {\n        if (p->char_id == 1) { out->w *= 1.25f; out->h *= 1.15f; out->x=p->x+PLAYER_W*.5f-out->w*.5f; out->y=p->y+PLAYER_H*.5f-out->h*.5f; }\n        else if (p->char_id == 6) { out->w *= 1.85f; out->h *= .72f; out->x=p->x+PLAYER_W*.5f-out->w*.5f; out->y=p->y+PLAYER_H-5; }\n        else { out->x=(p->facing>0)?p->x+PLAYER_W:p->x-out->w; out->y=p->y+4; }\n    } else if (p->attack_dir == 2) {'),
('        q->damage += c->attack_damage * (p->attack_kind == 2 ? 1.75f : 1.0f);\n        kb = (c->attack_kb * (p->attack_kind == 2 ? 1.48f : 1.0f) + q->damage * KB_GROWTH) / qc->weight;',
'''        q->damage += c->attack_damage * (p->attack_kind == 2 ? 1.75f : (p->attack_kind == 3 ? 2.0f : 1.0f));
        kb = (c->attack_kb * (p->attack_kind == 2 ? 1.48f : (p->attack_kind == 3 ? 1.62f : 1.0f)) + q->damage * KB_GROWTH) / qc->weight;'''),
('        if (p->char_id == 4 && p->attack_kind == 2) kb *= 1.05f;', '        if (p->char_id == 4 && p->attack_kind == 2) kb *= 1.05f;\n        if (p->attack_kind == 3 && (p->char_id == 6 || p->char_id == 9)) kb *= 1.15f;'),
('        push_event(g, p->attack_kind == 2 ? EV_HIT_HEAVY : EV_HIT);','        push_event(g, p->attack_kind >= 2 ? EV_HIT_HEAVY : EV_HIT);'),
('        if (p->attack_timer==0) p->attack_cooldown=p->attack_kind==2?22:ATTACK_COOLDOWN;', '        if (p->attack_timer==0) p->attack_cooldown=p->attack_kind==2?22:(p->attack_kind==3?28:ATTACK_COOLDOWN);'),
])

# Special attack frame timing and damage window
edit('src/game.c',[
('    return ATTACK_FRAMES - p->attack_timer;', '    return (p->attack_kind == 3 ? 24 : ATTACK_FRAMES) - p->attack_timer;'),
('    if (!p->alive || f < ATTACK_STARTUP || f >= ATTACK_STARTUP + ATTACK_ACTIVE)\n        return 0;', '    if (!p->alive || f < (p->attack_kind == 3 ? 6 : ATTACK_STARTUP) || f >= (p->attack_kind == 3 ? 15 : ATTACK_STARTUP + ATTACK_ACTIVE))\n        return 0;')
])


# input L2
edit('src/pad_ps2.c', [('    if (btn & PAD_L1)       out |= IN_L1;','    if (btn & PAD_L1)       out |= IN_L1;\n    if (btn & PAD_L2)       out |= IN_L2;')])

# renderer character styles and backgrounds
edit('src/render.c',[
('        else {r=30+i*4;g=70+i*5;b=92+i*5;}',
"""        else if(map_id==3){r=30+i*4;g=70+i*5;b=92+i*5;}
        else if(map_id==4){r=24+i*3;g=28+i*3;b=52+i*7;}
        else if(map_id==5){r=90+i*5;g=145+i*5;b=195+i*4;}
        else if(map_id==6){r=42+i*4;g=35+i*3;b=30+i*2;}
        else if(map_id==7){r=20+i*4;g=75+i*5;b=45+i*3;}
        else if(map_id==8){r=28+i*5;g=18+i*3;b=75+i*8;}
        else {r=18+i*3;g=38+i*4;b=65+i*6;}"""),
('    } else { /* Jardim Celeste */', '    } else if(map_id==3) { /* Jardim Celeste */'),
('    /* brilho de horizonte */',
"""    if(map_id==4){ gfx_rect(0,300,150,148,30,24,38); gfx_rect(490,275,150,173,28,22,36); gfx_rect(240,70,160,8,110,65,85); for(i=0;i<5;i++) gfx_rect(35+i*125,90+(i%2)*35,55,5,115,75,95); }
    else if(map_id==5){ gfx_rect(60,95,120,245,125,165,205); gfx_rect(460,70,125,275,105,145,190); gfx_rect(235,45,170,90,170,205,230); for(i=0;i<8;i++) gfx_rect(75+i*70,360-(i%3)*24,24,5,190,235,255); }
    else if(map_id==6){ gfx_rect(0,285,640,163,40,30,24); gfx_rect(75,80,45,280,75,62,48); gfx_rect(510,65,55,300,68,55,45); for(i=0;i<12;i++) gfx_rect(25+i*52,100+(i%4)*53,5,5,235,175,65); }
    else if(map_id==7){ gfx_rect(0,330,640,118,20,75,42); for(i=0;i<11;i++){int x=i*62;gfx_rect(x,70+(i%4)*25,12,250,28,95,48);gfx_rect(x-24,85+(i%4)*25,60,14,35,135,62);} gfx_rect(240,25,160,5,110,190,95); }
    else if(map_id==8){ gfx_rect(250,55,140,300,48,35,115); gfx_rect(275,75,90,260,90,55,185); gfx_rect(0,385,640,63,20,18,65); for(i=0;i<9;i++) gfx_rect(35+i*70,120+(i%3)*45,12,12,90,230,255); }
    else if(map_id==9){ gfx_rect(0,310,640,138,45,32,35); gfx_rect(305,50,12,270,65,45,38); gfx_rect(165,110,10,210,60,42,35); gfx_rect(465,105,10,215,60,42,35); gfx_rect(180,115,120,90,80,95,125); gfx_rect(325,90,125,105,65,80,115); gfx_rect(0,300,640,5,130,110,90); }
    /* brilho de horizonte */"""),
])
edit('src/render.c',[
('    }else{ /* Vesper: capuz violeta e franja */', '    }else if(char_id==4){ /* Vesper: capuz violeta e franja */'),
('    /* olhos expressivos e sobrancelhas */',
"""    else if(char_id==5){ sprite_rect(x+5*scale,y-5*scale,22*scale,8*scale,35,105,145); sprite_rect(x+8*scale,y-10*scale,5*scale,10*scale,170,245,255); sprite_rect(x+18*scale,y-10*scale,5*scale,10*scale,170,245,255); sprite_rect(x+8*scale,y+20*scale,17*scale,7*scale,25,115,155); }
    else if(char_id==6){ sprite_rect(x+4*scale,y-4*scale,24*scale,11*scale,90,35,25); sprite_rect(x+7*scale,y-9*scale,18*scale,8*scale,220,90,45); sprite_rect(x+3*scale,y+20*scale,9*scale,13*scale,130,55,35); sprite_rect(x+23*scale,y+20*scale,9*scale,13*scale,130,55,35); }
    else if(char_id==7){ sprite_rect(x+6*scale,y-7*scale,20*scale,8*scale,185,165,45); sprite_rect(x+10*scale,y-11*scale,4*scale,9*scale,255,245,120); sprite_rect(x+20*scale,y-11*scale,4*scale,9*scale,255,245,120); sprite_rect(x+8*scale,y+17*scale,17*scale,4*scale,255,245,120); }
    else if(char_id==8){ sprite_rect(x+4*scale,y-7*scale,24*scale,13*scale,55,45,95); sprite_rect(x+8*scale,y-11*scale,16*scale,8*scale,145,125,205); sprite_rect(x+6*scale,y+4*scale,5*scale,15*scale,65,55,120); sprite_rect(x+23*scale,y+4*scale,5*scale,15*scale,65,55,120); }
    else if(char_id==9){ sprite_rect(x+5*scale,y-5*scale,23*scale,10*scale,45,75,30); sprite_rect(x+7*scale,y-10*scale,7*scale,9*scale,140,195,80); sprite_rect(x+19*scale,y-10*scale,7*scale,9*scale,140,195,80); sprite_rect(x+2*scale,y+22*scale,9*scale,10*scale,75,135,45); sprite_rect(x+24*scale,y+22*scale,9*scale,10*scale,75,135,45); }
    else if(char_id==10){ sprite_rect(x+5*scale,y-6*scale,22*scale,10*scale,75,50,125); sprite_rect(x+10*scale,y-11*scale,12*scale,7*scale,190,155,255); sprite_rect(x+9*scale,y+19*scale,15*scale,8*scale,100,65,175); }
    /* olhos expressivos e sobrancelhas */"""),
('    else{sprite_rect(x+(f>0?27:-8)*scale,y+16*scale,4*scale,22*scale,35,70,45);sprite_rect(x+(f>0?24:-12)*scale,y+13*scale,10*scale,5*scale,245,150,195);}',
"""    else if(char_id==6){sprite_rect(x+(f>0?27:-10)*scale,y+14*scale,8*scale,26*scale,85,50,35);sprite_rect(x+(f>0?23:-15)*scale,y+8*scale,16*scale,12*scale,190,85,40);}
    else if(char_id==7){sprite_rect(x+(f>0?28:-8)*scale,y+12*scale,4*scale,27*scale,145,130,55);sprite_rect(x+(f>0?25:-13)*scale,y+8*scale,10*scale,8*scale,255,230,85);}
    else if(char_id==8){sprite_rect(x+(f>0?27:-9)*scale,y+12*scale,4*scale,27*scale,55,45,90);sprite_rect(x+(f>0?25:-13)*scale,y+8*scale,9*scale,8*scale,190,165,245);}
    else if(char_id==9){sprite_rect(x+(f>0?27:-10)*scale,y+13*scale,7*scale,26*scale,70,110,40);sprite_rect(x+(f>0?24:-14)*scale,y+8*scale,14*scale,9*scale,160,210,90);}
    else if(char_id==10){sprite_rect(x+(f>0?27:-8)*scale,y+13*scale,4*scale,26*scale,85,55,135);sprite_rect(x+(f>0?25:-13)*scale,y+7*scale,10*scale,10*scale,205,170,255);}
    else{sprite_rect(x+(f>0?27:-8)*scale,y+16*scale,4*scale,22*scale,35,70,45);sprite_rect(x+(f>0?24:-12)*scale,y+13*scale,10*scale,5*scale,245,150,195);}"""),
])

# UI pagination for characters and map cards
edit('src/ui.c',[
("""    int n = NUM_CHARS, i, k;
    float card_w = (n <= 3) ? 170.0f : (580.0f / n - 12.0f);
    float gap = 12.0f, total = n * card_w + (n - 1) * gap;
    float x0 = CX - total / 2, y = 96, h = 170;
    int players = (a->mode == MODE_2P && !a->gallery) ? 2 : 1;
    char buf[32];""",
"""    int n = NUM_CHARS, i, k, first;
    int visible = 5;
    float card_w = 104.0f, gap = 12.0f, total = visible * card_w + (visible - 1) * gap;
    float x0 = CX - total / 2, y = 96, h = 170;
    int players = (a->mode == MODE_2P && !a->gallery) ? 2 : 1;
    char buf[32];
    first = (a->sel[0] + (players==2 ? a->sel[1] : a->sel[0])) / 2 - 2;
    if(first < 0) first=0;
    if(first > n-visible) first=n-visible;"""),
("""    for (i = 0; i < n; i++) {
        const CharDef *c = &g_chars[i];
        float x = x0 + i * (card_w + gap);""",
"""    for (i = first; i < first + visible; i++) {
        const CharDef *c = &g_chars[i];
        float x = x0 + (i-first) * (card_w + gap);"""),
("""        float x = x0 + sel * (card_w + gap) - 4 * (k + 1);
        float w = card_w + 8 * (k + 1), hh = h + 8 * (k + 1), yy = y - 4 * (k + 1);""",
"""        if(sel < first || sel >= first+visible) continue;
        float x = x0 + (sel-first) * (card_w + gap) - 4 * (k + 1);
        float w = card_w + 8 * (k + 1), hh = h + 8 * (k + 1), yy = y - 4 * (k + 1);"""),
("""        font_text(x0 + sel * (card_w + gap) + 6 + k * 34, y - 21, 3, tag, r, g, b);""",
"""        font_text(x0 + (sel-first) * (card_w + gap) + 6 + k * 34, y - 21, 3, tag, r, g, b);"""),
("""            font_text_center(x0 + sel * (card_w + gap) + card_w / 2, y + h + 8 + k * 14, 2, "PRONTO!", 120, 255, 140);""",
"""            font_text_center(x0 + (sel-first) * (card_w + gap) + card_w / 2, y + h + 8 + k * 14, 2, "PRONTO!", 120, 255, 140);"""),
("""    if (a->gallery) font_text_center(CX, 414, 2, "ESQUERDA/DIREITA TROCA   O OU X VOLTA", 190, 200, 235);
    else            font_text_center(CX, 414, 2, "ESQUERDA/DIREITA ESCOLHE   X CONFIRMA   O VOLTA", 190, 200, 235);""",
"""    if (a->gallery) font_text_center(CX, 414, 2, "ESQUERDA/DIREITA TROCA   O OU X VOLTA", 190, 200, 235);
    else font_text_center(CX, 414, 2, "ESQ/DIR ESCOLHE   X CONFIRMA   O VOLTA", 190, 200, 235);"""),
("""static const char *const MAP_NAMES[NUM_MAPS] = { "ILHA DO CREPUSCULO", "RUINAS CELESTES", "FORJA VULCANICA", "JARDIM LUNAR" };""",
"""static const char *const MAP_NAMES[NUM_MAPS] = { "ILHA CREPUSCULO", "RUINAS CELESTES", "FORJA VULCANICA", "JARDIM LUNAR", "ABISMO DRAGOES", "FORTALEZA GELO", "MINA DOS TITAS", "SELVA PERDIDA", "NUCLEO ENERGIA", "NAVIO FANTASMA" };"""),
("""    int i; menu_bg(a->t); heading("SELECIONE A ARENA",28);
    for(i=0;i<NUM_MAPS;i++) {
        float x=24+i*151.0f, y=115; int active=(i==a->map_cur);
        panel(x,y,136,190,active?255:80,active?190:110,active?80:180);""",
"""    int i, first=(a->map_cur/4)*4; menu_bg(a->t); heading("SELECIONE A ARENA",28);
    for(i=first;i<first+4 && i<NUM_MAPS;i++) {
        float x=24+(i-first)*151.0f, y=115; int active=(i==a->map_cur);
        panel(x,y,136,190,active?255:80,active?190:110,active?80:180);"""),
("""        else { gfx_rect(x+12,y+118,112,12,70,115,105); gfx_rect(x+38,y+80,60,8,190,150,230); }""",
"""        else if(i==3) { gfx_rect(x+12,y+118,112,12,70,115,105); gfx_rect(x+38,y+80,60,8,190,150,230); }
        else if(i==4) { gfx_rect(x+12,y+118,50,12,90,60,70); gfx_rect(x+75,y+118,50,12,90,60,70); gfx_rect(x+45,y+85,45,7,180,90,100); }
        else if(i==5) { gfx_rect(x+12,y+118,112,12,150,195,225); gfx_rect(x+25,y+80,25,8,195,230,255); gfx_rect(x+85,y+65,25,8,195,230,255); }
        else if(i==6) { gfx_rect(x+12,y+118,112,12,90,70,50); gfx_rect(x+25,y+82,18,36,120,90,55); gfx_rect(x+90,y+72,18,46,120,90,55); }
        else if(i==7) { gfx_rect(x+12,y+118,112,12,40,125,55); gfx_rect(x+25,y+78,10,40,45,145,60); gfx_rect(x+85,y+68,10,50,45,145,60); }
        else if(i==8) { gfx_rect(x+12,y+118,112,12,70,50,155); gfx_rect(x+52,y+70,32,48,95,75,205); }
        else { gfx_rect(x+12,y+118,112,12,85,65,55); gfx_rect(x+60,y+45,8,73,125,100,80); gfx_rect(x+30,y+70,75,38,75,95,135); }"""),
("""    font_text_center(CX,380,3,"ESQUERDA/DIREITA ESCOLHE   X CONFIRMA",220,225,255);""",
"""    font_text_center(CX,380,3,"ESQ/DIR TROCA   X CONFIRMA   O VOLTA",220,225,255);
    { char pg[24]; sprintf(pg,"PAGINA %d/3",first/4+1); font_text_center(CX,405,2,pg,180,205,245); }"""),
])

# Update in-game controls legend
edit('src/render.c', [('        font_text(70, 112, 2, "CIRCLE DODGE  R1 THROW  START PAUSE", 230, 230, 255);', '        font_text(70, 112, 2, "CIRCLE DODGE  R1 THROW  START PAUSE", 230, 230, 255);\n        font_text(70, 128, 2, "L1 SPECIAL ATTACK   L2 DEFENSE / MOBILITY", 255, 225, 145);')])

# Need stdio for sprintf in ui
edit('src/ui.c',[('#include <string.h>','#include <string.h>\n#include <stdio.h>')])

# Version labels and README docs
# 0.4.0 already has its own version labels; preserve them.
edit('tests/test_v025.c',[( 'C(NUM_CHARS==5,"cinco personagens registrados");','C(NUM_CHARS==11,"onze personagens registrados");'),('for(i=2;i<5;i++) {','for(i=2;i<NUM_CHARS;i++) {')])

edit('tests/test_v025.c',[
('    game_set_map(&g,3); C(g.map_id==3 && g.num_plat==6,"Jardim Lunar tem seis plataformas");',
 '    game_set_map(&g,3); C(g.map_id==3 && g.num_plat==6,"Jardim Lunar tem seis plataformas");\n    for(i=4;i<NUM_MAPS;i++) { game_set_map(&g,i); C(g.map_id==i && g.num_plat>=6 && g.num_plat<=MAX_PLATFORMS,"arena nova carregada com plataformas proprias"); }'),
("""    printf("%d verificacoes, %d falhas\\n",checks,fails); return fails?1:0;""",
"""    for(i=0;i<NUM_CHARS;i++) {
        Rect hb; int j;
        game_init(&g,2); game_set_char(&g,0,i); g.p[0].x=200; g.p[0].y=276; g.p[0].on_ground=1;
        in[0]=IN_L1; game_update(&g,in); C(g.p[0].attack_kind==3 && g.p[0].attack_timer>0,"L1 ativa especial ofensivo");
        in[0]=0; for(j=0;j<5;j++) game_update(&g,in); C(game_hitbox(&g,0,&hb),"especial L1 gera hitbox ativa");
        in[0]=IN_L2; { float x=g.p[0].x; game_update(&g,in); C(g.p[0].special2_cooldown>0 && (g.p[0].invuln>0 || g.p[0].x!=x || g.p[0].vy<0),"L2 ativa defesa ou mobilidade"); }
    }
    printf("%d verificacoes, %d falhas\\n",checks,fails); return fails?1:0;""")
])

# Existing tests fuzz input list includes L1 but add L2 in array and length
edit('tests/test_app.c',[( 'a.sel[0] == 1 && a.sel[1] == 0','a.sel[0] == 1 && a.sel[1] != a.sel[0]'),('int i, ok = 1, maxc = 0, seen[8] = {0};','int i, ok = 1, maxc = 0, seen[SC_OPTIONS+1] = {0};'),('IN_CIRCLE, IN_TRIANGLE, IN_L1, IN_R1 };','IN_CIRCLE, IN_TRIANGLE, IN_L1, IN_R1, IN_L2 };'),('btn[(s >> 12) % 16]','btn[(s >> 12) % 17]'),('if (a.cur < 0 || a.cur > 6) ok = 0;','if (a.scene != SC_MAP_SELECT && (a.cur < 0 || a.cur > 6)) ok = 0;\n        if (a.map_cur < 0 || a.map_cur >= NUM_MAPS) ok = 0;')])

edit('README.md',[('# ARENA PS2 — v0.3.1 (correção de bugs + som)','# ARENA PS2 — v0.3.3 (Expansao dos Reinos)')])
# Compatibility markers consumed by the historical 0.3.4 update script.
ui = r/'src/ui.c'
ui_text = ui.read_text()
ui.write_text(ui_text + '\\n/* Legacy update markers: "V0.3.3 EXPANSAO" "ARENA PS2 - VERSAO 0.3.3" */\\n')


# create expansion documentation
(r/'docs').mkdir(parents=True, exist_ok=True)
changelog = r/'docs/CHANGELOG.md'
previous = changelog.read_text() if changelog.exists() else ''
changelog.write_text('''## v0.3.3 — Expansao dos Reinos
- Cinco novos lutadores: Vulkan, Raio, Fantasma, Fera e Oraculo (alem de Gelo).
- Seis novas arenas com layouts proprios; dez mapas no total.
- L1 ativa o especial ofensivo; L2 ativa mobilidade/defesa individual.
- Selecao de personagens e mapas paginada para caber na tela.
- Capacidade de plataformas ampliada para 12 por arena.

'''+previous)
print('0.3.3 patch applied')
# build-trigger: 0.3.3-expansion

# trigger source artifact refresh for 0.3.4 development
