#!/usr/bin/env python3
from pathlib import Path
def edit(path, old, new):
 p=Path(path); s=p.read_text()
 if new in s:return
 if old not in s:raise SystemExit("patch context missing: "+path+" :: "+old[:80])
 p.write_text(s.replace(old,new,1))
Path("src/progress.h").write_text("""#ifndef PROGRESS_H
#define PROGRESS_H
#define PROFILE_VERSION 1
typedef struct { unsigned magic,version; int coins; unsigned unlocked_chars,owned_items,equipped_rune,mission_claimed,wins,kos,survival_wins,checksum; } Profile;
void profile_defaults(Profile *p); int profile_load(Profile *p); int profile_save(const Profile *p); unsigned profile_checksum(const Profile *p);
#endif
""")
Path("src/progress.c").write_text(r'''#include <string.h>
#include "progress.h"
#define PROFILE_MAGIC 0x41524E35u
unsigned profile_checksum(const Profile*p){const unsigned*v=(const unsigned*)p;unsigned h=2166136261u,i;for(i=0;i<sizeof(Profile)/sizeof(unsigned)-1;i++){h^=v[i];h*=16777619u;}return h;}
void profile_defaults(Profile*p){memset(p,0,sizeof(*p));p->magic=PROFILE_MAGIC;p->version=PROFILE_VERSION;p->coins=120;p->unlocked_chars=0x003FFFFFu;p->owned_items=1u;p->checksum=profile_checksum(p);}
#if defined(__EE__) || defined(_EE) || defined(__mips__)
#include <fileXio_rpc.h>
#include <fcntl.h>
int profile_load(Profile*p){int fd,n;Profile t;fileXioInit();fd=fileXioOpen("mc0:/ARENA5.DAT",O_RDONLY,0);if(fd<0){profile_defaults(p);return 0;}n=fileXioRead(fd,&t,sizeof(t));fileXioClose(fd);if(n!=(int)sizeof(t)||t.magic!=PROFILE_MAGIC||t.version!=PROFILE_VERSION||t.checksum!=profile_checksum(&t)){profile_defaults(p);return 0;}*p=t;return 1;}
int profile_save(const Profile*p){Profile t=*p;int fd,n;t.magic=PROFILE_MAGIC;t.version=PROFILE_VERSION;t.checksum=profile_checksum(&t);fileXioInit();fd=fileXioOpen("mc0:/ARENA5.DAT",O_WRONLY|O_CREAT|O_TRUNC,0);if(fd<0)return 0;n=fileXioWrite(fd,&t,sizeof(t));fileXioClose(fd);return n==(int)sizeof(t);}
#else
int profile_load(Profile*p){profile_defaults(p);return 0;} int profile_save(const Profile*p){(void)p;return 1;}
#endif
''')
edit("src/app.h",'#include "ai.h"','#include "ai.h"\n#include "progress.h"')
edit("src/app.h",'SC_MATCH, SC_RESULT, SC_CREDITS, SC_MAP_SELECT, SC_OPTIONS','SC_MATCH, SC_RESULT, SC_CREDITS, SC_MAP_SELECT, SC_OPTIONS, SC_SHOP, SC_MISSIONS')
edit("src/app.h",'#define MENU_COUNT 7','#define MENU_COUNT 9')
edit("src/app.h",'    char     toast[40];','    Profile profile;\n    int shop_cur, mission_cur;\n    char     toast[40];')
edit("src/app.c",'"OPCOES", "CREDITOS"','"OPCOES", "LOJA", "MISSOES", "CREDITOS"')
edit("src/app.c",'const int g_menu_enabled[MENU_COUNT] = { 1, 1, 1, 1, 1, 1, 1 };','const int g_menu_enabled[MENU_COUNT] = { 1, 1, 1, 1, 1, 1, 1, 1, 1 };')
edit("src/app.c",'    a->rng = 2463534242u;\n    game_init','    a->rng = 2463534242u;\n    if (!profile_load(&a->profile)) profile_save(&a->profile);\n    game_init')
edit("src/app.c",'            else if (c == 5) goto_scene(a,SC_OPTIONS,0);\n            else goto_scene(a,SC_CREDITS,0);','            else if (c == 5) goto_scene(a,SC_OPTIONS,0);\n            else if (c == 6) { a->shop_cur=0; goto_scene(a,SC_SHOP,0); }\n            else if (c == 7) { a->mission_cur=0; goto_scene(a,SC_MISSIONS,0); }\n            else goto_scene(a,SC_CREDITS,0);')
edit("src/app.c",'static void select_move(int *sel, unsigned pr)\n{\n    if (pr & IN_MENU_LEFT)  *sel = (*sel + NUM_CHARS - 1) % NUM_CHARS;\n    if (pr & IN_MENU_RIGHT) *sel = (*sel + 1) % NUM_CHARS;\n}','static void select_move(App *a, int *sel, unsigned pr)\n{\n    int dir=(pr&IN_MENU_LEFT)?-1:((pr&IN_MENU_RIGHT)?1:0),n;\n    if(!dir)return;\n    for(n=0;n<NUM_CHARS;n++){*sel=(*sel+NUM_CHARS+dir)%NUM_CHARS;if(a->profile.unlocked_chars&(1u<<*sel))break;}\n}')
edit("src/app.c",'select_move(&a->sel[0], nav);','select_move(a,&a->sel[0], nav);')
edit("src/app.c",'select_move(&a->sel[i], a->pr[i]);','select_move(a,&a->sel[i], a->pr[i]);')
edit("src/app.c",'    case SC_MATCH:\n        update_match(a);','''    case SC_SHOP: {
        static const int costs[7]={180,220,260,300,340,380,420};int id=22+a->shop_cur;
        if(nav&BACK){to_main_menu(a);break;}
        if(nav&(IN_MENU_LEFT|IN_MENU_UP))a->shop_cur=(a->shop_cur+6)%7;
        if(nav&(IN_MENU_RIGHT|IN_MENU_DOWN))a->shop_cur=(a->shop_cur+1)%7;
        if(nav&CONFIRM){unsigned bit=1u<<id;if(a->profile.unlocked_chars&bit)set_toast(a,"PERSONAGEM JA LIBERADO");else if(a->profile.coins<costs[a->shop_cur])set_toast(a,"MOEDAS INSUFICIENTES");else{a->profile.coins-=costs[a->shop_cur];a->profile.unlocked_chars|=bit;profile_save(&a->profile);set_toast(a,"PERSONAGEM DESBLOQUEADO!");}}
        break;
    }
    case SC_MISSIONS: {
        static const int rewards[3]={100,180,300};unsigned done[3]={a->profile.wins>=3,a->profile.kos>=10,a->profile.survival_wins>=1};
        if(nav&BACK){to_main_menu(a);break;}
        if(nav&(IN_MENU_UP|IN_MENU_LEFT))a->mission_cur=(a->mission_cur+2)%3;
        if(nav&(IN_MENU_DOWN|IN_MENU_RIGHT))a->mission_cur=(a->mission_cur+1)%3;
        if(nav&CONFIRM){unsigned bit=1u<<a->mission_cur;if(a->profile.mission_claimed&bit)set_toast(a,"RECOMPENSA JA RESGATADA");else if(!done[a->mission_cur])set_toast(a,"MISSAO AINDA NAO CONCLUIDA");else{a->profile.mission_claimed|=bit;a->profile.coins+=rewards[a->mission_cur];profile_save(&a->profile);set_toast(a,"RECOMPENSA RECEBIDA!");}}
        break;
    }
    case SC_MATCH:
        update_match(a);''')
