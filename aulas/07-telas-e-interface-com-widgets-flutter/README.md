# Aula 7 · Telas e interface com widgets Flutter

_Menu e telas em Flutter, placar e pausa como overlays, e botões de toque para jogar no celular._

Usa: Aula 6, Oficina Flutter 2 · overlays e Navigator

## Teoria

A Flame desenha o jogo; o Flutter é muito melhor para **interface**: textos com fonte, botões acessíveis, layouts que se adaptam. A combinação recomendada é:

- **Telas inteiras** (menu, créditos, seleção de fase) como widgets e rotas do `Navigator`;

- **Camadas sobre o jogo** (placar, pausa, fim de jogo, botões de toque) como **overlays** do `GameWidget`.

```
GameWidget<CarameloGame>(
  game: jogo,
  overlayBuilderMap: {
    'hud': (context, game) => const Hud(),
    'pausa': (context, game) => PainelPausa(game: game),
  },
  initialActiveOverlays: const ['hud'],
);

// dentro do jogo
overlays.add('pausa');
pauseEngine();
```

#### Placar com BlocBuilder

Com o cubit acima do `GameWidget` (`BlocProvider.value`), o placar vira um widget comum com `BlocBuilder`. O componente `Placar` da Aula 6 pode ser removido.

#### Controles de toque

No celular não há teclado. Um overlay com três botões resolve: esquerda e direita mudam `caramelo.direcao` enquanto estão apertados, e o botão de pulo liga `querPular`. Use `Listener` com `onPointerDown` e `onPointerUp`: ele reage na hora do toque, sem esperar o gesto terminar.

O jogo é recriado a cada partida: guarde o `CarameloGame` num `State` e crie um novo ao reiniciar. Isso evita restos da partida anterior.

## Prática

1. Crie `lib/telas/tela_menu.dart` e `lib/telas/tela_jogo.dart`.
2. No `main`, use `MaterialApp` com o menu como tela inicial e o cubit num `BlocProvider`.
3. FAÇA: complete o overlay `Hud` com `BlocBuilder` e um botão de pausa.
4. FAÇA: complete os `ControlesToque`.
5. Troque o `ObservadorFim` para abrir o overlay `fim`, com botões Jogar de novo e Menu.
6. Teste no Chrome com o modo celular das ferramentas de desenvolvedor e, se puder, num Android.

## Arquivos do exercício

- [`lib/main.dart`](exercicio/lib/main.dart)
- [`lib/telas/tela_jogo.dart`](exercicio/lib/telas/tela_jogo.dart)
- [`lib/telas/overlays.dart`](exercicio/lib/telas/overlays.dart)

## Pronto quando

- [ ] O jogo abre num menu Flutter e o botão Jogar inicia a fase
- [ ] O placar é um widget e atualiza pelo cubit
- [ ] Pausa, fim de jogo e Jogar de novo funcionam
- [ ] Dá para jogar só com os botões de toque

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

