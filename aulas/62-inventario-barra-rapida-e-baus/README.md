# Aula 62 · Inventário, barra rápida e baús

_Itens como dados, pilhas, uma barra rápida para as ferramentas, o inventário em grade com arrastar em widgets Flutter e baús que guardam o excedente._

Usa: Aulas 7, 55 e 61

## Teoria

Numa fazendinha o jogador está sempre com as mãos cheias: sementes, ferramentas, colheita, madeira. O inventário é uma das telas mais usadas e precisa ser rápido.

#### Item e pilha

- **Item** é a ficha: id, nome, ícone (do Ateliê), preço base, tamanho máximo da pilha (ferramentas 1, sementes e colheita 99) e categoria.

- **Pilha** é um item com quantidade e, para colheita, uma qualidade (normal, prata, ouro).

- Duas pilhas só se juntam se o item **e** a qualidade forem iguais.

#### Os espaços

O inventário é uma lista fixa de 36 espaços (cada um vazio ou com uma pilha). Os 12 primeiros são a **barra rápida** no rodapé da tela: teclas 1 a 9, 0, - e = no teclado, ou tocar no celular. O item selecionado na barra é o que o caramelo usa.

#### Adicionar um item

- procura pilhas do mesmo item e qualidade com espaço e completa;

- o que sobrar vai para o primeiro espaço vazio;

- se não couber, o resto cai no chão como item coletável e aparece o aviso "Inventário cheio".

#### A tela em Flutter

Como as cartas da Parte 13, o inventário é um **overlay de widgets** sobre o jogo: uma grade de espaços com `Draggable`/`DragTarget`. Soltar sobre outra pilha igual junta; sobre outra diferente, troca. Segurar Shift (ou tocar duas vezes) divide a pilha ao meio. O baú usa os mesmos widgets, com duas grades lado a lado.

A lógica do inventário é Dart puro e testável (Aula 8): adicionar 150 sementes numa mochila com 70 já guardadas tem resultado certo, e um teste garante.

## Prática

1. Crie `lib/itens/item.dart` com as fichas de ferramentas, sementes e colheitas.
2. FAÇA: complete o `adicionar` com completar pilhas, espaços vazios e sobra.
3. FAÇA: complete `mover` entre espaços (juntar, trocar) e `dividir`.
4. Mostre a barra rápida no rodapé e selecione com teclas e toques.
5. Faça a tela de inventário como overlay com arrastar, e os baús com duas grades.
6. Escreva 3 testes de inventário: completar pilhas, sobra quando cheio e não juntar qualidades diferentes.
7. Arquivos prontos desta aula (no fim da lista abaixo): `lib/itens/item.dart`. Eles completam o que a aula usa; leia, mas não precisa reescrever.

## Arquivos do exercício

- [`lib/itens/inventario.dart`](exercicio/lib/itens/inventario.dart)
- [`lib/itens/item.dart`](exercicio/lib/itens/item.dart)

## Pronto quando

- [ ] Itens são fichas e pilhas respeitam o máximo e a qualidade
- [ ] Adicionar completa pilhas, ocupa espaços vazios e devolve a sobra
- [ ] A barra rápida escolhe a ferramenta por tecla ou toque
- [ ] Arrastar junta ou troca pilhas no inventário e no baú, e os 3 testes passam

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

