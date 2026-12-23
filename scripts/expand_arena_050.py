#!/usr/bin/env python3
from pathlib import Path
import sys
root=Path(sys.argv[1]); s=root/'src'
def patch(p,a,b):
 t=p.read_text()
 if a not in t: raise SystemExit("missing patch anchor: "+a[:70])
 p.write_text(t.replace(a,b,1))
patch(s/'game.h','#define NUM_MAPS 4','#define NUM_MAPS 24')
patch(s/'game.h','#define NUM_CHARS 5','#define NUM_CHARS 20')
patch(s/'game.c','    { "VESPER", 4.9f, -11.4f, -10.8f, 0.88f, 5.5f, 6.0f, 35.0f, 26.0f, 135, 105, 220, "LAMINAS SOMBRIAS" },\n};','''    { "VESPER", 4.9f, -11.4f, -10.8f, 0.88f, 5.5f, 6.0f, 35.0f, 26.0f, 135, 105, 220, "LAMINAS SOMBRIAS" },
    { "AUREON",4.5f,-11.5f,-10.4f,1.00f,6.8f,6.8f,42,30,245,205,85,"ESPADA SOLAR" },
    { "KRAKEN",3.7f,-10.2f,-9.2f,1.30f,9.0f,8.0f,48,36,45,125,180,"TRIDENTE ABISSAL" },
    { "ZEPHYRA",5.2f,-12.2f,-11.2f,0.82f,5.2f,5.5f,34,25,120,225,210,"DANCA DO VENTO" },
    { "MALACH",4.0f,-10.6f,-9.8f,1.16f,7.8f,7.4f,44,34,90,170,100,"MACHADO VERDE" },
    { "NYX",5.0f,-11.8f,-11.0f,0.86f,5.7f,6.1f,36,27,100,75,165,"FOICES DA NOITE" },
    { "RAIKA",4.6f,-11.0f,-10.0f,0.98f,6.5f,6.5f,40,30,230,95,65,"LANCA TROVOES" },
    { "FROST",4.1f,-11.6f,-10.7f,1.08f,6.9f,6.9f,41,31,125,205,245,"LAMINA GLACIAL" },
    { "SOLARA",4.7f,-11.3f,-10.5f,0.94f,6.2f,6.4f,39,29,250,145,70,"ARCO ESTELAR" },
    { "GOLEM",3.5f,-9.8f,-9.0f,1.38f,9.5f,8.4f,50,38,130,120,105,"PUNHOS DE GRANITO" },
    { "MIRAGE",4.9f,-11.9f,-10.9f,0.88f,5.8f,6.0f,36,27,220,185,115,"PASSO ILUSORIO" },
    { "VOLT",5.1f,-11.7f,-10.8f,0.90f,6.1f,6.3f,38,28,245,220,65,"KATANAS ELETRICAS" },
    { "THORN",4.0f,-10.9f,-10.0f,1.12f,7.4f,7.2f,43,33,95,155,75,"LANCAS DE ESPINHO" },
    { "ONYX",4.4f,-11.2f,-10.2f,1.02f,7.0f,7.0f,42,31,75,80,105,"ESPADA OBSIDIANA" },
    { "PHOENIX",4.8f,-12.0f,-11.0f,0.92f,6.6f,6.7f,40,30,245,105,45,"RENASCER DAS CHAMAS" },
    { "ECLIPSE",4.6f,-11.5f,-10.6f,0.96f,6.7f,6.8f,41,30,110,105,155,"CORTE DO ECLIPSE" },
};''')
patch(s/'game.c','''    } else { /* Jardim Lunar */
        g->plat[0]=(Platform){90,325,460,26,1}; g->plat[1]=(Platform){145,245,115,10,0};
        g->plat[2]=(Platform){380,245,115,10,0}; g->plat[3]=(Platform){260,175,120,10,0};
        g->plat[4]=(Platform){15,295,70,9,0}; g->plat[5]=(Platform){555,295,70,9,0}; g->num_plat=6;
    }''','''    } else if (map_id == 3) {
        g->plat[0]=(Platform){90,325,460,26,1}; g->plat[1]=(Platform){145,245,115,10,0};
        g->plat[2]=(Platform){380,245,115,10,0}; g->plat[3]=(Platform){260,175,120,10,0};
        g->plat[4]=(Platform){15,295,70,9,0}; g->plat[5]=(Platform){555,295,70,9,0}; g->num_plat=6;
    } else {
        int v=map_id-4; float base=316.0f+(float)(v%4)*5.0f;
        g->plat[0]=(Platform){105.0f+(float)(v%3)*18.0f,base,430.0f-(float)(v%3)*36.0f,26,1};
        g->plat[1]=(Platform){35.0f+(float)((v*29)%90),238.0f+(float)(v%3)*9.0f,92.0f+(float)(v%2)*18.0f,10,0};
        g->plat[2]=(Platform){420.0f-(float)((v*17)%70),238.0f+(float)((v+1)%3)*9.0f,92.0f+(float)(v%2)*18.0f,10,0};
        g->plat[3]=(Platform){245.0f+(float)((v%3)-1)*28.0f,145.0f+(float)(v%4)*12.0f,110,10,0};
        g->num_plat=4;
        if(v%3==0){g->plat[4]=(Platform){12,292,72,9,0};g->plat[5]=(Platform){556,292,72,9,0};g->num_plat=6;}
        else if(v%3==1){g->plat[4]=(Platform){270,285,100,9,0};g->num_plat=5;}
    }''')
