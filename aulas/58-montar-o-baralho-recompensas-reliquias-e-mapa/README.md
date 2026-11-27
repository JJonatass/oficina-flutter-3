# Aula 58 · Montar o baralho: recompensas, relíquias e mapa

_Escolher 1 entre 3 cartas depois de cada vitória, melhorar e remover cartas, relíquias com efeitos permanentes e um mapa de caminhos gerado com semente._

Usa: Aulas 20, 22, 23 e 57

## Teoria

O que torna o jogo de montar baralho viciante é que **cada partida monta um baralho diferente**. As decisões entre os combates pesam tanto quanto as do combate.

#### Recompensa: 1 entre 3

Depois de cada vitória, aparecem 3 cartas sorteadas; o jogador pega uma ou pula. A raridade sai por pesos (Aula 22): comum 60, incomum 32, rara 8. Pular é uma escolha válida: baralho pequeno compra as melhores cartas mais vezes.

#### Melhorar e remover

- **Melhorar** (nas fogueiras de descanso): a carta ganha um "+": Mordida+ dá 9 em vez de 6. A ficha guarda a versão melhorada.

- **Remover** (na loja): tirar uma Mordida inicial fraca deixa o baralho mais consistente.

#### Relíquias

Itens permanentes da partida que reagem a **gatilhos**: começo do combate, começo do turno, ao jogar uma carta, ao sofrer dano. Elas entram na fila de efeitos da Aula 56 como reações.

Relíquia | Gatilho | Efeito | 

Coleira de Couro | começo do combate | 8 de bloqueio | 

Osso da Sorte | começo do turno | a cada 3 turnos, +1 energia | 

Rabo Nervoso | ao jogar 3 ataques no turno | compra 1 | 

#### O mapa de caminhos

A partida é um mapa de nós em andares (15 andares até o chefe). Cada nó é um combate, um combate de elite (mais difícil, dá relíquia), uma loja, uma fogueira ou um evento. Os caminhos se cruzam e o jogador escolhe a rota. Gerado com semente, permite o desafio diário da Aula 23: todos com o mesmo mapa.

```
andar 15:            CHEFE
andar 14:   fogueira  fogueira  fogueira
   ...         \    /   \    /
andar 2:   combate  loja   combate
andar 1:   combate  combate  combate
```

Regras simples deixam o mapa justo: o andar 1 só tem combates comuns, há sempre uma fogueira antes do chefe, e não há duas lojas seguidas no mesmo caminho.

## Prática

1. FAÇA: complete o sorteio de 3 cartas diferentes com pesos por raridade, e a tela de escolha com o botão Pular.
2. Acrescente a versão melhorada a cada carta e a fogueira (descansar cura 30% ou melhorar uma carta).
3. Crie a loja: cartas, uma relíquia e o serviço de remover carta, pagos com ossos dourados ganhos nos combates.
4. Crie 3 relíquias com gatilhos que entram na fila de efeitos.
5. FAÇA: gere o mapa em andares com semente e as regras da nota.
6. Desenhe o mapa em Flutter (CustomPainter para as linhas, botões para os nós) e marque o caminho percorrido.

## Arquivos do exercício

- [`lib/partida/mapa.dart`](exercicio/lib/partida/mapa.dart)

## Pronto quando

- [ ] Toda vitória oferece 3 cartas diferentes, com raridade por pesos, e dá para pular
- [ ] Fogueira, loja, melhorar e remover cartas funcionam
- [ ] As relíquias reagem aos gatilhos pela fila de efeitos
- [ ] O mapa de 15 andares segue as regras e a mesma semente gera o mesmo mapa

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

