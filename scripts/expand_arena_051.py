#!/usr/bin/env python3
from pathlib import Path
import sys
root=Path(sys.argv[1]); src=root/'src'
def rep(path, old, new):
    t=path.read_text()
    if old not in t: raise SystemExit("missing patch anchor in %s: %s"%(path,old[:90]))
    path.write_text(t.replace(old,new,1))

p=src/'game.h'
rep(p,'#define NUM_CHARS 20','#define NUM_CHARS 21')
rep(p,'    int   special_cd;','    int   special_cd;\n    int   bezerk_form;       /* 0 humano fraco; 1 forma titã desbloqueada aos 50% */\n    int   bezerk_flash;      /* frames de aura da transformação */')

p=src/'game.c'
rep(p,'    { "ECLIPSE",4.6f,-11.5f,-10.6f,0.96f,6.7f,6.8f,41,30,110,105,155,"CORTE DO ECLIPSE" },\n};',
'''    { "ECLIPSE",4.6f, -11.5f, -10.6f, 0.96f,6.7f,6.8f,41,30,110,105,155,"CORTE DO ECLIPSE" },
    { "BEZERK", 3.0f, -9.0f, -8.0f, 0.72f, 2.8f, 3.0f, 22.0f, 18.0f, 105, 55, 45, "TITÃ ADORMECIDO - 50% PARA DESPERTAR" },
};''')
rep(p,'    p->weapon_held = 1; p->weapon_active = 0;','    p->bezerk_form = 0; p->bezerk_flash = 0;\n    p->weapon_held = (p->char_id == 20) ? 0 : 1; p->weapon_active = 0;')
rep(p,'    g->p[i].char_id = char_id;','    g->p[i].char_id = char_id;\n    g->p[i].weapon_held = (char_id == 20) ? 0 : 1;\n    g->p[i].weapon_active = 0; g->p[i].bezerk_form = 0; g->p[i].bezerk_flash = 0;')
rep(p,'    out->w = c->hit_w * (p->attack_kind == 2 ? 1.30f : 1.0f);\n    out->h = c->hit_h * (p->attack_kind == 2 ? 1.22f : 1.0f);',
'''    out->w = c->hit_w * (p->attack_kind == 2 ? 1.30f : 1.0f);
    out->h = c->hit_h * (p->attack_kind == 2 ? 1.22f : 1.0f);
    if (p->char_id == 20) {
        if (p->bezerk_form) { out->w = 112.0f; out->h = 100.0f; }
        else { out->w = 24.0f; out->h = 20.0f; }
    }''')
rep(p,'        out->w=sw[p->char_id]; out->h=sh[p->char_id];',
'''        out->w=sw[p->char_id]; out->h=sh[p->char_id];
        if (p->char_id == 20) { out->w=p->bezerk_form?190.0f:36.0f; out->h=p->bezerk_form?145.0f:28.0f; }''')
rep(p,'        body = (Rect){ q->x, q->y, PLAYER_W, PLAYER_H };',
'''        body = q->bezerk_form ? (Rect){q->x-12.0f,q->y-34.0f,52.0f,80.0f}
                              : (Rect){ q->x, q->y, PLAYER_W, PLAYER_H };''')
rep(p,'            float mult=p->special?skill_power[p->char_id]:(p->attack_kind==2?1.75f:1.0f);\n            q->damage += c->attack_damage*mult;',
'''            float mult=p->special?skill_power[p->char_id]:(p->attack_kind==2?1.75f:1.0f);
            if (p->char_id == 20) mult *= p->bezerk_form ? 3.8f : 0.58f;
            q->damage += c->attack_damage*mult;''')
rep(p,'        kb = (c->attack_kb * (p->attack_kind == 2 ? 1.48f : 1.0f) + q->damage * KB_GROWTH) / qc->weight;',
'''        kb = (c->attack_kb * (p->attack_kind == 2 ? 1.48f : 1.0f) + q->damage * KB_GROWTH) / qc->weight;
        if (p->char_id == 20 && p->bezerk_form) kb *= 2.25f;''')