patch(s/'render.c','''    } else {                      /* jardim lunar: lua, pinheiros e vaga-lumes */
        disc(130,110,54,120,150,170); disc(130,110,44,232,238,220); disc(148,100,12,200,210,200);
        for (i = 0; i < 40; i++) gfx_rect((i*151)%640,(i*83)%220,2,2,180,210,255);
        for (i = 0; i < 9; i++) { int x = i*80+10, k, y = 190+(i*47)%70; gfx_rect(x+14,y,8,260,22,52,62); for (k = 0; k < 5; k++) gfx_rect(x+10-k*7,y+k*18,16+k*14,12,28,70,72); }
        skyline(460,58,30,7,14,36,48,0);
        motes(26,1,190,255,130,1);
    }''','''    } else if (map_id == 3) {
        disc(130,110,54,120,150,170); disc(130,110,44,232,238,220); disc(148,100,12,200,210,200);
        for(i=0;i<40;i++) gfx_rect((i*151)%640,(i*83)%220,2,2,180,210,255);
        for(i=0;i<9;i++){int x=i*80+10,k,y=190+(i*47)%70;gfx_rect(x+14,y,8,260,22,52,62);for(k=0;k<5;k++)gfx_rect(x+10-k*7,y+k*18,16+k*14,12,28,70,72);}
        skyline(460,58,30,7,14,36,48,0);motes(26,1,190,255,130,1);
    } else {
        static const int pal[20][6]={{18,45,78,90,190,245},{72,25,65,225,105,175},{18,65,58,75,220,155},{70,35,20,245,150,55},{25,35,82,105,145,255},{55,22,28,245,90,65},{20,58,88,80,205,235},{68,48,18,230,195,75},{30,65,38,115,220,95},{65,28,75,205,125,235},{15,55,70,80,225,210},{75,32,42,255,145,120},{28,42,72,135,175,245},{55,48,30,225,205,135},{18,62,48,90,230,160},{68,25,35,245,110,95},{35,55,88,150,210,250},{85,58,22,255,185,70},{75,20,45,235,70,135},{25,60,90,125,215,250}};
        int v=(map_id-4)%20,r=pal[v][3],gg=pal[v][4],bb=pal[v][5];
        for(i=0;i<7;i++){int x=(i*103+v*37)%700-30,h=75+((i*31+v*19)%125);gfx_rect(x,390-h,38,h,pal[v][0],pal[v][1],pal[v][2]);gfx_rect(x+7,390-h-12,24,12,pal[v][0]+12,pal[v][1]+12,pal[v][2]+12);}
        if(v%4==0){disc(500,105,48,r,gg,bb);for(i=0;i<7;i++)gfx_rect(70+i*82,185+(i%2)*24,52,7,r,gg,bb);}
        else if(v%4==1){for(i=0;i<9;i++){int x=i*78;gfx_rect(x,130+(i%3)*28,18,260,pal[v][0]+20,pal[v][1]+20,pal[v][2]+20);gfx_rect(x-9,130+(i%3)*28,36,9,r,gg,bb);}}
        else if(v%4==2){for(i=0;i<24;i++){int x=(i*67+anim_t/3)%660;gfx_rect(x,120+(i*43)%250,5,5,r,gg,bb);}skyline(450,66,55,v,pal[v][0],pal[v][1],pal[v][2],1);}
        else{disc(110,115,38,r,gg,bb);for(i=0;i<12;i++)gfx_rect((i*59+v*11)%640,150+(i*47)%230,8,22,r,gg,bb);}
        motes(22+v%12,1+v%4,r,gg,bb,v%2);
    }''')
