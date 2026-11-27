# Aula 55 · As Cartas do Caramelo: baralho, mão e arrastar

_Um jogo inteiro em Flutter puro: pilha de compra, mão, descarte, embaralhar com semente, a mão em leque animada e arrastar a carta até o alvo._

Usa: Aulas 7 e 20, Oficina Flutter · widgets, gestos e animações

## Teoria

O nono jogo, **As Cartas do Caramelo**, é um jogo de montar baralho no estilo Slay the Spire: o caramelo enfrenta gatos jogando cartas de ataque e defesa, e o baralho cresce a cada vitória. Quase não há Flame aqui. Cartas são **widgets**, e o Flutter faz isso melhor que qualquer motor de jogo.

#### As quatro pilhas

Pilha | O que acontece | 

Compra | No começo do turno, compra 5 cartas daqui. Se acabar, o descarte é embaralhado e volta. | 

Mão | As cartas que podem ser jogadas neste turno. | 

Descarte | Cartas jogadas e as que sobraram na mão no fim do turno. | 

Exílio | Cartas que somem pelo resto do combate (algumas cartas fortes "se exilam" ao serem jogadas). | 

#### Embaralhar direito

O embaralhamento de Fisher-Yates troca cada posição com uma posição sorteada entre ela e o fim. É rápido e justo (toda ordem tem a mesma chance). Com `Random(semente)`, a mesma semente dá a mesma partida, como no roguelike da Parte 6.

#### A mão em leque

Cada carta da mão fica um pouco girada e deslocada, formando um leque. A posição depende do índice e de quantas cartas há: com 3 cartas o leque é estreito; com 8, as cartas se sobrepõem. Usando `AnimatedPositioned` e `AnimatedRotation`, cada carta desliza sozinha para o lugar novo quando a mão muda.

#### Jogar arrastando

A carta é um `Draggable`; o inimigo e a área do caramelo são `DragTarget`. Carta de ataque só é aceita por inimigos; de defesa, pela área do caramelo. Soltar fora devolve a carta à mão com animação. Ao passar o dedo, a carta sobe e cresce para ser lida.

A lógica (pilhas, energia, efeitos) fica num Cubit e em classes puras de Dart; os widgets só mostram o estado e mandam ações. Isso vai permitir simular partidas na Aula 59.

## Prática

1. Crie o projeto `cartas_do_caramelo` só com Flutter e `flutter_bloc` (a Flame entra só para efeitos, se quiser).
2. Crie `lib/regras/pilhas.dart` com as quatro pilhas.
3. FAÇA: complete o embaralhamento de Fisher-Yates e a compra que reembaralha o descarte.
4. FAÇA: complete o widget `Mao` com o leque animado.
5. Faça as cartas serem arrastáveis e o inimigo e o caramelo aceitarem só o tipo certo.
6. Desenhe a carta: custo no canto, nome, arte (sprite do Ateliê), texto do efeito e borda pela raridade.
7. Arquivos prontos desta aula (no fim da lista abaixo): `lib/regras/carta.dart`, `lib/ui/carta_widget.dart`. Eles completam o que a aula usa; leia, mas não precisa reescrever.

## Arquivos do exercício

- [`lib/regras/pilhas.dart`](exercicio/lib/regras/pilhas.dart)
- [`lib/ui/mao.dart`](exercicio/lib/ui/mao.dart)
- [`lib/regras/carta.dart`](exercicio/lib/regras/carta.dart)
- [`lib/ui/carta_widget.dart`](exercicio/lib/ui/carta_widget.dart)

## Pronto quando

- [ ] Comprar 5, descartar no fim do turno e reembaralhar quando a compra acaba funcionam
- [ ] A mesma semente gera a mesma ordem de cartas
- [ ] A mão se abre em leque e se rearruma animando
- [ ] Arrastar uma carta de ataque só funciona sobre um inimigo, e soltar fora a devolve

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

