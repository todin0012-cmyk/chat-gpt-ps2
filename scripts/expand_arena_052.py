#!/usr/bin/env python3
"""Arena PS2 0.5.2 visual overhaul: redesigned roster grid, bespoke weapons/armor and map layouts."""
from pathlib import Path
import sys

root=Path(sys.argv[1]); src=root/'src'

def replace_once(path, old, new):
    t=path.read_text(encoding="utf-8")
    if old not in t:
        raise SystemExit("missing 0.5.2 patch anchor in %s: %s"%(path,old[:100]))
    path.write_text(t.replace(old,new,1),encoding="utf-8")

def replace_function(path, start, end, new):
    t=path.read_text(encoding="utf-8")
    a=t.index(start); b=t.index(end,a)
    path.write_text(t[:a]+new+"\n\n"+t[b:],encoding="utf-8")

# --- Fighters: distinct silhouettes, armor identities and weapon families. ---
p=src/'render.c'
replace_once(p,'''    /* Pescoco, orelha e cabeca com sombra lateral e rosto. */''','''    /* Identidade visual: cada guerreiro recebe silhueta, protecoes e detalhes proprios. */
    if (id >= 5 && id <= 19) {
        int v=id-5;
        if (v%5==0) { /* placas nobres */
            box(cx-11*s,y+15*s+bob,6*s,10*s,clampi(r+30),clampi(g+25),clampi(b+25));
            box(cx+5*s,y+15*s+bob,6*s,10*s,clampi(r+30),clampi(g+25),clampi(b+25));
            gfx_rect(cx-7*s,y+31*s+bob,14*s,3*s,235,198,112);
        } else if (v%5==1) { /* armadura pesada */
            box(cx-11*s,y+16*s+bob,7*s,12*s,clampi(r/2+30),clampi(g/2+30),clampi(b/2+30));
            box(cx+4*s,y+16*s+bob,7*s,12*s,clampi(r/2+30),clampi(g/2+30),clampi(b/2+30));
            gfx_rect(cx-9*s,y+20*s+bob,18*s,3*s,clampi(r+50),clampi(g+50),clampi(b+50));
        } else if (v%5==2) { /* manto assimetrico */
            gfx_rect(cx-f*10*s,y+17*s+bob,8*s,20*s,clampi(r/2),clampi(g/2),clampi(b/2));
            gfx_rect(cx-f*9*s,y+19*s+bob,5*s,14*s,clampi(r+28),clampi(g+28),clampi(b+28));
        } else if (v%5==3) { /* couro e correias */
            gfx_rect(cx-8*s,y+19*s+bob,16*s,2*s,65,42,28);
            gfx_rect(cx-7*s,y+25*s+bob,14*s,2*s,65,42,28);
            gfx_rect(cx-8*s,y+30*s+bob,5*s,5*s,clampi(r+45),clampi(g+25),clampi(b+15));
        } else { /* cristal arcano */
            gfx_rect(cx-2*s,y+16*s+bob,4*s,13*s,clampi(r+45),clampi(g+45),clampi(b+55));
            gfx_rect(cx-8*s,y+18*s+bob,4*s,7*s,clampi(r/2+25),clampi(g/2+25),clampi(b/2+35));
            gfx_rect(cx+4*s,y+18*s+bob,4*s,7*s,clampi(r/2+25),clampi(g/2+25),clampi(b/2+35));
        }
    }

    /* Pescoco, orelha e cabeca com sombra lateral e rosto. */''')
