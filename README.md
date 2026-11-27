# Oficina Flutter 3 · Flame de verdade

**No ar:** [oficina-flutter-3.vercel.app](https://oficina-flutter-3.vercel.app) · [Ateliê de Sprites](https://oficina-flutter-3.vercel.app/atelie-sprites/) · [Ateliê de Mapas](https://oficina-flutter-3.vercel.app/atelie-mapas/)

Material da terceira oficina de Flutter da FICR: 85 aulas em que o caramelo da Oficina Flutter 2 sai do simulador e estrela catorze jogos feitos com Flutter e Flame. Em cada aula vem primeiro a teoria, depois a prática com os passos FAÇA, o gabarito, a lista "Pronto quando" e um quiz de 3 perguntas.

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `site/` | A Oficina (`index.html`), o **Ateliê de Sprites** (`atelie-sprites/`) e o **Ateliê de Mapas** (`atelie-mapas/`). Páginas sem dependências: abrem direto no navegador ou publicadas na Vercel. |
| `aulas/` | Uma pasta por aula com o enunciado (`README.md`), os arquivos do exercício e o `GABARITO.md`. O índice está em [aulas/README.md](aulas/README.md). |
| `projeto_inicial/` | O projeto **Caramelo Corre** da Aula 1, com os sprites da Oficina 2. |
| `verificacao/` | Todo o código Dart das aulas reunido num pacote, só para o `flutter analyze` conferir. |
| `fonte/` | De onde tudo é gerado: as aulas em Python, o modelo da página, os sprites e os modelos dos Ateliês. |
| `ferramentas/` | `gerar.py` (gera `site/`, `aulas/`, `projeto_inicial/` e `verificacao/`) e `resumo_analise.py`. |

## As partes

1. Do simulador ao projeto real
2. Arquitetura que escala
3. Acabamento de produto
4. Lançar o jogo
5. Segundo jogo: aventura top-down
6. Terceiro jogo: roguelike
7. Qualidade visual e 48×48 (luz, profundidade, brilho, Ateliê de Sprites, Ateliê de Mapas)
8. Luta 2D · 9. Beat 'em up · 10. Metroidvania · 11. Corrida de kart · 12. RPG de turnos
13. Cartas · 14. Fazendinha · 15. Tower defense · 16. Nave · 17. Puzzle · 18. Tática por turnos
19. Projeto final

## Como editar

As aulas ficam em `fonte/oficina/aulas_p*.py`. Depois de mudar qualquer coisa em `fonte/`:

```bash
python3 ferramentas/gerar.py
```

e faça commit de tudo, inclusive das pastas geradas. O Actions confere se elas estão em dia.

## Verificação automática

O workflow **Análise** roda a cada envio:

- **Arquivos gerados em dia com fonte/**: gera tudo de novo e falha se algo mudou.
- **Projeto inicial (Aula 1)**: `flutter analyze` e `flutter build web` no Caramelo Corre.
- **Código das aulas**: `flutter analyze` em todo o código Dart das aulas, com um resumo por aula na página da execução.

Os arquivos de exercício são incompletos de propósito (os trechos `// FAÇA`), e muitos usam classes criadas em aulas anteriores. Por isso a verificação monta, para cada aula, o projeto como ele estaria naquele momento (com os arquivos das aulas anteriores do mesmo jogo), e o resumo separa os erros em quatro grupos: erros no código, partes do exercício (o que a aula pede para criar, listado em `ferramentas/esperados.txt`), arquivos sem modelo (importados, mas que nenhuma aula entrega pronto) e sugestões de estilo. O job só falha por erros no código.

## Publicar

A pasta `site/` é estática e está na Vercel (time JsJ, projeto `oficina-flutter-3`). Cada envio para a `main` publica de novo, sem etapa de build: o `vercel.json` aponta para `site/`.