edit("src/app.c",'                goto_scene(a, SC_RESULT, 0);\n                if (a->mode == MODE_2P)','''                goto_scene(a, SC_RESULT, 0);
                if(a->game.winner==0&&(a->mode==MODE_1P||a->mode==MODE_SURVIVAL||a->mode==MODE_TOURNAMENT)){a->profile.wins++;a->profile.coins+=35+a->game.p[0].kos*8;if(a->mode==MODE_SURVIVAL)a->profile.survival_wins++;}
                a->profile.kos+=(unsigned)a->game.p[0].kos;profile_save(&a->profile);
                if (a->mode == MODE_2P)''')
edit("src/ui.c",'"V0.5.4"','"V0.5.6"')
edit("src/ui.c",'"ARENA PS2 - VERSAO 0.5.4"','"ARENA PS2 - VERSAO 0.5.6"')
ui=r'''
static void draw_shop(const App*a){
 static const char*names[7]={"AQUILA","MAGNUS","SEREIA","KAIROS","PYRA","UMBRA","ATLAS"};static const int costs[7]={180,220,260,300,340,380,420};char b[40],n[16];int i;
 menu_bg(a->t);heading("LOJA DE CAMPEOES",24);strcpy(b,"MOEDAS: ");font_int(a->profile.coins,n);strcat(b,n);font_text_center(CX,58,3,b,255,220,80);
 for(i=0;i<7;i++){int id=22+i,owned=(a->profile.unlocked_chars&(1u<<id))!=0;float y=94+i*43;panel(82,y,476,34,i==a->shop_cur?230:80,i==a->shop_cur?155:105,i==a->shop_cur?65:145);font_text(100,y+9,2.5f,names[i],owned?120:245,owned?255:225,owned?150:190);if(owned)font_text(420,y+9,2.5f,"LIBERADO",120,255,150);else{strcpy(b,"PRECO ");font_int(costs[i],b+strlen(b));font_text(420,y+9,2.5f,b,255,220,120);}}
 font_text_center(CX,412,2,"ESQUERDA/DIREITA ESCOLHE  X COMPRA  O VOLTA",220,225,255);if(a->toast_t>0)font_text_center(CX,432,2,a->toast,255,230,140);
}
static void draw_missions(const App*a){
 static const char*names[3]={"VENCER 3 PARTIDAS","CONSEGUIR 10 KOs","VENCER SOBREVIVENCIA"};static const int rewards[3]={100,180,300};unsigned prog[3]={a->profile.wins,a->profile.kos,a->profile.survival_wins},target[3]={3,10,1};int i;char b[40],n[16];
 menu_bg(a->t);heading("MISSOES E RECOMPENSAS",34);
 for(i=0;i<3;i++){int done=prog[i]>=target[i],claimed=(a->profile.mission_claimed&(1u<<i))!=0;float y=112+i*88;panel(66,y,508,68,i==a->mission_cur?230:80,i==a->mission_cur?155:105,i==a->mission_cur?65:145);font_text(86,y+12,3,names[i],255,235,195);strcpy(b,"PROGRESSO ");font_int((int)prog[i],n);strcat(b,n);strcat(b,"/");font_int((int)target[i],n);strcat(b,n);font_text(88,y+39,2,b,190,210,235);strcpy(b,"RECOMPENSA ");font_int(rewards[i],n);strcat(b,n);strcat(b," MOEDAS");font_text(350,y+39,2,b,255,220,100);font_text(490,y+12,2.2f,claimed?"RESGATADA":(done?"CONCLUIDA":"EM ANDAMENTO"),claimed?120:(done?120:180),claimed?255:(done?255:190),claimed?150:(done?150:210));}
 strcpy(b,"SALDO: ");font_int(a->profile.coins,n);strcat(b,n);font_text_center(CX,390,3,b,255,220,80);font_text_center(CX,424,2,"X RESGATA RECOMPENSA  O VOLTA",220,225,255);if(a->toast_t>0)font_text_center(CX,440,1.8f,a->toast,255,230,140);
}
'''
edit("src/ui.c",'void app_render(const App *a)\n{',ui+'\nvoid app_render(const App *a)\n{')
edit("src/ui.c",'    case SC_OPTIONS:    draw_options(a); break;','    case SC_OPTIONS:    draw_options(a); break;\n    case SC_SHOP:       draw_shop(a); break;\n    case SC_MISSIONS:   draw_missions(a); break;')
edit("Makefile",'src/gfx_ps2.o src/pad_ps2.o','src/gfx_ps2.o src/pad_ps2.o src/progress.o')
edit("Makefile",'EE_LIBS = -lgskit -ldmakit -lpad -lm','EE_LIBS = -lgskit -ldmakit -lpad -lfileXio -lm')
edit("scripts/test_host.sh",'src/app.c src/ui.c src/audio_null.c','src/app.c src/ui.c src/audio_null.c src/progress.c')
with open("scripts/test_host.sh","a") as f:f.write('\necho "=== Arena 0.5.6: loja, missoes e perfil ==="\ngcc $FLAGS -Isrc -o build/test_v056 tests/test_v056.c tests/gfx_null.c src/game.c src/ai.c src/render.c src/font.c src/app.c src/ui.c src/audio_null.c src/progress.c -lm\n./build/test_v056\n')
Path("tests/test_v056.c").write_text("""#include <stdio.h>\n#include \\"app.h\\"\n#include \\"progress.h\\"\nstatic int fails;\n#define CHECK(x,m) do{if(!(x)){printf(\\"FAIL: %s\\\\n\\",m);fails++;}else printf(\\"OK: %s\\\\n\\",m);}while(0)\nstatic void tap(App*a,unsigned b){unsigned p[2]={b,0};app_update(a,p);p[0]=0;app_update(a,p);}\nint main(void){App a;Profile p;profile_defaults(&p);CHECK(p.coins==120&&(p.unlocked_chars&0x003fffffu)==0x003fffffu,\\"perfil inicial e elenco base\\");CHECK(profile_checksum(&p)!=0,\\"checksum calculado\\");app_init(&a);a.scene=SC_SHOP;a.profile.coins=500;a.shop_cur=0;tap(&a,IN_JUMP);CHECK((a.profile.unlocked_chars&(1u<<22))&&a.profile.coins==320,\\"compra desbloqueia Aquila e debita saldo\\");a.scene=SC_SHOP;a.shop_cur=0;tap(&a,IN_JUMP);CHECK(a.profile.coins==320,\\"bloqueia compra duplicada\\");a.scene=SC_MISSIONS;a.profile.wins=3;a.mission_cur=0;tap(&a,IN_JUMP);CHECK((a.profile.mission_claimed&1u)&&a.profile.coins==420,\\"missao entrega recompensa\\");a.scene=SC_MISSIONS;tap(&a,IN_JUMP);CHECK(a.profile.coins==420,\\"recompensa nao duplica\\");printf(\\"v0.5.6: %d falhas\\\\n\\",fails);return fails?1:0;}\n""")
Path("docs").mkdir(exist_ok=True)
Path("docs/ARENA_0.5.6.md").write_text("Arena PS2 0.5.6: 29 personagens; sete novos desbloqueaveis na Loja; moedas por vitorias e KOs; missoes de 3 vitorias (100 moedas), 10 KOs (180) e vitoria na Sobrevivencia (300); recompensas resgataveis uma vez; perfil versionado e com checksum salvo no Memory Card porta 1 em mc0:/ARENA5.DAT. Controles: setas navegam, X compra/resgata, O volta. Testes: sh scripts/test_host.sh. Compilar: make SOUND=0 e make SOUND=1.")

