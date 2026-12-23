# Arena PS2 — versão 0.3.4
## Sound Update & Graphic Update

### Áudio
- Áudio PS2 habilitado na compilação com `SOUND=1`.
- Música original sintetizada para o menu e para as partidas.
- Efeitos de movimento, golpes, especiais e transformação.
- Controles independentes de volume da música e dos efeitos, de 0% a 100%.

### Gráficos e animações
- Nova primitiva de linha para desenhar membros articulados e efeitos.
- Animação de braços, cotovelos, pernas e joelhos durante os golpes.
- Efeitos visuais diferentes para os especiais ofensivos dos lutadores.
- Aura e aumento de escala durante a transformação de Berserk.

### Berserk
- Novo personagem de teste.
- L1 ativa a transformação por 10 segundos.
- Durante a transformação: dano e força de empurrão aumentam 30%; o empurrão recebido aumenta 20%, criando uma troca de força por vulnerabilidade.
- L2 ativa a guarda titânica.

### Menus
- Seleção dos 12 personagens em grade de 4 colunas por 3 linhas.
- Seleção das 10 arenas em grade de 2 colunas por 5 linhas.
- Navegação das grades pelo direcional.
- Painel de atributos e descrições dos poderes L1/L2 do personagem selecionado.

### Verificação
- 272 verificações de host passaram.
- Compilação PS2DEV concluída com áudio habilitado.
- ELF gerado: `ARENA_PS2_0.3.4_SOUND_GRAPHIC.ELF`.

**Nota:** a compilação e os testes automatizados passaram. A reprodução de áudio e o desempenho gráfico ainda precisam ser confirmados no console físico.
