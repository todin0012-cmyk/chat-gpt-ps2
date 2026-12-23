#!/usr/bin/env python3
"""Arena PS2 0.4.1 graphics-only character renderer upgrade.
Only src/render.c is changed; game logic and all audio sources remain byte-for-byte intact.
"""
from pathlib import Path
import sys

path = Path(sys.argv[1])
src = path.read_text(encoding="utf-8")
start = src.index("static void draw_fighter(")
end = src.index("\nvoid render_character(", start)

replacement = r'''static void draw_fighter(float x, float y, float s, int id, int facing, int pal, int flash, int armed, Pose po)
{
    const CharDef *c;
    int r,g,b,k;
    float f = facing, cx, bob, phase, hx, hy, ang, sc;
    float legSwing[2], kneeX[2], kneeY, footX[2], footY[2];
    if (id < 0 || id >= NUM_CHARS) id = 0;
    c = &g_chars[id]; r = c->r; g = c->g; b = c->b;
    if (pal) { int t = r; r = g; g = b; b = t; }
    if (flash) r = g = b = 255;
    cx = x + 14*s;
    bob = sinf(anim_t*0.09f)*1.0f*s*(1.0f-po.run);
    phase = anim_t*0.32f;

    /* Silhueta e cachecol: camadas escuras primeiro, detalhes depois. */
    for (k = 4; k >= 1; k--) {
        float wave = sinf(anim_t*0.18f+k*0.8f)*2.0f;
        gfx_rect(cx-f*(7+k*4)*s-2*s, y+(18+wave)*s+bob,
                 (5+k)*s, (5-k*0.45f)*s,
                 clampi(r/2+18), clampi(g/2+8), clampi(b/2+12));
    }
    for (k = 1; k <= 3; k++) {
        float wave = sinf(anim_t*0.18f+k*0.8f)*2.0f;
        gfx_rect(cx-f*(7+k*4)*s-1*s, y+(18+wave)*s+bob,
                 (4+k)*s, (3-k*0.35f)*s,
                 clampi(r+38), clampi(g-12), clampi(b-8));
    }

    /* Pernas com coxa, joelho, canela, joelheira e botas. */
    for (k = 0; k < 2; k++) {
        float side = k ? 4.5f : -4.5f;
        float sw = sinf(phase+k*3.14159f)*po.run;
        legSwing[k] = sw;
        kneeX[k] = cx + (side*0.82f+sw*4.2f+f*po.air*3.0f)*s;
        kneeY = y+(36-po.air*3.0f)*s+bob;
        footX[k] = cx+(side+sw*8.0f+f*po.air*5.0f)*s;
        footY[k] = y+(43-(sw>0?sw*4.0f:0)-po.air*(k?8.0f:5.0f))*s;
        limb(cx+side*0.55f*s,y+28*s+bob,kneeX[k],kneeY,6*s,42,43,67);
        limb(kneeX[k],kneeY,footX[k],footY,4.5f*s,55,57,82);
        box(kneeX[k]-2.5f*s,kneeY-2*s,5*s,4*s,
            clampi(r/2+35),clampi(g/2+30),clampi(b/2+35));
        box(footX[k]-4*s+f*s,footY-2*s,9*s,5*s,65,43,38);
        gfx_rect(footX[k]-3*s+f*s,footY-2*s,6*s,1.5f*s,150,112,78);
    }

    /* Braco traseiro, ombro e cotovelo visiveis atras do tronco. */
    limb(cx-f*7*s,y+19*s+bob,cx-f*11*s,y+28*s+bob,5*s,
         clampi(r*2/3),clampi(g*2/3),clampi(b*2/3));
    box(cx-f*12*s-2*s,y+25*s+bob,6*s,6*s,75,53,47);

    /* Tronco em tres camadas: sombra, tunica/armadura e placas. */
    box(cx-9*s,y+16*s+bob,18*s,16*s,20,17,30);
    box(cx-8*s,y+16*s+bob,16*s,14*s,r,g,b);
    gfx_rect(cx-6*s,y+18*s+bob,12*s,2*s,
             clampi(r+48),clampi(g+48),clampi(b+48));
    gfx_rect(cx-7*s,y+22*s+bob,14*s,5*s,
             clampi(r*3/4),clampi(g*3/4),clampi(b*3/4));
    gfx_rect(cx-2*s,y+17*s+bob,4*s,12*s,
             clampi(r+30),clampi(g+30),clampi(b+30));
    /* gola, ombreiras e cinto */
    gfx_rect(cx-4*s,y+14*s+bob,8*s,4*s,42,35,43);
    box(cx-10*s,y+17*s+bob,5*s,6*s,
        clampi(r+22),clampi(g+22),clampi(b+22));
    box(cx+5*s,y+17*s+bob,5*s,6*s,
        clampi(r+22),clampi(g+22),clampi(b+22));
    gfx_rect(cx-8*s,y+28*s+bob,16*s,3*s,49,35,34);
    gfx_rect(cx-2*s,y+27*s+bob,4*s,5*s,238,190,82);
    gfx_rect(cx-1*s,y+28*s+bob,2*s,3*s,255,232,150);

    /* Pescoco, orelha e cabeca com sombra lateral e rosto. */
    gfx_rect(cx-3*s,y+11*s+bob,6*s,7*s,174,119,99);
    box(cx-8*s+f*s,y+1*s+bob,16*s,14*s,22,18,26);
    box(cx-7*s+f*s,y+2*s+bob,14*s,12*s,230,181,145);
    gfx_rect(cx-7*s+f*s,y+11*s+bob,14*s,3*s,190,132,111);
    gfx_rect(cx+f*3*s,y+6*s+bob,4*s,2*s,255,225,192);
    gfx_rect(cx+f*4*s,y+7*s+bob,2*s,3*s,22,25,38);
    gfx_rect(cx-f*6*s,y+7*s+bob,2*s,4*s,190,128,108);
    /* Cabelo/capacete individual por personagem. */
    if (id == 0) {
        box(cx-9*s,y-3*s+bob,18*s,6*s,25,93,205);
        gfx_rect(cx-7*s,y-5*s+bob,11*s,3*s,48,145,245);
        gfx_rect(cx-8*s,y+2*s+bob,16*s,2*s,125,205,255);
        gfx_rect(cx-f*8*s,y+1*s+bob,4*s,9*s,30,100,205);
    } else if (id == 1) {
        box(cx-9*s,y-2*s+bob,18*s,7*s,91,82,77);
        box(cx-11*s,y-5*s+bob,5*s,9*s,205,186,137);
        box(cx+6*s,y-5*s+bob,5*s,9*s,205,186,137);
        gfx_rect(cx-7*s,y+1*s+bob,14*s,2*s,145,132,111);
    } else if (id == 2) {
        box(cx-9*s,y-3*s+bob,18*s,7*s,220,91,166);
        box(cx-f*12*s,y+1*s+bob,5*s,13*s,230,105,180);
        gfx_rect(cx+f*2*s,y-6*s+bob,8*s,4*s,90,205,130);
    } else if (id == 3) {
        box(cx-9*s,y-2*s+bob,18*s,6*s,164,43,24);
        for (k=0;k<3;k++) {
            float h=7+sinf(anim_t*0.3f+k*2)*3;
            gfx_rect(cx+(-8+k*6)*s,y-(2+h)*s+bob,5*s,h*s,
                     255,clampi(112+k*42),24);
        }
    } else {
        box(cx-9*s,y-4*s+bob,18*s,8*s,67,48,137);
        box(cx-f*11*s-2*s,y+1*s+bob,6*s,15*s,49,35,105);
        gfx_rect(cx+f*3*s,y+6*s+bob,5*s,3*s,184,145,255);
    }

    /* Braco dianteiro articulado: ombro -> cotovelo -> punho acompanha o golpe. */
    ang = po.swing < 0 ? 0.75f+sinf(phase+3.14159f)*po.run*0.45f
                       : -2.15f+po.swing*3.35f;
    hx = cx+f*(5.0f+cosf(ang)*10.0f)*s;
    hy = y+(21.0f+sinf(ang)*10.0f)*s+bob;
    limb(cx+f*6*s,y+19*s+bob,cx+f*9*s,y+25*s+bob,5*s,r*2/3,g*2/3,b*2/3);
    limb(cx+f*9*s,y+25*s+bob,hx,hy,4.5f*s,r,g,b);
    box(hx-3.5f*s,hy-3*s,7*s,6*s,222,170,135);
    gfx_rect(hx+f*s,hy-2*s,2*s,3*s,255,220,180);

    /* Armas com guarda, punho e fio iluminado. */
    if (armed) {
        float wa = po.swing < 0 ? -1.12f : ang;
        float ux=f*cosf(wa), uy=sinf(wa);
        float tipx=hx+ux*(id==1||id==3?19.0f:24.0f)*s;
        float tipy=hy+uy*(id==1||id==3?19.0f:24.0f)*s;
        limb(hx,hy,tipx,tipy,4*s,170,184,202);
        gfx_rect(tipx-1.0f*s,tipy-1.0f*s,2*s,2*s,245,250,255);
        gfx_rect(hx-4*s,hy-1*s,8*s,2*s,205,155,82);
        if (id==1||id==3) {
            box(tipx-6*s,tipy-6*s,12*s,12*s,
                id==3?245:145,id==3?112:132,id==3?35:118);
            gfx_rect(tipx-3*s,tipy-3*s,6*s,2*s,255,220,140);
        }
    }
}'''
src = src[:start] + replacement + src[end:]
path.write_text(src, encoding="utf-8")
print("patched", path, "bytes", len(src))