replace_once(p,'''    } else {
        box(cx-9*s,y-4*s+bob,18*s,8*s,67,48,137);
        box(cx-f*11*s-2*s,y+1*s+bob,6*s,15*s,49,35,105);
        gfx_rect(cx+f*3*s,y+6*s+bob,5*s,3*s,184,145,255);
    }

    /* Braco dianteiro articulado''','''    } else if (id >= 5 && id <= 19) {
        int v=id-5;
        if(v%6==0){ box(cx-10*s,y-5*s+bob,20*s,8*s,clampi(r/2),clampi(g/2),clampi(b/2)); gfx_rect(cx-7*s,y-7*s+bob,14*s,3*s,clampi(r+55),clampi(g+55),clampi(b+55)); }
        else if(v%6==1){ box(cx-10*s,y-3*s+bob,20*s,9*s,48,53,66); box(cx-12*s,y-5*s+bob,6*s,13*s,clampi(r+20),clampi(g+20),clampi(b+20)); box(cx+6*s,y-5*s+bob,6*s,13*s,clampi(r+20),clampi(g+20),clampi(b+20)); }
        else if(v%6==2){ box(cx-9*s,y-4*s+bob,18*s,7*s,clampi(r/2),clampi(g/2),clampi(b/2)); gfx_rect(cx-8*s,y+1*s+bob,5*s,10*s,clampi(r+35),clampi(g+35),clampi(b+35)); }
        else if(v%6==3){ box(cx-10*s,y-3*s+bob,20*s,7*s,clampi(r/2),clampi(g/2),clampi(b/2)); gfx_rect(cx-8*s,y-6*s+bob,5*s,5*s,clampi(r+55),clampi(g+35),clampi(b+25)); gfx_rect(cx+3*s,y-6*s+bob,5*s,5*s,clampi(r+55),clampi(g+35),clampi(b+25)); }
        else if(v%6==4){ box(cx-9*s,y-4*s+bob,18*s,9*s,clampi(r/2),clampi(g/2),clampi(b/2)); gfx_rect(cx-7*s,y-7*s+bob,14*s,3*s,clampi(r+50),clampi(g+50),clampi(b+50)); }
        else { box(cx-10*s,y-4*s+bob,20*s,8*s,30,35,48); gfx_rect(cx-7*s,y-2*s+bob,14*s,3*s,clampi(r+60),clampi(g+60),clampi(b+60)); }
    } else {
        box(cx-9*s,y-4*s+bob,18*s,8*s,67,48,137);
        box(cx-f*11*s-2*s,y+1*s+bob,6*s,15*s,49,35,105);
        gfx_rect(cx+f*3*s,y+6*s+bob,5*s,3*s,184,145,255);
    }

    /* Braco dianteiro articulado''')

