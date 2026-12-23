# Arena PS2 0.6.0 — escopo de implementação

Base de trabalho: Arena 0.5.4 (commit f282f25ebcaf753fc09a3a55c45d5c91880b74f9).
Esta especificação não declara os recursos como implementados; cada etapa só será considerada pronta após testes host e compilação PS2SDK.

## Três edições
- Normal com som: progressão, missões e desbloqueios.
- Normal sem som: mesmas regras e dados de progressão, áudio desativado.
- Capitão: edição separada com elenco, itens, cosméticos e conteúdo desbloqueados.

## Personagens e transformações
- Aumentar a escala visual e as caixas de colisão dos corpos transformados de forma proporcional e limitada.
- Criar sete personagens transformistas novos, cada qual com identidade visual, proporções e articulações próprias.
- Articulações devem ter silhuetas intencionais e curvas/segmentos diferenciados (ombros, cotovelos, quadris, joelhos, mãos/pés), sem simplesmente escalar o sprite base.
- Preservar armas equipadas e ataques próprios durante as transformações.
- Menu e HUD devem suportar o elenco expandido sem ultrapassar o orçamento de desenho do PS2.

## Progressão e missões
- Nova tela/opção Missões, com lista, objetivos, progresso e recompensas.
- Concluir missões concede moedas e desbloqueia personagens conforme requisitos.
- Persistir progresso e desbloqueios no Memory Card; validar ausência de save e dados inválidos.
- Capitão inicia com tudo desbloqueado; a edição normal inicia com elenco-base e desbloqueia o restante.

## Modo história de plataforma
- Novo modo História separado das lutas de arena.
- Fases de plataforma com câmera, gravidade, colisão, checkpoints e saída de fase.
- Inimigos, encontros com personagens e chefes com padrões de ataque e barra de vida.
- Objetivos de fase conectados ao quadro de missões; recompensas em moedas e desbloqueios.
- Não reutilizar o loop de luta 1v1 como se fosse plataforma: implementar um loop de fase próprio.

## Loja e personalização
- Loja com cosméticos para todos os personagens e visuais de armas.
- Editor de personagem para cores/paletas e itens cosméticos permitidos.
- Compras com moedas do jogo; validar saldo e salvar compras no Memory Card.
- Separar aparência de atributos para não criar vantagens competitivas pagas.

## Mapas e combate
- Dois suprimentos por mapa, com novo formato visual e regra clara de coleta/respawn.
- Mapas com paletas, fundos e composições distintas.
- Plataformas móveis com movimento determinístico e colisão segura.
- Nova seleção de mapas.
- Batalhas em equipe: 1x3, 2x2, 3x3 e 3x1; equipes definidas antes da partida, com regras de vitória e HUD por equipe.

## Edições/builds e critérios de aceite
- Gerar três ELFs: COM_SOM, SEM_SOM e CAPITAO.
- CAPITAO deve usar o mesmo conteúdo e balanceamento, mas com progressão totalmente desbloqueada.
- Host tests para missões, recompensas, persistência, loja, equipes, plataformas móveis, história e transformações.
- Compilar os três ELFs com PS2SDK; validar tipo MIPS ELF e tamanhos não vazios.
- Testar regressão de 0.5.4 e monitorar custo de desenho/VRAM; não declarar teste em console físico sem teste real.
- Manter 0.5.4 intacta como versão de segurança.