rep(p,'        if (in & IN_LEFT)  target -= c->run_speed;\n        if (in & IN_RIGHT) target += c->run_speed;',
'''        {
            float speed=c->run_speed;
            if (p->char_id==20 && p->bezerk_form) speed=7.2f;
            if (in & IN_LEFT)  target -= speed;
            if (in & IN_RIGHT) target += speed;
        }''')
rep(p,'            p->vy = c->jump_vel;\n            p->on_ground = 0;',
'''            p->vy = (p->char_id==20 && p->bezerk_form) ? -13.2f : c->jump_vel;
            p->on_ground = 0;''')
rep(p,'            p->vy = c->double_jump_vel;\n            p->jumps_left--;',
'''            p->vy = (p->char_id==20 && p->bezerk_form) ? -11.8f : c->double_jump_vel;
            p->jumps_left--;''')
rep(p,'    if (p->special_cd>0) p->special_cd--;\n    if (p->attack_timer==0) p->special=0;\n    if (can_act && p->attack_timer==0 && p->special_cd==0 && (pressed&(IN_L1|IN_L2))) {',
'''    if (p->special_cd>0) p->special_cd--;
    if (p->bezerk_flash>0) p->bezerk_flash--;
    if (p->attack_timer==0) p->special=0;
    /* L1 desperta o Titã somente depois de receber 50% de dano. */
    if (p->char_id==20 && !p->bezerk_form && p->damage>=50.0f &&
        can_act && p->attack_timer==0 && (pressed&IN_L1)) {
        p->bezerk_form=1; p->bezerk_flash=90; p->weapon_held=0; p->weapon_active=0;
        p->special=0; p->special_cd=180; p->invuln=90; p->vx=0; p->vy=-2.5f;
        p->hit_mask=0; push_event(g,EV_SWING_HEAVY);
    }
    if (can_act && p->attack_timer==0 && p->special_cd==0 && (pressed&(IN_L1|IN_L2)) &&
        !(p->char_id==20 && !p->bezerk_form)) {''')
rep(p,'''            if(p->special==1){
                p->vx=(float)p->facing*dash[p->char_id];
                if(p->char_id==7||p->char_id==12||p->char_id==19) p->vy=-3.2f;
            } else {
                p->vx*=.3f;
                if(p->char_id==6||p->char_id==13||p->char_id==17) p->vy=-2.0f;
            }''',
'''            if(p->char_id==20 && p->bezerk_form) {
                p->attack_timer=30; p->hit_mask=0; p->special_cd=p->special==1?115:190;
                if(p->special==1) { p->vx=(float)p->facing*14.0f; p->vy=-1.5f; }
                else { p->vx*=.12f; p->vy=p->on_ground?-5.5f:-2.0f; }
            } else if(p->special==1) {
                p->vx=(float)p->facing*dash[p->char_id];
                if(p->char_id==7||p->char_id==12||p->char_id==19) p->vy=-3.2f;
            } else {
                p->vx*=.3f;
                if(p->char_id==6||p->char_id==13||p->char_id==17) p->vy=-2.0f;
            }''')
rep(p,'    if (can_act && (pressed&IN_R1) && p->weapon_held) {','    if (p->char_id!=20 && can_act && (pressed&IN_R1) && p->weapon_held) {')
rep(p,'    if (p->weapon_active) {','    if (p->char_id!=20 && p->weapon_active) {')