# Replace the one-size-fits-all weapon with distinct silhouettes.
t=p.read_text(encoding="utf-8")
a=t.index("    /* Armas com guarda, punho e fio iluminado. */")
b=t.index("\n}\nvoid render_character(",a)
weapon=r'''    /* Arsenal individual: cada lutador tem uma silhueta de arma diferente. */
    if (armed && id != 20) {
        float wa=po.swing<0?-1.12f:ang;
        float ux=f*cosf(wa), uy=sinf(wa);
        float tx=hx+ux*25.0f*s, ty=hy+uy*25.0f*s;
        int wr=clampi(r+35), wg=clampi(g+35), wb=clampi(b+35);
        if (id==0 || id==13) { /* espada longa / katana curva */
            limb(hx,hy,tx,ty,3.5f*s,190,205,220);
            gfx_rect(hx-4*s,hy-1*s,8*s,2*s,210,160,85);
            gfx_rect(tx-2*s,ty-2*s,4*s,4*s,245,250,255);
            if(id==13) gfx_rect(hx+f*4*s,hy-2*s,3*s,8*s,wr,wg,wb);
        } else if(id==1 || id==8) { /* martelo de guerra / machado */
            limb(hx,hy,tx,ty,4*s,105,82,62);
            box(tx-8*s,ty-8*s,16*s,12*s,id==1?110:170,id==1?125:180,id==1?145:190);
            gfx_rect(tx-6*s,ty-10*s,12*s,3*s,wr,wg,wb);
            gfx_rect(tx-8*s,ty+3*s,16*s,3*s,65,48,38);
        } else if(id==2 || id==9) { /* laminas duplas */
            float sx=hx+f*7*s, sy=hy-3*s;
            limb(sx,sy,sx+f*18*s,sy-12*s,2.5f*s,210,225,240);
            limb(sx,sy+5*s,sx+f*17*s,sy+15*s,2.5f*s,210,225,240);
            gfx_rect(sx-2*s,sy-1*s,4*s,9*s,wr,wg,wb);
            gfx_rect(sx-2*s,sy+5*s,4*s,9*s,wr,wg,wb);
        } else if(id==3 || id==19) { /* espada colossal / energia */
            limb(hx,hy,tx+ux*12*s,ty+uy*12*s,6*s,150,160,175);
            gfx_rect(tx+ux*9*s-4*s,ty+uy*9*s-4*s,8*s,8*s,wr,wg,wb);
            gfx_rect(tx-3*s,ty-3*s,6*s,6*s,255,225,150);
        } else if(id==4 || id==16) { /* cajado arcano / cristal */
            limb(hx,hy,tx+ux*8*s,ty+uy*8*s,3*s,105,78,52);
            disc(tx+ux*8*s,ty+uy*8*s,6*s,wr,wg,wb);
            gfx_rect(tx+ux*8*s-2*s,ty+uy*8*s-2*s,4*s,4*s,230,245,255);
        } else if(id==5 || id==10 || id==17 || id==18) { /* tridente, lanca ou pique */
            limb(hx,hy,tx+ux*13*s,ty+uy*13*s,3*s,150,125,85);
            limb(tx+ux*8*s,ty+uy*8*s,tx+ux*15*s+f*5*s,ty+uy*15*s,2*s,210,220,230);
            if(id==10){ limb(tx+ux*8*s,ty+uy*8*s,tx+ux*14*s,ty+uy*14*s-7*s,2*s,210,220,230); limb(tx+ux*8*s,ty+uy*8*s,tx+ux*14*s,ty+uy*14*s+7*s,2*s,210,220,230); }
            gfx_rect(hx-3*s,hy-2*s,6*s,5*s,wr,wg,wb);
        } else if(id==6 || id==12) { /* arco ou aro solar */
            gfx_rect(hx+f*5*s,hy-12*s,3*s,25*s,105,75,48);
            limb(hx+f*7*s,hy-12*s,hx+f*18*s,hy,2*s,wr,wg,wb);
            limb(hx+f*18*s,hy,hx+f*7*s,hy+13*s,2*s,wr,wg,wb);
            if(id==6) limb(hx+f*7*s,hy-12*s,hx+f*7*s,hy+13*s,1*s,225,220,190);
            else disc(hx+f*17*s,hy,7*s,wr,wg,wb);
        } else if(id==7 || id==11 || id==15) { /* espada curva, maça ou chakram */
            limb(hx,hy,tx,ty,4*s,120,92,65);
            disc(tx,ty,id==15?9*s:6*s,wr,wg,wb);
            gfx_rect(tx-2*s,ty-2*s,4*s,4*s,245,230,175);
        } else if(id==14) { /* manoplas */
            box(hx-4*s,hy-4*s,10*s,9*s,wr,wg,wb);
            gfx_rect(hx+f*4*s,hy-2*s,7*s,4*s,235,210,160);
        } else { /* laminas de energia */
            limb(hx,hy,tx,ty,3*s,wr,wg,wb);
            gfx_rect(tx-3*s,ty-3*s,6*s,6*s,240,250,255);
        }
    }'''
p.write_text(t[:a]+weapon+t[b:],encoding="utf-8")

