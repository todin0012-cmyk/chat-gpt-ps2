rep(p,'    g->ev_count = 0;\n    for (i = 0; i < MAX_PLAYERS; i++)','''    g->ev_count = 0;
    if(g->pickup_active) {
        if(g->pickup_timer>0) g->pickup_timer--;
        else {
            float old_bottom=g->pickup_y+20.0f;
            g->pickup_vy+=0.42f; if(g->pickup_vy>8.0f) g->pickup_vy=8.0f;
            g->pickup_y+=g->pickup_vy;
            for(i=0;i<g->num_plat;i++) if(g->pickup_vy>=0 && old_bottom<=g->plat[i].y && g->pickup_y+20.0f>=g->plat[i].y && g->pickup_x+20>g->plat[i].x && g->pickup_x<g->plat[i].x+g->plat[i].w) {
                g->pickup_y=g->plat[i].y-20.0f; g->pickup_vy=0; break;
            }
        }
    }
    for (i = 0; i < MAX_PLAYERS; i++)''')
rep(p,'    /* fim de partida: sobrou no maximo 1 jogador com vidas */\n    if (g->start_stocks > 0 && !g->over) {','''    /* Relogio de 3 minutos em partidas com vidas. Empate resolvido por KOs e depois dano. */
    if(g->start_stocks>0 && !g->over && g->match_time_frames>0) g->match_time_frames--;
    if(g->start_stocks>0 && !g->over && g->match_time_frames==0) {
        int best=-1; float best_damage=999999.0f; int tied=0;
        for(i=0;i<g->num_players;i++) if(g->p[i].active && !g->p[i].out) {
            if(best<0 || g->p[i].kos>g->p[best].kos || (g->p[i].kos==g->p[best].kos && g->p[i].damage<best_damage)) {
                best=i; best_damage=g->p[i].damage; tied=0;
            } else if(g->p[i].kos==g->p[best].kos && g->p[i].damage==best_damage) tied=1;
        }
        g->over=1; g->winner=(best<0 || tied)?-1:best;
    }
    /* fim de partida: sobrou no maximo 1 jogador com vidas */
    if (g->start_stocks > 0 && !g->over) {''')
