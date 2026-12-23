# KO drops exactly one shared supply capsule; it is not duplicated if one is already on stage.
rep(p,'    p->alive = 0;\n    p->deaths++;','''    p->alive = 0;
    p->deaths++;
    p->weapon_held = 0; p->weapon_type = WEAPON_NONE; p->weapon_active = 0; p->weapon_life = 0;
    if (!g->pickup_active) {
        g->pickup_active = 1; g->pickup_timer = 28;
        g->pickup_x = p->x; if (g->pickup_x < g->plat[0].x+5) g->pickup_x = g->plat[0].x+5; if (g->pickup_x > g->plat[0].x+g->plat[0].w-25) g->pickup_x = g->plat[0].x+g->plat[0].w-25;
        g->pickup_y = g->plat[0].y-90.0f;
        g->pickup_vy = -2.0f; g->pickup_slot ^= 1;
    }''')
rep(p,'    if (!p->alive || f < ATTACK_STARTUP || f >= ATTACK_STARTUP + ATTACK_ACTIVE)\n        return 0;\n    out->w = c->hit_w * (p->attack_kind == 2 ? 1.30f : 1.0f);\n    out->h = c->hit_h * (p->attack_kind == 2 ? 1.22f : 1.0f);','''    if (!p->alive || f < ATTACK_STARTUP || f >= ATTACK_STARTUP + ATTACK_ACTIVE) return 0;
    if (p->weapon_held && (p->weapon_type==WEAPON_BOW || p->weapon_type==WEAPON_GUN ||
        p->weapon_type==WEAPON_MAGIC || p->weapon_type==WEAPON_BLASTER)) return 0;
    out->w = c->hit_w * (p->attack_kind == 2 ? 1.30f : 1.0f);
    out->h = c->hit_h * (p->attack_kind == 2 ? 1.22f : 1.0f);
    if (!p->weapon_held) { out->w *= .62f; out->h *= .78f; }
    else switch(p->weapon_type) {
        case WEAPON_SWORD: out->w*=1.35f; break;
        case WEAPON_HAMMER: case WEAPON_AXE: out->w*=1.42f; out->h*=1.12f; break;
        case WEAPON_GAUNTLET: out->w*=.92f; break;
        case WEAPON_SPEAR: out->w*=1.85f; out->h*=.78f; break;
        case WEAPON_SCYTHE: out->w*=1.48f; out->h*=1.25f; break;
        case WEAPON_WHIP: out->w*=1.95f; out->h*=.72f; break;
        case WEAPON_DUAL: out->w*=1.18f; break;
        default: break;
    }
    if (p->char_id==20 && p->bezerk_form) { out->w*=1.65f; out->h*=1.35f; }
    if (p->char_id==21 && p->lycan_form) { out->w*=1.35f; out->h*=1.18f; }''')
rep(p,'static const float sw[NUM_CHARS]={130,145,118,125,138,132,158,112,126,142,120,134,116,150,128,136,122,148,140,124};','static const float sw[NUM_CHARS]={130,145,118,125,138,132,158,112,126,142,120,134,116,150,128,136,122,148,140,124,190,145};')
rep(p,'static const float sh[NUM_CHARS]={96,105,112,92,102,118,104,126,96,108,100,116,122,110,98,106,114,104,120,128};','static const float sh[NUM_CHARS]={96,105,112,92,102,118,104,126,96,108,100,116,122,110,98,106,114,104,120,128,145,120};')
rep(p,'static const float skill_power[NUM_CHARS]={1.05f,1.18f,1.00f,1.12f,1.08f,1.15f,1.22f,0.96f,1.10f,1.16f,1.02f,1.14f,1.08f,1.20f,1.12f,1.09f,1.18f,1.05f,1.16f,1.13f};','static const float skill_power[NUM_CHARS]={1.05f,1.18f,1.00f,1.12f,1.08f,1.15f,1.22f,0.96f,1.10f,1.16f,1.02f,1.14f,1.08f,1.20f,1.12f,1.09f,1.18f,1.05f,1.16f,1.13f,1.35f,1.42f};')
rep(p,'static const float dash[NUM_CHARS]={9.0f,8.2f,10.2f,9.4f,11.0f,10.5f,7.2f,12.0f,8.0f,10.8f,8.5f,11.5f,9.6f,7.4f,9.8f,10.2f,11.2f,8.3f,9.3f,10.7f};','static const float dash[NUM_CHARS]={9.0f,8.2f,10.2f,9.4f,11.0f,10.5f,7.2f,12.0f,8.0f,10.8f,8.5f,11.5f,9.6f,7.4f,9.8f,10.2f,11.2f,8.3f,9.3f,10.7f,11.0f,12.0f};')
rep(p,'        body = q->bezerk_form ? (Rect){q->x-12.0f,q->y-34.0f,52.0f,80.0f}\n                              : (Rect){ q->x, q->y, PLAYER_W, PLAYER_H };','''        body = q->bezerk_form ? (Rect){q->x-12.0f,q->y-34.0f,52.0f,80.0f}
             : (q->char_id==21 && q->lycan_form) ? (Rect){q->x-8.0f,q->y-12.0f,44.0f,58.0f}
             : (Rect){ q->x, q->y, PLAYER_W, PLAYER_H };''')
rep(p,'            if (p->char_id == 20) mult *= p->bezerk_form ? 3.8f : 0.58f;\n            q->damage += c->attack_damage*mult;','''            if (p->weapon_held) {
                if(p->weapon_type==WEAPON_HAMMER || p->weapon_type==WEAPON_AXE) mult*=1.28f;
                else if(p->weapon_type==WEAPON_SPEAR || p->weapon_type==WEAPON_SCYTHE) mult*=1.12f;
                else if(p->weapon_type==WEAPON_GAUNTLET || p->weapon_type==WEAPON_DUAL) mult*=.92f;
            } else mult*=.72f;
            if (p->char_id == 20) mult *= p->bezerk_form ? 3.8f : 0.58f;
            if (p->char_id == 21 && p->lycan_form) mult *= 1.75f;
            q->damage += c->attack_damage*mult;''')
rep(p,'            if (p->char_id==20 && p->bezerk_form) speed=7.2f;','            if (p->char_id==20 && p->bezerk_form) speed=7.2f;\n            if (p->char_id==21 && p->lycan_form) speed=6.1f;')
rep(p,'    if (p->bezerk_flash>0) p->bezerk_flash--;\n    if (p->attack_timer==0) p->special=0;','''    if (p->bezerk_flash>0) p->bezerk_flash--;
    if (p->lycan_flash>0) p->lycan_flash--;
    if (p->char_id==21 && !p->lycan_form && p->damage>=35.0f) {
        p->lycan_form=1; p->lycan_flash=90; p->invuln=45; p->vx*=0.35f; p->vy=-2.0f;
        p->hit_mask=0; push_event(g,EV_SWING_HEAVY);
    }
    if (p->attack_timer==0) p->special=0;''')
rep(p,'p->bezerk_form=1; p->bezerk_flash=90; p->weapon_held=0; p->weapon_active=0;','p->bezerk_form=1; p->bezerk_flash=90; p->weapon_active=0; p->weapon_life=0;')
