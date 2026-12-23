# Arena PS2 0.4.2 — integração de conteúdo e gráficos

Esta compilação combina o renderizador de lutadores aprimorado da 0.4.1 com o conteúdo completo presente no pacote-fonte 0.4.0.

## Conteúdo incluído
- Cinco personagens selecionáveis: Nimbo, Torrão, Lily, Brasa e Vesper.
- Quatro arenas: Ilha do Crepúsculo, Ruínas Celestes, Forja Vulcânica e Jardim Lunar.
- Menu principal e telas de seleção de modo, personagem, arena, opções, pausa, resultado e créditos.
- Renderizador de lutadores aprimorado da 0.4.1, mantido em src/render.c.

## Preservação do áudio
Os arquivos audio_core.c, audio_ps2.c e audio_null.c são comparados por SHA-256 antes e depois da aplicação do patch gráfico. O workflow falha se algum deles mudar.

## Verificações
- Testes de host.
- Compilação PS2SDK com SOUND=1.
- Compilação PS2SDK com SOUND=0.
- Artefato com os dois ELFs, fontes relevantes e logs.

A compilação automatizada não substitui o teste no console PS2 físico.