patch(s/'ui.c','''    for (i = 0; i < n; i++) {
        const CharDef *c = &g_chars[i];
        float x = x0 + i * (card_w + gap);''','''    for (i = 0; i < 5; i++) {
        int shown=(a->sel[0]+i-2+n)%n;
        const CharDef *c=&g_chars[shown];
        float x=34.0f+i*116.0f;
        card_w=104.0f;''')
patch(s/'ui.c','render_character(x + card_w / 2 - PLAYER_W * 1.1f, y + 24 - (float)bob, 2.2f, i, 1, 0, 0);','render_character(x + card_w / 2 - PLAYER_W * 1.1f, y + 24 - (float)bob, 2.2f, shown, 1, 0, 0);')
patch(s/'ui.c','''        int sel = a->sel[k];
        float x = x0 + sel * (card_w + gap) - 4 * (k + 1);''','''        int sel = a->sel[k];
        int pos=2;
        float x=34.0f+pos*116.0f-4*(k+1);''')
patch(s/'ui.c','''static const char *const MAP_NAMES[NUM_MAPS] = { "ILHA DO CREPUSCULO", "RUINAS CELESTES", "FORJA VULCANICA", "JARDIM LUNAR" };
static void draw_map_select(const App *a)
{
    int i; menu_bg(a->t); heading("SELECIONE A ARENA",28);
    for(i=0;i<NUM_MAPS;i++) {
        float x=24+i*151.0f, y=115; int active=(i==a->map_cur);''','''static const char *const MAP_NAMES[NUM_MAPS]={"ILHA CREPUSCULO","RUINAS CELESTES","FORJA VULCANICA","JARDIM LUNAR","VALE DOS DRAGOES","CIDADE SUBMERSA","TEMPLO DO TROVAO","FLORESTA ESMERALDA","CASTELO DE GELO","DESERTO RUBRO","PORTO DAS NUVENS","CAVERNA CRISTAL","PICO DO FENIX","PANTANO SOMBRIO","OBSIDIANA NEGRA","ILHAS FLUTUANTES","TORRE DO TEMPO","COSTA DAS SEREIAS","VULCAO ANCESTRAL","SANTUARIO AURORA","TUNDRA DOS GIGANTES","RUINAS DO SOL","LABIRINTO RUBI","REINO DAS NUVENS"};
static void draw_map_select(const App *a)
{
    int i,first=(a->map_cur/4)*4; menu_bg(a->t); heading("SELECIONE A ARENA",28);
    for(i=0;i<4;i++) {
        int id=first+i; float x=24+i*151.0f,y=115; int active=(id==a->map_cur);''')
