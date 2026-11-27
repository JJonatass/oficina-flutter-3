# Aula 75 · Caramelo Quebra-Cabeça: a grade do match-3

_O modelo do tabuleiro separado da tela, trocar peças vizinhas, achar linhas de 3 ou mais, desfazer trocas que não combinam e animar tudo com widgets._

Usa: Aulas 7 e 55

## Teoria

O décimo terceiro jogo, **Caramelo Quebra-Cabeça**, tem dois modos: um **match-3** (trocar petiscos para formar linhas, como Candy Crush) e um **empurra-caixas** (Sokoban). Puzzles são o gênero onde a lógica é tudo: a tela só mostra o estado.

#### O tabuleiro como dado

O tabuleiro é uma grade 8×8 de inteiros (o tipo do petisco: osso, bife, queijo, cenoura, biscoito, ovo) ou `null` para vazio. Toda regra mexe nessa grade; a tela só lê. Isso permite testar tudo sem tela e, depois, resolver e gerar fases.

#### A troca

- o jogador arrasta um petisco para um vizinho (cima, baixo, esquerda, direita);

- a grade troca os dois;

- se formou alguma linha, a jogada vale; senão, desfaz a troca (com animação de ida e volta).

#### Achar combinações

Percorre cada linha da esquerda para a direita contando petiscos iguais seguidos; quando a sequência quebra e tinha 3 ou mais, marca as casas. Faz o mesmo nas colunas. Uma casa pode estar numa linha e numa coluna ao mesmo tempo (forma de L ou T): por isso o resultado é um **conjunto** de casas.

#### Começar sem combinações

O tabuleiro inicial não pode já ter linhas prontas. Ao sortear cada casa, evita o tipo que formaria 3 com as duas casas à esquerda ou as duas acima.

#### Tela em widgets

Como nas cartas, o tabuleiro é Flutter: cada petisco é um widget com `AnimatedPositioned` e uma chave única. Mudar a grade faz cada petisco deslizar para o novo lugar sozinho. A Flame entra só nas partículas, se quiser.

Use os sprites do Ateliê para os petiscos em 48×48. Formas diferentes, não só cores diferentes: o jogo fica jogável por quem não distingue cores.

## Prática

1. Crie o projeto `quebra_cabeca` e o arquivo `lib/match3/tabuleiro.dart`.
2. FAÇA: complete o sorteio inicial sem combinações prontas.
3. FAÇA: complete `combinacoes()` varrendo linhas e colunas.
4. Faça a troca por arraste, desfazendo com animação se não combinar.
5. Desenhe o tabuleiro com `AnimatedPositioned` e uma chave por petisco.
6. Escreva testes: tabuleiro inicial sem combinações, L e T detectados, troca inválida desfeita.

## Arquivos do exercício

- [`lib/match3/tabuleiro.dart`](exercicio/lib/match3/tabuleiro.dart)

## Pronto quando

- [ ] O tabuleiro começa sem nenhuma combinação pronta
- [ ] Linhas, colunas, L e T são detectados
- [ ] Trocas sem combinação voltam com animação
- [ ] Os petiscos deslizam sozinhos com AnimatedPositioned e os testes passam

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

