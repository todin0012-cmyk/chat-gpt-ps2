# R1 alterna entre as duas armas exclusivas do personagem.
rep(p,'    /* Quadrado: leve. Triangulo: pesado/especial, direcional pelo analogico. */','''    /* R1 alterna entre as duas armas exclusivas do personagem. */
    if (can_act && (pressed&IN_R1) && p->weapon_held) {
        p->weapon_slot^=1; p->weapon_type=g_weapon_pairs[p->char_id][p->weapon_slot];
        p->attack_timer=0; p->weapon_active=0; push_event(g,EV_WEAPON_SWAP);
    }
    /* Quadrado: leve. Triangulo: pesado/especial, direcional pelo analogico. */''')
old='''    if (can_act && p->attack_timer==0 && p->attack_cooldown==0 && (pressed&(IN_ATTACK|IN_TRIANGLE))) {
        int heavy=(pressed&IN_TRIANGLE)!=0;
        p->attack_kind=heavy?2:1;
        p->attack_dir=(in&IN_DOWN)?3:((in&IN_UP)?2:((in&(IN_LEFT|IN_RIGHT))?1:0));
        p->attack_timer=heavy?(p->char_id==0?24:30):ATTACK_FRAMES; p->hit_mask=0;
        push_event(g, heavy ? EV_SWING_HEAVY : EV_SWING);'''
new='''    if (can_act && p->attack_timer==0 && p->attack_cooldown==0 && ((pressed&(IN_ATTACK|IN_TRIANGLE)) || (p->weapon_held && p->weapon_type==WEAPON_GUN && (in&IN_ATTACK)))) {
        int heavy=(pressed&IN_TRIANGLE)!=0;
        int ranged=p->weapon_held && (p->weapon_type==WEAPON_BOW || p->weapon_type==WEAPON_GUN || p->weapon_type==WEAPON_MAGIC || p->weapon_type==WEAPON_BLASTER);
        p->attack_kind=heavy?2:1;
        p->attack_dir=(in&IN_DOWN)?3:((in&IN_UP)?2:((in&(IN_LEFT|IN_RIGHT))?1:0));
        p->hit_mask=0;
        if(ranged) {
            if(!p->weapon_active) {
            float speed=(p->weapon_type==WEAPON_GUN)?12.5f:((p->weapon_type==WEAPON_BOW)?8.5f:9.5f);
            p->weapon_active=1; p->weapon_life=p->weapon_type==WEAPON_GUN?12:72; p->weapon_x=p->x+(p->facing>0?PLAYER_W:-10.0f);
            p->weapon_y=p->y+18.0f; p->weapon_vx=p->facing*speed;
            p->weapon_vy=p->attack_dir==2?-1.8f:(p->attack_dir==3?1.8f:0.0f);
            p->weapon_damage=heavy?8.0f:5.0f;
            p->attack_timer=8; p->attack_cooldown=p->weapon_type==WEAPON_GUN?8:18; push_event(g,heavy?EV_SWING_HEAVY:EV_SWING);
            }
        } else {
            p->attack_timer=heavy?(p->char_id==0?24:30):ATTACK_FRAMES;
            push_event(g, heavy ? EV_SWING_HEAVY : EV_SWING);
        }'''
rep(p,old,new)
rep(p,'    if (p->attack_timer>0) {\n        apply_hits(g,i); p->attack_timer--;','''    if (p->attack_timer>0) {
        if (!(p->weapon_held && (p->weapon_type==WEAPON_BOW || p->weapon_type==WEAPON_GUN || p->weapon_type==WEAPON_MAGIC || p->weapon_type==WEAPON_BLASTER))) apply_hits(g,i);
        p->attack_timer--;
        if (p->attack_timer==0) {
            if(p->weapon_held && (p->weapon_type==WEAPON_BOW || p->weapon_type==WEAPON_GUN || p->weapon_type==WEAPON_MAGIC || p->weapon_type==WEAPON_BLASTER)) p->attack_cooldown=p->weapon_type==WEAPON_GUN?4:18;
            else p->attack_cooldown=p->attack_kind==2?22:ATTACK_COOLDOWN;
        }''')
rep(p,'        if (p->attack_timer==0) p->attack_cooldown=p->attack_kind==2?22:ATTACK_COOLDOWN;','')
start='    /* R1 arremessa a arma; colisao causa dano e knockback. */'
end='\n    /* ---- gravidade e colisao com plataformas ---- */'
a=p.read_text(encoding='utf-8').index(start); b=p.read_text(encoding='utf-8').index(end,a)
projectile=r'''    /* Projeteis de arco, magia, blaster e metralhadora: ataque a distancia real. */
    if (p->weapon_active) {
        int j; p->weapon_x+=p->weapon_vx; p->weapon_y+=p->weapon_vy; p->weapon_life--;
        if(p->weapon_life<=0 || p->weapon_x<-24 || p->weapon_x>WORLD_W+24 || p->weapon_y<-20 || p->weapon_y>WORLD_H+30) p->weapon_active=0;
        for(j=0;j<MAX_PLAYERS;j++) if(j!=i && g->p[j].active && g->p[j].alive && p->weapon_active) {
            Player *q=&g->p[j];
            if(q->invuln>0) continue;
            if(p->weapon_x<q->x+PLAYER_W && p->weapon_x+14>q->x && p->weapon_y<q->y+PLAYER_H && p->weapon_y+8>q->y) {
                float dir=p->weapon_vx>=0?1.0f:-1.0f;
                q->damage+=p->weapon_damage; q->vx=dir*(4.0f+q->damage*.045f); q->vy=-3.8f;
                q->on_ground=0; q->hitstun=14; q->last_hitter=i; q->last_hit_frame=g->frame;
                q->attack_timer=0; q->dodge_timer=0; push_event(g,EV_WEAPON_HIT); p->weapon_active=0;
            }
        }
    }
    /* Caixa de suprimento: um unico item no mapa; o primeiro jogador a tocar recebe sua arma. */
    if(g->pickup_active && g->pickup_timer<=0 && !p->weapon_held &&
       p->x<g->pickup_x+22 && p->x+PLAYER_W>g->pickup_x &&
       p->y<g->pickup_y+20 && p->y+PLAYER_H>g->pickup_y) {
        p->weapon_slot=g->pickup_slot; p->weapon_type=g_weapon_pairs[p->char_id][p->weapon_slot];
        p->weapon_held=1; g->pickup_active=0; push_event(g,EV_PICKUP);
    }
'''
p.write_text(p.read_text(encoding='utf-8')[:a]+projectile+p.read_text(encoding='utf-8')[b:],encoding='utf-8')