# --- Map silhouettes: five genuinely different platform families. ---
p=src/'game.c'
t=p.read_text(encoding="utf-8")
a=t.index("    } else {\n        int v=map_id-4;")
b=t.index("\n    }\n    /* BUG: trocar de arena",a)
mapcode=r'''    } else {
        int v=map_id-4, family=v%5;
        float shift=(float)((v*17)%45)-22.0f;
        if(family==0){ /* ponte longa e torres laterais */
            g->plat[0]=(Platform){90+shift,326,460,24,1};
            g->plat[1]=(Platform){18,255,108,12,0}; g->plat[2]=(Platform){514,255,108,12,0};
            g->plat[3]=(Platform){245+shift,185,150,12,0}; g->plat[4]=(Platform){260+shift,112,120,10,0}; g->num_plat=5;
        } else if(family==1){ /* escadaria alternada */
            g->plat[0]=(Platform){85,328,470,24,1};
            g->plat[1]=(Platform){25,278,118,11,0}; g->plat[2]=(Platform){497,278,118,11,0};
            g->plat[3]=(Platform){155+shift,220,115,11,0}; g->plat[4]=(Platform){370-shift,165,115,11,0}; g->plat[5]=(Platform){255,108,130,10,0}; g->num_plat=6;
        } else if(family==2){ /* ilhas suspensas e centro aberto */
            g->plat[0]=(Platform){135,330,370,22,1};
            g->plat[1]=(Platform){12,245,135,12,0}; g->plat[2]=(Platform){493,245,135,12,0};
            g->plat[3]=(Platform){215+shift,190,92,11,0}; g->plat[4]=(Platform){333-shift,190,92,11,0}; g->num_plat=5;
        } else if(family==3){ /* coluna central e plataformas pequenas */
            g->plat[0]=(Platform){110,330,420,24,1};
            g->plat[1]=(Platform){20,285,88,10,0}; g->plat[2]=(Platform){532,285,88,10,0};
            g->plat[3]=(Platform){265+shift,250,110,12,0}; g->plat[4]=(Platform){70,170,95,10,0}; g->plat[5]=(Platform){475,170,95,10,0}; g->num_plat=6;
        } else { /* arena em zigue-zague */
            g->plat[0]=(Platform){75,330,490,24,1};
            g->plat[1]=(Platform){32,265,150,11,0}; g->plat[2]=(Platform){458,265,150,11,0};
            g->plat[3]=(Platform){205+shift,205,105,10,0}; g->plat[4]=(Platform){330-shift,145,105,10,0}; g->num_plat=5;
        }
    }'''
p.write_text(t[:a]+mapcode+t[b+len("\n    }"):],encoding="utf-8")

