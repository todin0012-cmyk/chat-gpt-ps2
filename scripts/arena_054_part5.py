# UI: redesign character selection as a compact 7x4 grid, fix overlap and add 22nd fighter.
p=src/'ui.c'
old='''    const float x0=8.0f, y0=74.0f, cw=84.0f, ch=82.0f, gx=6.0f, gy=7.0f;'''
rep(p,old,'''    const float x0=8.0f, y0=70.0f, cw=84.0f, ch=62.0f, gx=6.0f, gy=5.0f;''')
rep(p,'int row=i/7,col=i%7;','int row=i/7,col=i%7;')
rep(p,'    for(i=0;i<4;i++){float xx=x+48+i*(w-58)/4.0f;font_text(xx,y+27,1.5f,labels[i],190,195,205);bar(xx,y+43,(w-72)/4.0f,v[i],c->r,c->g,c->b);}','''    for(i=0;i<4;i++){float xx=x+48+i*(w-58)/4.0f;font_text(xx,y+27,1.5f,labels[i],190,195,205);bar(xx,y+43,(w-72)/4.0f,v[i],c->r,c->g,c->b);}
    font_text(x+48,y+54,1.3f,g_weapon_names[g_weapon_pairs[ch][0]],210,220,235); font_text(x+48+w*.48f,y+54,1.3f,g_weapon_names[g_weapon_pairs[ch][1]],210,220,235);''')
rep(p,'gfx_rect(x+34,y+22,16,27,clampi(c->r/2),clampi(c->g/2),clampi(c->b/2));\n        gfx_rect(x+35,y+12,14,13,c->r,c->g,c->b);\n        gfx_rect(x+32,y+24,5,13,clampi(c->r+25),clampi(c->g+25),clampi(c->b+25));\n        gfx_rect(x+47,y+24,5,13,clampi(c->r+25),clampi(c->g+25),clampi(c->b+25));','''gfx_rect(x+40,y+20,16,21,clampi(c->r/2),clampi(c->g/2),clampi(c->b/2));
        gfx_rect(x+41,y+10,14,13,c->r,c->g,c->b);
        gfx_rect(x+38,y+21,5,11,clampi(c->r+25),clampi(c->g+25),clampi(c->b+25));
        gfx_rect(x+53,y+21,5,11,clampi(c->r+25),clampi(c->g+25),clampi(c->b+25));''')
rep(p,'font_text_center(x+cw/2,y+58,1.8f,c->name,c->r,c->g,c->b);\n        gfx_rect(x+8,y+ch-8,cw-16,2,45+pulse/4,48+pulse/5,58+pulse/6);','font_text_center(x+cw/2,y+46,1.8f,c->name,c->r,c->g,c->b);\n        gfx_rect(x+8,y+ch-7,cw-16,2,45+pulse/4,48+pulse/5,58+pulse/6);')
rep(p,'int sel=a->sel[k],row=sel/7,col=sel%7;','int sel=a->sel[k],row=sel/7,col=sel%7;')
rep(p,'font_text(x+4,y-15,2.5f,k?"P2":"P1",r,g,b);','font_text(x+4,y-12,2.5f,k?"P2":"P1",r,g,b);')
rep(p,'"V0.5.2"','"V0.5.4"',1)
rep(p,'"ARENA PS2 - VERSAO 0.5.2"','"ARENA PS2 - VERSAO 0.5.4"')

