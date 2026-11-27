# Aula 49 · Turbo, itens e campeonato

_Derrapagem que carrega o turbo, caixas de itens sorteados conforme a posição, um campeonato de 4 pistas com pontos e o pódio no fim._

Usa: Aulas 21, 22, 46 e 47

## Teoria

O que transforma uma corrida em kart é o caos divertido: turbo, itens e a chance de virar o jogo na última volta.

#### Turbo da derrapagem

Derrapando por bastante tempo numa curva, o turbo carrega em níveis: faísca azul (0,7 s derrapando), laranja (1,4 s). Ao soltar o botão, o kart ganha um impulso curto, maior no nível laranja. Isso recompensa quem domina a derrapagem da Aula 45, sem punir quem não usa.

#### Caixas de itens

Item | Efeito | 

Osso turbo | Impulso de 1 s | 

Poça de lama | Deixa uma poça atrás; quem passa derrapa | 

Latido sônico | Onda para a frente que faz o primeiro kart atingido rodar | 

Coleira dourada | 3 s invencível e mais rápido | 

#### Sorteio pela posição

O item sai do sorteio com peso da Aula 22, mas os pesos mudam com a posição: quem lidera ganha quase só poça de lama; quem está em último tem chance alta de coleira dourada. É isso que mantém todos na disputa até o fim, inclusive os adversários da IA, que também usam itens.

```
            osso turbo   poça   latido   coleira
1º lugar        10        60      30        0
meio            35        25      30       10
último          40         5      20       35
```

#### Campeonato

- 4 pistas em sequência, 3 voltas cada.

- Pontos por chegada: 10, 8, 6, 4, 3, 2, 1, 0.

- Tabela de classificação entre as pistas e o **pódio** no fim, com os três primeiros e a animação de vitória do Ateliê.

- O resultado vai para o recorde e, opcionalmente, para o ranking da turma (Aula 15).

Itens no chão (poças) e projéteis usam o pool da Aula 21. Mesmo com 8 karts disputando, a corrida continua leve.

## Prática

1. FAÇA: complete o turbo da derrapagem com os dois níveis e faíscas da cor do nível.
2. Espalhe caixas de itens na pista que reaparecem 3 s depois de pegas.
3. FAÇA: complete o sorteio de itens com pesos pela posição.
4. Crie os 4 itens, usando o pool para poças e latidos, e deixe a IA usar itens também.
5. Monte o campeonato: 4 pistas, pontos, tabela entre as pistas e o pódio.
6. Jogue um campeonato inteiro em turma e veja se o último colocado ainda tem chance.

## Arquivos do exercício

- [`lib/corrida/turbo_itens.dart`](exercicio/lib/corrida/turbo_itens.dart)

## Pronto quando

- [ ] Derrapar carrega o turbo em dois níveis, com faíscas azuis e laranjas
- [ ] Caixas de itens reaparecem e o sorteio muda com a posição
- [ ] A IA também pega e usa itens
- [ ] O campeonato de 4 pistas termina no pódio com a tabela de pontos

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