# --- Maps: replace repeated skyline templates with distinct architecture per region. ---
p=src/'render.c'
t=p.read_text(encoding="utf-8")
a=t.index("    } else {\n        static const int pal[20][6]")
b=t.index("\n    }\n}\n\nstatic void draw_platforms",a)
bg=r'''    } else {
        static const int pal[20][6]={
          {12,28,58,90,190,245},{58,20,52,230,95,170},{12,48,42,65,210,145},{58,28,12,245,150,55},
          {18,28,68,95,135,250},{48,15,18,245,75,55},{12,45,75,75,205,235},{55,38,12,235,185,65},
          {18,52,28,100,220,95},{55,18,68,195,105,235},{10,42,55,65,220,210},{62,22,32,245,125,105},
          {18,32,62,120,165,245},{48,40,20,225,195,115},{12,55,38,75,225,145},{58,18,28,240,95,80},
          {28,42,78,135,195,255},{72,45,12,255,175,65},{62,15,38,230,65,140},{15,48,75,105,215,250}};
        int v=(map_id-4)%20, family=v%5;
        int r=pal[v][3],gg=pal[v][4],bb=pal[v][5];
        /* silhouettes exclusivas por bioma, com profundidade e marcos reconheciveis */
        if(family==0){ /* cidadelas, muralhas e pontes */
            skyline(420,55,90,v,pal[v][0],pal[v][1],pal[v][2],0);
            for(i=0;i<5;i++){int x=18+i*132,h=110+(i*31+v*13)%95;gfx_rect(x,390-h,28,h,pal[v][0]+15,pal[v][1]+15,pal[v][2]+15);gfx_rect(x-8,390-h-10,44,10,r,gg,bb);}
            gfx_rect(160,210,320,8,r,gg,bb); gfx_rect(190,225,260,5,r,gg,bb);
        } else if(family==1){ /* floresta vertical e raizes */
            for(i=0;i<8;i++){int x=i*88-12,h=120+(i*29+v*7)%130;gfx_rect(x,390-h,18,h,pal[v][0],pal[v][1],pal[v][2]);disc(x+9,390-h,35+(i%3)*8,r,gg,bb);gfx_rect(x+7,390-h+35,5,90, pal[v][0]+15,pal[v][1]+15,pal[v][2]+15);}
            for(i=0;i<12;i++) gfx_rect((i*57+v*13)%640,255+(i*23)%125,5,18,r,gg,bb);
        } else if(family==2){ /* cristais, cavernas e arcos */
            for(i=0;i<9;i++){int x=i*78-10,h=55+(i*37+v*11)%125;gfx_rect(x,390-h,15,h,r,gg,bb);gfx_rect(x+15,390-h+18,10,h-18,pal[v][0]+20,pal[v][1]+20,pal[v][2]+20);gfx_rect(x+4,390-h-12,18,12,235,245,255);}
            disc(320,145,54,r,gg,bb); disc(320,145,38,pal[v][0]+25,pal[v][1]+25,pal[v][2]+25);
        } else if(family==3){ /* picos, vulcoes e muralhas quebradas */
            for(i=0;i<10;i++){int x=i*70-12,h=85+(i*43+v*17)%150;gfx_rect(x,390-h,42,h,pal[v][0],pal[v][1],pal[v][2]);gfx_rect(x+8,390-h-14,26,14,r,gg,bb);}
            for(i=0;i<24;i++){int x=(i*67+anim_t/4)%660;gfx_rect(x,180+(i*31)%190,3,8,r,gg,bb);}
        } else { /* templos, maquinas e portais */
            for(i=0;i<6;i++){int x=35+i*112,h=130+(i*27+v*9)%100;gfx_rect(x,390-h,24,h,pal[v][0]+12,pal[v][1]+12,pal[v][2]+12);gfx_rect(x-10,390-h-12,44,12,r,gg,bb);}
            gfx_rect(210,115,220,8,r,gg,bb); gfx_rect(220,123,10,145,r,gg,bb); gfx_rect(410,123,10,145,r,gg,bb);
            disc(320,165,28,r,gg,bb);
        }
        motes(18+v%16,1+v%5,r,gg,bb,v%2);
    }'''
p.write_text(t[:a]+bg+t[b+len("\n    }"):],encoding="utf-8")