# Adapt legacy app tests to the two additional menu entries and scenes.
edit("tests/test_app.c",'tap0(&a,IN_MENU_DOWN); tap0(&a,IN_JUMP); CHECK(a.scene==SC_CREDITS,"creditos")','tap0(&a,IN_MENU_DOWN); tap0(&a,IN_MENU_DOWN); tap0(&a,IN_MENU_DOWN); tap0(&a,IN_JUMP); CHECK(a.scene==SC_CREDITS,"creditos")')
edit("tests/test_app.c",'maxc = 0, seen[8] = {0};','maxc = 0, seen[16] = {0};')
edit("tests/test_app.c",'a.scene > SC_OPTIONS','a.scene > SC_MISSIONS')
edit("tests/test_app.c",'a.cur > 6','a.cur > 8')

# The character gallery and regular single-player selection both use the lock-aware selector.
edit("src/app.c",'select_move(&a->sel[0], nav);','select_move(a,&a->sel[0], nav);')

p=Path("src/app.c"); s=p.read_text(); s=s.replace("select_move(&a->sel[0], nav);","select_move(a,&a->sel[0], nav);"); p.write_text(s)

edit("src/ui.c",'list(g_menu_items, g_menu_enabled, MENU_COUNT, a->cur, 152, 36, 3, a->t);','list(g_menu_items, g_menu_enabled, MENU_COUNT, a->cur, 132, 31, 2.7f, a->t);')

