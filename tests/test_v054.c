#include <stdio.h>
#include "game.h"
#define CHECK(x,m) do { if(!(x)){ printf("FAIL: %s\n",m); return 1; } } while(0)
int main(void){
    Game g; unsigned in[MAX_PLAYERS]={0,0,0,0}; Rect hb;
    CHECK(NUM_CHARS==22,"22 fighters registered");
    CHECK(g_weapon_pairs[12][0]==WEAPON_BOW && g_weapon_pairs[12][1]==WEAPON_BLASTER,"Solara has bow and blaster");
    CHECK(g_weapon_pairs[10][1]==WEAPON_GUN,"Raika has machine gun");
    { int i; for(i=0;i<NUM_CHARS;i++) CHECK(g_weapon_pairs[i][0]>WEAPON_NONE && g_weapon_pairs[i][0]<WEAPON_COUNT && g_weapon_pairs[i][1]>WEAPON_NONE && g_weapon_pairs[i][1]<WEAPON_COUNT && g_weapon_pairs[i][0]!=g_weapon_pairs[i][1],"every fighter has two distinct valid weapons"); }
    game_init(&g,2);
    CHECK(g.p[0].weapon_held==0 && g.p[1].weapon_held==0,"all fighters spawn unarmed");
    CHECK(g.pickup_active==1 && g.pickup_slot==0,"one supply crate appears at match start");
    game_set_char(&g,0,12);
    g.pickup_active=1; g.pickup_timer=0; g.pickup_x=220; g.pickup_y=276; g.pickup_vy=0;
    g.p[0].x=220; g.p[0].y=276; g.p[0].vx=g.p[0].vy=0; g.p[0].on_ground=1; g.p[0].prev_in=0;
    game_update(&g,in);
    CHECK(g.p[0].weapon_held==1 && g.p[0].weapon_type==WEAPON_BOW,"supply crate gives character's first signature weapon");
    CHECK(g.pickup_active==0,"collected crate disappears");
    in[0]=IN_R1; game_update(&g,in);
    CHECK(g.p[0].weapon_slot==1 && g.p[0].weapon_type==WEAPON_BLASTER,"R1 switches to character's second weapon");
    in[0]=0; game_update(&g,in);
    in[0]=IN_R1; game_update(&g,in);
    CHECK(g.p[0].weapon_slot==0 && g.p[0].weapon_type==WEAPON_BOW,"R1 switches back to bow");
    in[0]=0; game_update(&g,in); in[0]=IN_ATTACK; game_update(&g,in);
    CHECK(g.p[0].weapon_active==1,"bow attack launches a projectile");
    CHECK(!game_hitbox(&g,0,&hb),"bow does not create a sword-like melee hitbox");
    g.p[0].x=220; g.p[0].y=276; g.p[1].x=250; g.p[1].y=276; g.p[1].invuln=0;
    { float before=g.p[1].damage; in[0]=0; game_update(&g,in); CHECK(g.p[1].damage>before,"bow projectile damages the opponent at range"); }
    /* Machine-gun class fires repeatedly while the attack button remains held. */
    game_init(&g,2); game_set_char(&g,0,10); g.p[0].weapon_held=1; g.p[0].weapon_slot=1;
    g.p[0].weapon_type=WEAPON_GUN; g.p[0].x=100; g.p[1].x=590; g.p[1].y=250;
    g.p[0].y=250; g.p[0].prev_in=0; in[0]=IN_ATTACK;
    { int i; for(i=0;i<20;i++) game_update(&g,in); }
    CHECK(g.p[0].weapon_active==1,"machine gun repeats shots while attack is held");
    in[0]=0;
    /* A KO creates a replacement capsule, but simultaneous KOs cannot duplicate it. */
    g.pickup_active=0; g.p[0].x=-200; g.p[0].y=300; g.p[0].vx=0; g.p[0].vy=0;
    g.p[1].x=900; g.p[1].y=300; g.p[1].vx=0; g.p[1].vy=0;
    in[0]=in[1]=0; game_update(&g,in);
    CHECK(g.pickup_active==1,"KO drops a new supply crate");
    CHECK(g.pickup_timer>0,"dropped crate has a short fall delay");
    CHECK(g.pickup_slot==1,"next crate alternates to the second signature weapon");
    /* Bezerk keeps an acquired gauntlet/hammer through his Titan awakening. */
    game_init(&g,2); game_set_char(&g,0,20); g.pickup_active=1; g.pickup_timer=0; g.pickup_x=220; g.pickup_y=276;
    g.p[0].x=220; g.p[0].y=276; g.p[0].prev_in=0; game_update(&g,in);
    CHECK(g.p[0].weapon_held==1,"Bezerk can collect a weapon");
    g.p[0].damage=20.0f; g.p[0].prev_in=0; in[0]=IN_L1; game_update(&g,in);
    CHECK(g.p[0].bezerk_form==1 && g.p[0].weapon_held==1,"Titan transformation preserves equipped weapon");
    in[0]=0;
    /* Lycan is a distinct automatic transformation at 35 damage. */
    game_init(&g,2); game_set_char(&g,0,21); g.p[0].damage=35.0f; g.p[0].prev_in=0;
    game_update(&g,in);
    CHECK(g.p[0].lycan_form==1,"Luphor transforms into werewolf at 35 damage");
    /* Three-minute clock ends a stock match and awards the current KO leader. */
    game_init(&g,2); game_set_stocks(&g,3); g.p[0].kos=2; g.p[1].kos=1; g.match_time_frames=1;
    game_update(&g,in);
    CHECK(g.over==1 && g.winner==0,"match clock ends game and awards KO leader");
    printf("Arena 0.5.4 tests: 20+ checks, 0 failures\n"); return 0;
}
