# Aula 20 · Masmorra gerada com semente

_Salas montadas por um algoritmo a cada partida, sempre com caminho até o chefe, e reproduzíveis a partir de uma semente._

Usa: Aulas 16, 17 e 18, Oficina Flutter 2 · geração procedural

## Teoria

O terceiro jogo, **Caramelo na Masmorra**, é um roguelike curto: cada partida tem salas diferentes, a morte recomeça tudo e o jogador fica mais forte a cada tentativa. A visão é top-down, então o movimento e as paredes vêm direto da Parte 5.

#### Aleatório, mas reproduzível

`Random(semente)` gera sempre a mesma sequência para a mesma semente. Isso permite: repetir uma masmorra para achar um bug, testar a geração e criar um **desafio diário** em que todos jogam a mesma masmorra (Aula 23).

#### Algoritmo: passeio aleatório numa grade de salas

- Comece na sala (0, 0) de uma grade imaginária.

- Escolha um vizinho aleatório (cima, baixo, esquerda, direita) e ande até ele. Se for novo, vira sala.

- Repita até ter N salas. Salas vizinhas na grade ganham porta entre si.

- A sala **mais distante** do início, medida por BFS, vira a sala do chefe.

Cada sala é desenhada a partir de um **molde** de texto: `#` parede, `.` chão, `g` inimigo. Os moldes são feitos à mão; o algoritmo só os sorteia e conecta. É assim que muitos roguelikes misturam controle e variedade.

Separe a geração (uma função pura que devolve dados) da montagem (que cria componentes). A geração fica testável sem abrir o jogo.

## Prática

1. Crie `caramelo_masmorra` ligado ao `core_game` e copie o caramelo top-down e a `Parede` da Parte 5.
2. Crie `lib/geracao/masmorra.dart`.
3. FAÇA: complete o passeio aleatório e a escolha da sala do chefe por BFS.
4. Escreva o teste: mesma semente, mesma masmorra; sementes diferentes, masmorras diferentes; o chefe nunca é a sala inicial.
5. Monte as salas no world (11×9 blocos cada) a partir dos moldes, com portas onde há vizinho.
6. Mostre a semente no canto da tela.

## Arquivos do exercício

- [`lib/geracao/masmorra.dart`](exercicio/lib/geracao/masmorra.dart)
- [`lib/geracao/moldes.dart`](exercicio/lib/geracao/moldes.dart)

## Pronto quando

- [ ] Cada semente gera uma masmorra diferente e a mesma semente repete
- [ ] Sempre há caminho do início até o chefe
- [ ] Os testes da geração passam sem abrir o jogo
- [ ] A semente aparece na tela

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