p=src/'render.c'
rep(p,'static void draw_fighter(float x, float y, float s, int id, int facing, int pal, int flash, int armed, Pose po)','static void draw_fighter(float x, float y, float s, int id, int facing, int pal, int flash, int armed, int weapon_type, Pose po)')
rep(p,'void render_character_ex(float x,float y,float scale,int char_id,int facing,int palette,int flash,int armed)\n{ Pose po = {0,0,-1}; draw_fighter(x,y,scale,char_id,facing,palette,flash,armed,po); }','void render_character_ex(float x,float y,float scale,int char_id,int facing,int palette,int flash,int armed)\n{ Pose po = {0,0,-1}; if(char_id<0||char_id>=NUM_CHARS)char_id=0; draw_fighter(x,y,scale,char_id,facing,palette,flash,armed,g_weapon_pairs[char_id][0],po); }')
start='    /* Arsenal individual: cada lutador tem uma silhueta de arma diferente. */'
end='\n}\nvoid render_character('
t=p.read_text(encoding='utf-8'); a=t.index(start); b=t.index(end,a)
weapon=r'''    /* Silhueta e classe visual reais da arma equipada. */
    if(armed && weapon_type!=WEAPON_NONE) {
        float wa=po.swing<0?-1.12f:ang, ux=f*cosf(wa), uy=sinf(wa);
        float tx=hx+ux*25.0f*s, ty=hy+uy*25.0f*s;
        int wr=clampi(r+35),wg=clampi(g+35),wb=clampi(b+35);
        if(weapon_type==WEAPON_BOW){
            limb(hx+f*5*s,hy-14*s,hx+f*5*s,hy+14*s,2*s,wr,wg,wb);
            limb(hx+f*7*s,hy-14*s,hx+f*19*s,hy,2*s,210,195,160); limb(hx+f*19*s,hy,hx+f*7*s,hy+14*s,2*s,210,195,160);
            limb(hx+f*7*s,hy-14*s,hx+f*7*s,hy+14*s,1*s,235,225,195);
        } else if(weapon_type==WEAPON_GUN || weapon_type==WEAPON_BLASTER){
            box(hx+f*2*s,hy-4*s,17*s,8*s,weapon_type==WEAPON_GUN?65:45,weapon_type==WEAPON_GUN?75:95,weapon_type==WEAPON_GUN?88:145);
            gfx_rect(hx+f*15*s,hy-2*s,7*s,4*s,wr,wg,wb); gfx_rect(hx+f*5*s,hy+3*s,4*s,6*s,70,55,45);
            gfx_rect(hx+f*18*s,hy-5*s,3*s,3*s,240,220,130);
        } else if(weapon_type==WEAPON_MAGIC){
            limb(hx,hy,tx+ux*9*s,ty+uy*9*s,3*s,105,78,52); disc(tx+ux*9*s,ty+uy*9*s,7*s,wr,wg,wb);
        } else if(weapon_type==WEAPON_SWORD){
            limb(hx,hy,tx,ty,3.5f*s,195,210,225); gfx_rect(hx-4*s,hy-1*s,8*s,2*s,210,160,85); gfx_rect(tx-2*s,ty-2*s,4*s,4*s,245,250,255);
        } else if(weapon_type==WEAPON_HAMMER || weapon_type==WEAPON_AXE){
            limb(hx,hy,tx,ty,4*s,105,82,62); box(tx-8*s,ty-8*s,16*s,12*s,weapon_type==WEAPON_HAMMER?115:175,125,weapon_type==WEAPON_HAMMER?145:185); gfx_rect(tx-6*s,ty-10*s,12*s,3*s,wr,wg,wb);
        } else if(weapon_type==WEAPON_SPEAR){
            limb(hx,hy,tx+ux*17*s,ty+uy*17*s,3*s,150,125,85); limb(tx+ux*12*s,ty+uy*12*s,tx+ux*21*s,ty+uy*21*s,2*s,220,230,240);
        } else if(weapon_type==WEAPON_SCYTHE || weapon_type==WEAPON_WHIP){
            limb(hx,hy,tx,ty,3*s,125,95,65); limb(tx,ty,tx+f*12*s,ty-12*s,2.5f*s,wr,wg,wb); disc(tx+f*12*s,ty-12*s,3*s,wr,wg,wb);
        } else if(weapon_type==WEAPON_DUAL){
            limb(hx,hy,hx+f*19*s,hy-12*s,2.5f*s,215,225,240); limb(hx,hy+5*s,hx+f*18*s,hy+15*s,2.5f*s,215,225,240);
        } else if(weapon_type==WEAPON_GAUNTLET){
            box(hx-5*s,hy-4*s,12*s,10*s,wr,wg,wb); gfx_rect(hx+f*5*s,hy-2*s,7*s,5*s,240,220,170);
        }
    }'''