# --- New UI language and grid selection (not a carousel). ---
p=src/'ui.c'
replace_function(p,"static void menu_bg(int t)","static void panel(",
r'''static void menu_bg(int t)
{
    int i;
    render_set_time(t);
    for(i=0;i<28;i++) gfx_rect(0,i*16,WORLD_W,17,8+i,12+i,27+i);
    /* Ruinas de uma arena monumental, com colunas quebradas e brasa no ar. */
    for(i=0;i<8;i++){int x=i*92-18,h=115+(i*37)%105;gfx_rect(x,390-h,17,h,22,27,42);gfx_rect(x+17,390-h+25,7,h-25,38,43,58);gfx_rect(x-5,390-h-9,28,9,92,62,43);}
    gfx_rect(0,383,WORLD_W,65,9,12,20); gfx_rect(0,380,WORLD_W,4,165,83,43);
    gfx_rect(180,74,280,7,100,47,32); gfx_rect(198,81,244,4,220,142,72);
    gfx_rect(205,83,8,230,95,42,35); gfx_rect(427,83,8,230,95,42,35);
    for(i=0;i<34;i++){int x=(i*137+t/3)%650,y=80+(i*71+t/2)%285;gfx_rect(x,y,2+i%3,2+i%3,220,115+(i%4)*20,65);}
    for(i=0;i<16;i++){int x=(i*83+t/5)%640;gfx_rect(x,374-(i*29)%115,3,5,255,165,80);}
}''')
replace_function(p,"static void panel(","static void logo(",
r'''static void panel(float x,float y,float w,float h,int r,int g,int b)
{
    gfx_rect(x-5,y-5,w+10,h+10,5,8,16);
    gfx_rect(x-2,y-2,w+4,h+4,105,65,42);
    gfx_rect(x,y,w,h,16,20,31);
    gfx_rect(x+3,y+3,w-6,3,r,g,b);
    gfx_rect(x+3,y+h-6,w-6,3,55,43,40);
}''')
replace_function(p,"static void logo(","static void list(",
r'''static void logo(float y,int t)
{
    int gl=175+tri(t,60)*2;
    font_text_center(CX+4,y+4,14,"ARENA",5,7,12);
    font_text_center(CX,y,14,"ARENA",255,gl,115);
    gfx_rect(CX-178,y+77,356,4,80,43,31);
    gfx_rect(CX-164,y+77,328,2,235,153,78);
    font_text_center(CX,y+88,6,"CHAMPIONS OF THE RIFT",205,210,220);
}''')
replace_function(p,"static void list(","static void heading(",
r'''static void list(const char *const *items,const int *enabled,int n,int cur,float y0,float step,float scale,int t)
{
    int i;
    for(i=0;i<n;i++){
        float y=y0+i*step; int on=enabled?enabled[i]:1;
        if(i==cur){
            int pulse=tri(t,34);
            gfx_rect(CX-174,y-7,348,27,42+pulse,25,24);
            gfx_rect(CX-174,y-7,5,27,235,145,72);
            gfx_rect(CX-169,y-7,338,2,180,105,58);
            font_text(CX-160,y,scale,">>",255,205,125);
        }
        font_text_center(CX+8,y,scale,items[i],on?238:105,on?232:110,on?220:120);
        if(!on) font_text(CX+150,y+2,2,"EM BREVE",145,110,75);
    }
}''')
replace_function(p,"static void stats_panel(","static void draw_select(",
r'''static void stats_panel(float x,float y,float w,int ch,int owner)
{
    const CharDef *c=&g_chars[ch];
    float v[4]={c->run_speed/5.0f,-c->jump_vel/12.0f,c->attack_damage*c->attack_kb/56.0f,c->weight/1.25f};
    static const char *const labels[4]={"VEL","PULO","FORCA","PESO"};
    int i;
    panel(x,y,w,66,owner?210:85,owner?95:165,owner?75:205);
    render_character(x+8,y+5,0.95f,ch,1,0,0);
    font_text(x+48,y+5,2.5f,c->name,c->r,c->g,c->b);
    for(i=0;i<4;i++){float xx=x+48+i*(w-58)/4.0f;font_text(xx,y+27,1.5f,labels[i],190,195,205);bar(xx,y+43,(w-72)/4.0f,v[i],c->r,c->g,c->b);}
}''')
replace_function(p,"static void draw_select(","static void draw_pause(",
r'''static void draw_select(const App *a)
{
    int i,k,players=(a->mode==MODE_2P&&!a->gallery)?2:1;
    const float x0=8.0f, y0=74.0f, cw=84.0f, ch=82.0f, gx=6.0f, gy=7.0f;
    menu_bg(a->t);
    heading(a->gallery?"ELENCO DE LUTADORES":(players==2?"SELECAO DE COMBATE":"ESCOLHA SEU CAMPEAO"),18);
    if(!a->gallery && a->mode==MODE_1P){
        char buf[32]; strcpy(buf,"CPU: "); strcat(buf,DIFF_ITEMS[a->difficulty-AI_EASY]);
        font_text_center(CX,47,2.5f,buf,205,210,220);
    } else if(a->mode==MODE_TRAIN&&!a->gallery) font_text_center(CX,47,2.5f,"MODO TREINAMENTO",205,210,220);

    /* Grade fixa 7x3: todos os 21 personagens visiveis ao mesmo tempo. */
    for(i=0;i<NUM_CHARS;i++){
        int row=i/7,col=i%7;
        float x=x0+col*(cw+gx),y=y0+row*(ch+gy);
        const CharDef *c=&g_chars[i];
        int pulse=tri(a->t+i*3,32);
        panel(x,y,cw,ch,c->r/2,c->g/2,c->b/2);
        gfx_rect(x+4,y+4,cw-8,3,c->r,c->g,c->b);
        /* Icone leve de silhueta: evita desenhar 21 modelos completos no mesmo frame. */
        gfx_rect(x+34,y+22,16,27,clampi(c->r/2),clampi(c->g/2),clampi(c->b/2));
        gfx_rect(x+35,y+12,14,13,c->r,c->g,c->b);
        gfx_rect(x+32,y+24,5,13,clampi(c->r+25),clampi(c->g+25),clampi(c->b+25));
        gfx_rect(x+47,y+24,5,13,clampi(c->r+25),clampi(c->g+25),clampi(c->b+25));
        if(i!=20){
            if(i%5==0) gfx_rect(x+52,y+18,3,30,205,205,215);
            else if(i%5==1) gfx_rect(x+51,y+18,8,9,180,155,105);
            else if(i%5==2) gfx_rect(x+53,y+17,3,22,215,220,235);
            else if(i%5==3) gfx_rect(x+52,y+18,7,5,235,155,75);
            else gfx_rect(x+53,y+18,5,18,clampi(c->r+35),clampi(c->g+35),clampi(c->b+35));
        }
        font_text_center(x+cw/2,y+58,1.8f,c->name,c->r,c->g,c->b);
        gfx_rect(x+8,y+ch-8,cw-16,2,45+pulse/4,48+pulse/5,58+pulse/6);
    }
    for(k=0;k<players;k++){
        int sel=a->sel[k],row=sel/7,col=sel%7;
        float x=x0+col*(cw+gx),y=y0+row*(ch+gy);
        int r=k?255:245,g=k?90:185,b=k?105:80;
        gfx_rect(x-3,y-3,cw+6,4,r,g,b); gfx_rect(x-3,y+ch-1,cw+6,4,r,g,b);
        gfx_rect(x-3,y-3,4,ch+6,r,g,b); gfx_rect(x+cw-1,y-3,4,ch+6,r,g,b);
        font_text(x+4,y-15,2.5f,k?"P2":"P1",r,g,b);
        if(!a->gallery && a->mode==MODE_2P && a->ready[k])
            font_text_center(x+cw/2,y+ch+1,1.5f,"PRONTO",120,255,145);
    }
    if(players==2){
        stats_panel(12,354,300,a->sel[0],0);
        stats_panel(328,354,300,a->sel[1],1);
    } else {
        const CharDef *c=&g_chars[a->sel[0]];
        stats_panel(12,354,616,a->sel[0],0);
        font_text_center(CX,432,2,a->gallery?"DIREITA/ESQUERDA NAVEGA  |  O VOLTA":"DIREITA/ESQUERDA ESCOLHE  |  X CONFIRMA  |  O VOLTA",190,195,205);
        font_text_center(CX,338,1.5f,c->desc,210,205,185);
    }
    if(players==2) font_text_center(CX,432,2,"P1 E P2: DIREITA/ESQUERDA  |  X CONFIRMA  |  O VOLTA",190,195,205);
}''')

# Version label and footer.
replace_once(p,'font_text_center(WORLD_W - 90, 422, 2, "V0.5.1", 150, 170, 220);','font_text_center(WORLD_W - 90, 422, 2, "V0.5.2", 190, 150, 120);')
replace_once(p,'font_text_center(CX, 110, 3, "ARENA PS2 - VERSAO 0.5.1", 255, 220, 80);','font_text_center(CX, 110, 3, "ARENA PS2 - VERSAO 0.5.2", 255, 220, 80);')

print("Arena 0.5.2 visual overhaul applied: 21 fighters, 24 maps, bespoke weapons, grid selection.")