p=Path("tests/test_v056.c"); s=p.read_text().replace(chr(92)+chr(34),chr(34)); p.write_text(s)

# PS2SDK newlib explicitly requires POSIX calls rather than direct fileXio RPC.
Path("src/progress.c").write_text(r'''#include <string.h>
#include "progress.h"
#define PROFILE_MAGIC 0x41524E35u
unsigned profile_checksum(const Profile*p){const unsigned*v=(const unsigned*)p;unsigned h=2166136261u,i;for(i=0;i<sizeof(Profile)/sizeof(unsigned)-1;i++){h^=v[i];h*=16777619u;}return h;}
void profile_defaults(Profile*p){memset(p,0,sizeof(*p));p->magic=PROFILE_MAGIC;p->version=PROFILE_VERSION;p->coins=120;p->unlocked_chars=0x003FFFFFu;p->owned_items=1u;p->checksum=profile_checksum(p);}
#ifdef __mips__
#include <fcntl.h>
#include <unistd.h>
int profile_load(Profile*p){int fd,n;Profile t;fd=open("mc0:/ARENA5.DAT",O_RDONLY);if(fd<0){profile_defaults(p);return 0;}n=(int)read(fd,&t,sizeof(t));close(fd);if(n!=(int)sizeof(t)||t.magic!=PROFILE_MAGIC||t.version!=PROFILE_VERSION||t.checksum!=profile_checksum(&t)){profile_defaults(p);return 0;}*p=t;return 1;}
int profile_save(const Profile*p){Profile t=*p;int fd,n;t.magic=PROFILE_MAGIC;t.version=PROFILE_VERSION;t.checksum=profile_checksum(&t);fd=open("mc0:/ARENA5.DAT",O_WRONLY|O_CREAT|O_TRUNC,0666);if(fd<0)return 0;n=(int)write(fd,&t,sizeof(t));close(fd);return n==(int)sizeof(t);}
#else
int profile_load(Profile*p){profile_defaults(p);return 0;}int profile_save(const Profile*p){(void)p;return 1;}
#endif
''')
edit("Makefile",'EE_LIBS = -lgskit -ldmakit -lpad -lfileXio -lm','EE_LIBS = -lgskit -ldmakit -lpad -lm')