p=src/'render.c'
rep(p,'    if (id < 0 || id >= NUM_CHARS) id = 0;','    if (id < 0 || id >= NUM_CHARS) id = 0;\n    if (id == 20) armed = 0;')
rep(p,'''    } else {
        box(cx-9*s,y-4*s+bob,18*s,8*s,67,48,137);
        box(cx-f*11*s-2*s,y+1*s+bob,6*s,15*s,49,35,105);
        gfx_rect(cx+f*3*s,y+6*s+bob,5*s,3*s,184,145,255);
    }''',
'''    } else if (id == 20) {
        box(cx-12*s,y-5*s+bob,24*s,10*s,65,35,30);
        box(cx-13*s,y-9*s+bob,7*s,9*s,155,65,35);
        box(cx+6*s,y-9*s+bob,7*s,9*s,155,65,35);
        gfx_rect(cx-5*s,y+7*s+bob,10*s,3*s,245,155,75);
    } else {
        box(cx-9*s,y-4*s+bob,18*s,8*s,67,48,137);
        box(cx-f*11*s-2*s,y+1*s+bob,6*s,15*s,49,35,105);
        gfx_rect(cx+f*3*s,y+6*s+bob,5*s,3*s,184,145,255);
    }''')
rep(p,'    if (!p->alive) return;','    if (!p->alive) return;')
rep(p,'    /* aura de carga da explosao (L2) */\n    if (p->special == 2 && p->attack_timer > 16) sparks(cx, cy, 8+(p->attack_timer-16)*4.0f, 12, g->frame*0.2f, c);\n\n    draw_fighter(x, y, 1.0f, p->char_id, p->facing, p->palette,\n                 p->hitstun > 0 && (g->frame/2)%2, p->weapon_held, po);',
'''    /* Aura crescente durante o despertar do Bezerk. */
    if (p->char_id==20 && p->bezerk_form && p->bezerk_flash>0)
        sparks(cx,cy,24.0f+(90-p->bezerk_flash)*1.1f,28,g->frame*0.22f,c);
    if (p->special == 2 && p->attack_timer > 16)
        sparks(cx, cy, 8+(p->attack_timer-16)*4.0f, 12, g->frame*0.2f, c);

    if (p->char_id==20 && p->bezerk_form) {
        /* Escala 1.85x, com os pés alinhados ao chão: Titã muito maior que o elenco. */
        draw_fighter(x-12.0f,y-35.0f,1.85f,p->char_id,p->facing,p->palette,
                     p->hitstun>0 && (g->frame/2)%2,0,po);
    } else {
        draw_fighter(x,y,1.0f,p->char_id,p->facing,p->palette,
                     p->hitstun>0 && (g->frame/2)%2,p->weapon_held,po);
    }''')
rep(p,'        font_text(x,y+20,5,num,255,d>100?70:235,d>100?65:255);',
'''        font_text(x,y+20,5,num,255,d>100?70:235,d>100?65:255);
        if(p->char_id==20) font_text(x+66,y+21,2,p->bezerk_form?"TITÃ DESPERTO":(d>=50?"L1: DESPERTAR":"50%: DESPERTAR"),p->bezerk_form?255:220,p->bezerk_form?120:190,90);''')
rep(p,'    if (p->special == 2 && p->attack_timer <= 16) {        /* onda de choque */',
'''    if (p->char_id==20 && p->bezerk_form && p->special==2 && p->attack_timer<=16) {
        float rad=(16-p->attack_timer)*9.0f+30.0f;
        sparks(cx,cy,rad,34,0,c); sparks(cx,cy,rad*.68f,24,g->frame*.4f,c);
    } else if (p->special == 2 && p->attack_timer <= 16) {        /* onda de choque */''')

p=src/'ui.c'
rep(p,'"V0.5.0"','"V0.5.1"')
rep(p,'font_text_center(CX, 110, 3, "ARENA PS2 - VERSAO 0.4.0", 255, 220, 80);','font_text_center(CX, 110, 3, "ARENA PS2 - VERSAO 0.5.1", 255, 220, 80);')
rep(root/'tests/test_v025.c','C(NUM_CHARS==20,"vinte personagens registrados");','C(NUM_CHARS==21,"vinte e um personagens registrados");')
print("Arena 0.5.1: Bezerk adicionado; transformação aos 50% de dano.")