patch(s/'ui.c','''        if(i==0) { gfx_rect(x+12,y+118,112,12,95,160,90); gfx_rect(x+30,y+88,76,8,160,170,210); }
        else if(i==1) { gfx_rect(x+12,y+118,112,12,115,125,160); gfx_rect(x+12,y+85,30,8,180,190,220); gfx_rect(x+94,y+85,30,8,180,190,220); }
        else if(i==2) { gfx_rect(x+12,y+118,112,12,155,70,35); gfx_rect(x+48,y+90,40,8,255,110,30); }
        else { gfx_rect(x+12,y+118,112,12,70,115,105); gfx_rect(x+38,y+80,60,8,190,150,230); }
        font_text_center(x+68,y+153,2,MAP_NAMES[i],255,230,170);''','''        {int v=id,cr=70+(v*43)%170,cg=65+(v*67)%170,cb=80+(v*29)%170;
         gfx_rect(x+10,y+112,116,18,cr/2,cg/2,cb/2);gfx_rect(x+16,y+82,28+(v%3)*12,9,cr,cg,cb);
         gfx_rect(x+70,y+64,42,8,clampi(cr+35),clampi(cg+35),clampi(cb+35));gfx_rect(x+52,y+91,8,28,cr,cg,cb);
         gfx_rect(x+24+(v%4)*18,y+48,4,20,clampi(cr+50),clampi(cg+50),clampi(cb+50));}
        font_text_center(x+68,y+153,1.7f,MAP_NAMES[id],255,230,170);''')
patch(s/'ui.c','font_text_center(CX,380,3,"ESQUERDA/DIREITA ESCOLHE   X CONFIRMA",220,225,255);','{char pg[24];strcpy(pg,"PAGINA ");font_int(first/4+1,pg+7);strcat(pg,"/6");font_text_center(CX,350,2,pg,180,210,255);}\n    font_text_center(CX,380,3,"ESQUERDA/DIREITA ESCOLHE   X CONFIRMA",220,225,255);')
patch(s/'ui.c','"V0.4.0"','"V0.5.0"')
# Add character-specific weapon head/shape cues while keeping the 0.4.1 fighter anatomy.
patch(s/'render.c','if (id==1||id==3) {','if (id==1||id==3||id>=5) {')
# update stale tests for 20-character and 20-map ranges
patch(root/'tests/test_app.c','CHECK(a.sel[0] == 1 && a.sel[1] == 0, "CPU pegou personagem diferente");','CHECK(a.sel[0] != a.sel[1], "CPU pegou personagem diferente");')
patch(root/'tests/test_app.c','if (a.cur < 0 || a.cur > 6) ok = 0;','if (a.scene == SC_MAP_SELECT) { if (a.map_cur < 0 || a.map_cur >= NUM_MAPS) ok = 0; } else if (a.cur < 0 || a.cur > 6) ok = 0;')
patch(root/'tests/test_v025.c','C(NUM_CHARS==5,"cinco personagens registrados");','C(NUM_CHARS==20,"vinte personagens registrados");')
patch(root/'tests/test_v025.c','for(i=2;i<5;i++)','for(i=2;i<NUM_CHARS;i++)')
patch(root/'tests/test_v025.c','    for(i=0;i<NUM_CHARS;i++) { game_set_char(&g,0,i); C(g.p[0].char_id==i && g_chars[i].name[0]!=0,"personagem selecionavel"); }','''    for(i=0;i<NUM_CHARS;i++) { game_set_char(&g,0,i); C(g.p[0].char_id==i && g_chars[i].name[0]!=0,"personagem selecionavel"); }
    for(i=4;i<NUM_MAPS;i++){game_set_map(&g,i);C(g.map_id==i && g.num_plat>=4 && g.num_plat<=MAX_PLATFORMS,"mapa novo selecionavel");}''')