p.write_text(t[:a]+weapon+t[b:],encoding='utf-8')
rep(p,'draw_fighter(x-12.0f,y-35.0f,1.85f,p->char_id,p->facing,p->palette,\n                     p->hitstun>0 && (g->frame/2)%2,0,po);','draw_titan(x-12.0f,y-35.0f,p->facing,p->hitstun>0 && (g->frame/2)%2); if(p->weapon_held) draw_transform_weapon(x-12.0f,y-35.0f,p->facing,p->weapon_type);')
rep(p,'draw_fighter(x,y,1.0f,p->char_id,p->facing,p->palette,\n                     p->hitstun>0 && (g->frame/2)%2,p->weapon_held,po);','''if(p->char_id==21 && p->lycan_form) { draw_lycan(x-8.0f,y-12.0f,p->facing,p->hitstun>0 && (g->frame/2)%2); if(p->weapon_held) draw_transform_weapon(x-8.0f,y-12.0f,p->facing,p->weapon_type); }
        else draw_fighter(x,y,1.0f,p->char_id,p->facing,p->palette,p->hitstun>0 && (g->frame/2)%2,p->weapon_held,p->weapon_type,po);''')
marker='static void draw_player(const Game *g, int i)'
insert=r'''static void draw_titan(float x,float y,int facing,int flash)
{
    float cx=x+26.0f, top=y+2.0f; int glow=flash?255:205;
    box(cx-21,top+17,42,39,105,43,31); box(cx-27,top+15,17,24,125,52,36); box(cx+10,top+15,17,24,125,52,36);
    box(cx-18,top+50,15,27,68,35,30); box(cx+3,top+50,15,27,68,35,30);
    box(cx-25,top+31,13,29,145,62,39); box(cx+12,top+31,13,29,145,62,39);
    box(cx-14,top+1,28,22,135,57,39); box(cx-19,top-3,10,11,90,36,30); box(cx+9,top-3,10,11,90,36,30);
    gfx_rect(cx-12,top+8,8,3,glow,75,45); gfx_rect(cx+4,top+8,8,3,glow,75,45);
    gfx_rect(cx-9,top+25,18,3,215,125,75); gfx_rect(cx-13,top+39,26,3,65,22,20);
    gfx_rect(cx-24,top+19,8,7,205,105,65); gfx_rect(cx+16,top+19,8,7,205,105,65);
    gfx_rect(cx-14,top+78,12,4,35,24,22); gfx_rect(cx+3,top+78,12,4,35,24,22);
    gfx_rect(cx-31,top+53,15,12,225,170,125); gfx_rect(cx+16,top+53,15,12,225,170,125);
    gfx_rect(cx+(facing>0?17:-25),top+29,8,9,glow,105,55);
}
static void draw_lycan(float x,float y,int facing,int flash)
{
    float cx=x+22.0f, top=y+1.0f; int eye=flash?255:235;
    limb(cx-facing*7,top+40,cx-facing*20,top+35,6,92,75,58);
    box(cx-13,top+18,26,29,105,115,78); box(cx-18,top+20,9,20,125,130,88); box(cx+9,top+20,9,20,125,130,88);
    box(cx-12,top+43,9,17,65,68,54); box(cx+3,top+43,9,17,65,68,54);
    box(cx-12,top+2,24,20,115,125,86); box(cx-14,top-7,7,12,80,88,62); box(cx+7,top-7,7,12,80,88,62);
    box(cx-8,top+11,17,8,145,135,100); gfx_rect(cx+facing*5,top+12,6,5,45,35,30);
    gfx_rect(cx+facing*7,top+5,3,3,eye,210,70); gfx_rect(cx-facing*5,top+5,3,3,eye,210,70);
    gfx_rect(cx-19,top+33,8,4,215,215,190); gfx_rect(cx+11,top+33,8,4,215,215,190);
    gfx_rect(cx-14,top+60,10,3,35,32,28); gfx_rect(cx+4,top+60,10,3,35,32,28);
}
static void draw_transform_weapon(float x,float y,int facing,int type)
{
    float hx=x+(facing>0?47.0f:7.0f),hy=y+43.0f,tx=hx+facing*22.0f;
    if(type==WEAPON_HAMMER || type==WEAPON_AXE){gfx_rect(hx,hy,4,24,95,70,48);gfx_rect(tx-7,hy-8,18,14,185,170,145);}
    else if(type==WEAPON_SCYTHE){gfx_rect(hx,hy,4,27,115,90,60);gfx_rect(tx,hy-8,15,4,205,220,230);}
    else if(type==WEAPON_SWORD || type==WEAPON_SPEAR){gfx_rect(hx,hy,3,31,195,210,225);gfx_rect(tx,hy-5,6,8,235,235,245);}
    else if(type==WEAPON_BLASTER || type==WEAPON_GUN){gfx_rect(hx,hy,21,8,55,75,105);gfx_rect(tx,hy+2,7,3,245,190,90);}
    else if(type==WEAPON_GAUNTLET){gfx_rect(hx-5,hy-2,14,12,225,170,125);}
}
'''
rep(p,marker,insert+marker)
rep(p,'    if (p->weapon_active) {\n        gfx_rect(p->weapon_x - p->weapon_vx*2, p->weapon_y+3, 14, 3, c->r, c->g, c->b);\n        box(p->weapon_x, p->weapon_y, 18, 7, 200,224,245);\n    }','''    if (p->weapon_active) {
        int rr=p->weapon_type==WEAPON_GUN?255:((p->weapon_type==WEAPON_BOW)?210:150);
        int gg=p->weapon_type==WEAPON_GUN?185:220;
        box(p->weapon_x,p->weapon_y, p->weapon_type==WEAPON_GUN?10:14, p->weapon_type==WEAPON_MAGIC?10:5, rr,gg,245);
        gfx_rect(p->weapon_x-3,p->weapon_y+1,4,3,c->r,c->g,c->b);
    }''')
