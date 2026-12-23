#include <stdio.h>
#include "game.h"

#define CHECK(x,m) do { if(!(x)){ printf("FAIL: %s\n",m); return 1; } } while(0)

int main(void)
{
    Game g;
    unsigned in[MAX_PLAYERS]={0,0,0,0};
    game_init(&g,2);
    game_set_char(&g,0,20);
    CHECK(g.p[0].char_id==20,"Bezerk selecionavel");
    CHECK(g.p[0].weapon_held==0 && g.p[0].weapon_active==0,"Bezerk nao possui arma");
    CHECK(g_chars[20].attack_damage<g_chars[0].attack_damage,"forma humana com dano baixo");
    CHECK(g_chars[20].run_speed<g_chars[0].run_speed,"forma humana lenta");
    in[0]=IN_R1; game_update(&g,in);
    CHECK(g.p[0].weapon_active==0 && g.p[0].weapon_held==0,"R1 nao arremessa arma");
    in[0]=0; game_update(&g,in);
    g.p[0].damage=49.9f; g.p[0].prev_in=0; g.p[0].special_cd=0; g.p[0].attack_timer=0;
    in[0]=IN_L1; game_update(&g,in);
    CHECK(g.p[0].bezerk_form==0,"nao transforma antes de 50 por cento");
    in[0]=0; game_update(&g,in);
    g.p[0].damage=50.0f; g.p[0].prev_in=0; g.p[0].special_cd=0; g.p[0].attack_timer=0;
    in[0]=IN_L1; game_update(&g,in);
    CHECK(g.p[0].bezerk_form==1,"transforma aos 50 por cento com L1");
    CHECK(g.p[0].bezerk_flash>0,"efeito de transformacao ativo");
    CHECK(g.p[0].weapon_held==0 && g.p[0].weapon_active==0,"continua sem arma na forma titã");
    in[0]=0; game_update(&g,in);
    g.p[0].special_cd=0; g.p[0].attack_timer=0; g.p[0].prev_in=0;
    in[0]=IN_L2; game_update(&g,in);
    CHECK(g.p[0].special==2 && g.p[0].attack_timer>0,"skill de impacto do titã ativa");
    printf("Arena 0.5.1 Bezerk tests: 9 checks, 0 failures\n");
    return 0;
}