patch(s/'game.c','''    if (p->special == 2) {   /* explosao: area em volta do lutador */
        out->w = 130.0f; out->h = 96.0f;
        out->x = p->x + PLAYER_W/2 - 65.0f; out->y = p->y + PLAYER_H/2 - 48.0f;
        return 1;
    }''','''    if (p->special == 2) {
        static const float sw[NUM_CHARS]={130,145,118,125,138,132,158,112,126,142,120,134,116,150,128,136,122,148,140,124};
        static const float sh[NUM_CHARS]={96,105,112,92,102,118,104,126,96,108,100,116,122,110,98,106,114,104,120,128};
        out->w=sw[p->char_id]; out->h=sh[p->char_id];
        out->x=p->x+PLAYER_W*.5f-out->w*.5f; out->y=p->y+PLAYER_H*.5f-out->h*.5f;
        return 1;
    }''')
patch(s/'game.c','q->damage += c->attack_damage * (p->attack_kind == 2 ? 1.75f : 1.0f);','''{
            static const float skill_power[NUM_CHARS]={1.05f,1.18f,1.00f,1.12f,1.08f,1.15f,1.22f,0.96f,1.10f,1.16f,1.02f,1.14f,1.08f,1.20f,1.12f,1.09f,1.18f,1.05f,1.16f,1.13f};
            float mult=p->special?skill_power[p->char_id]:(p->attack_kind==2?1.75f:1.0f);
            q->damage += c->attack_damage*mult;
        }''')
patch(s/'game.c','''        p->attack_timer=30; p->hit_mask=0; p->special_cd=p->special==1?150:240;
        if (p->special==1) p->vx=(float)p->facing*9.0f; else p->vx*=.3f;''','''        {
            static const float dash[NUM_CHARS]={9.0f,8.2f,10.2f,9.4f,11.0f,10.5f,7.2f,12.0f,8.0f,10.8f,8.5f,11.5f,9.6f,7.4f,9.8f,10.2f,11.2f,8.3f,9.3f,10.7f};
            p->attack_timer=30; p->hit_mask=0;
            p->special_cd=p->special==1?150+(p->char_id%4)*8:220+(p->char_id%5)*12;
            if(p->special==1){
                p->vx=(float)p->facing*dash[p->char_id];
                if(p->char_id==7||p->char_id==12||p->char_id==19) p->vy=-3.2f;
            } else {
                p->vx*=.3f;
                if(p->char_id==6||p->char_id==13||p->char_id==17) p->vy=-2.0f;
            }
        }''')
patch(s/'render.c','''            gfx_rect(tipx-3*s,tipy-3*s,6*s,2*s,255,220,140);
        }''','''            gfx_rect(tipx-3*s,tipy-3*s,6*s,2*s,255,220,140);
            if(id>=5){
                int kind=(id-5)%5;
                gfx_rect(tipx-2*s,tipy-2*s,4*s,4*s,clampi(r+35),clampi(g+35),clampi(b+35));
                if(kind==0) gfx_rect(hx-5*s,hy-5*s,10*s,3*s,clampi(r+40),clampi(g+40),clampi(b+40));
                else if(kind==1) gfx_rect(tipx-4*s,tipy-4*s,8*s,3*s,clampi(r+45),clampi(g+45),clampi(b+45));
                else if(kind==2) gfx_rect(hx-2*s,hy-7*s,4*s,14*s,clampi(r+35),clampi(g+35),clampi(b+35));
                else if(kind==3) gfx_rect(tipx-5*s,tipy-2*s,10*s,4*s,clampi(r+45),clampi(g+45),clampi(b+45));
                else gfx_rect(hx-6*s,hy-3*s,12*s,6*s,clampi(r+35),clampi(g+35),clampi(b+35));
            }
        }''')
patch(s/'ui.c','"PS2 FIGHTERS"','"LEGENDS OF THE ARENA"')
print("Arena 0.5.0 expanded: 20 characters, 24 maps (4 originais + 20 novos)")