rep(p,'    draw_platforms(g);\n    for (i = 0; i < MAX_PLAYERS; i++)','''    draw_platforms(g);
    if(g->pickup_active && g->pickup_timer<=0) {
        int pulse=(g->frame/5)%2;
        gfx_rect(g->pickup_x-3,g->pickup_y-3,26,26,245,190,85);
        gfx_rect(g->pickup_x,g->pickup_y,20,20,220,65,125);
        gfx_rect(g->pickup_x+3,g->pickup_y+3,14,14,245,205,125);
        gfx_rect(g->pickup_x+8,g->pickup_y+2,4,16,255,245,220);
        gfx_rect(g->pickup_x+2,g->pickup_y+8,16,4,255,245,220);
        gfx_rect(g->pickup_x+9,g->pickup_y-5-pulse,3,3,255,255,220);
    }
    for (i = 0; i < MAX_PLAYERS; i++)''')
rep(p,'        if(p->char_id==20) font_text(x+66,y+21,2,p->bezerk_form?"TITÃ DESPERTO":(d>=20?"L1: DESPERTAR":"20: DESPERTAR"),p->bezerk_form?255:220,p->bezerk_form?120:190,90);','''        if(p->char_id==20) font_text(x+66,y+21,2,p->bezerk_form?"TITÃ DESPERTO":(d>=20?"L1: DESPERTAR":"20: DESPERTAR"),p->bezerk_form?255:220,p->bezerk_form?120:190,90);
        if(p->char_id==21) font_text(x+66,y+21,2,p->lycan_form?"LOBISOMEM":"FORMA HUMANA",p->lycan_form?180:220,p->lycan_form?255:190,110);
        if(p->weapon_held) font_text(x+105,y+39,1.5f,g_weapon_names[p->weapon_type],210,220,240);
        else font_text(x+105,y+39,1.5f,"SEM ARMA",150,155,170);''')
rep(p,'static void draw_hud(const Game *g)\n{\n    int i,k;','static void draw_hud(const Game *g)\n{\n    int i;')
rep(p,'            for(k=0;k<p->stocks&&k<8;k++) gfx_rect(x+108+k*13,y+39,9,6,c->r,c->g,c->b);','')
rep(p,'    for(i=0;i<g->num_players;i++){\n        const Player *p=&g->p[i];','''    if(g->start_stocks>0) {
        int sec=(g->match_time_frames+59)/60; char clock[16],mm[8],ss[8];
        font_int(sec/60,mm); if(sec%60<10){strcpy(ss,"0");font_int(sec%60,ss+1);}else font_int(sec%60,ss);
        strcpy(clock,mm); strcat(clock,":"); strcat(clock,ss);
        gfx_rect(WORLD_W/2-36,68,72,24,12,16,32); font_text_center(WORLD_W/2,72,3,clock,255,225,145);
    }
    for(i=0;i<g->num_players;i++){
        const Player *p=&g->p[i];''')
rep(p,'font_text(70, 112, 2, "CIRCLE DODGE  R1 THROW  L1 L2 SPECIAL", 230, 230, 255);','font_text(70, 112, 2, "CIRCLE ESQUIVA  R1 TROCA ARMA  L1/L2 ESPECIAL", 230, 230, 255);')
print('Arena 0.5.4 render and UI patches applied.')
