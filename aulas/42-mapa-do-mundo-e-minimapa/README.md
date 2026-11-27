# Aula 42 · Mapa do mundo e minimapa

_O mapa que se revela conforme o caramelo explora, com a sala atual piscando, portas, itens e marcadores do jogador, e um minimapa no canto._

Usa: Aulas 7, 19 e 40

## Teoria

Num mundo de dezenas de salas, o jogador se perde sem mapa. E o mapa é mais que orientação: **ver o espaço em branco** é o que dá vontade de explorar.

#### Salas na grade do mapa

Cada sala ganha uma posição e um tamanho numa grade de mapa (por exemplo, cada célula = uma tela de 20×11 blocos). Uma sala comprida ocupa 2 ou 3 células. Esses dados ficam junto da lista de salas.

#### O que o mapa mostra

Elemento | Quando aparece | 

Sala | Depois de visitada (ou comprada num mapa de área, como em muitos jogos do gênero) | 

Porta | Traço na borda entre salas; cor diferente se exige habilidade que o caramelo ainda não tem | 

Item não pego | Ponto na sala, depois que ela foi vista | 

Ponto de salvamento | Ícone fixo | 

Caramelo | A sala atual pisca | 

Marcadores | O jogador toca no mapa para marcar "voltar aqui depois" | 

#### Duas versões

- **Minimapa:** 5×3 células em volta da sala atual, no canto da tela (overlay Flutter).

- **Mapa completo:** tela de pausa com o mundo todo, arrastar para mover e pinça ou botões para zoom.

Os dois desenham com um `CustomPainter` do Flutter a partir do mesmo estado: salas visitadas, itens pegos e marcadores, guardados no cubit do mundo e salvos com o jogo (Aula 43).

A porta com cor de "exige habilidade" é uma promessa: o jogador lembra dela quando ganhar o pulo duplo. É o mapa ensinando a voltar.

## Prática

1. Acrescente a cada `Sala` a posição e o tamanho na grade do mapa.
2. Crie o `MundoCubit` com salas visitadas, itens pegos e marcadores.
3. FAÇA: complete o `PintorMapa`, que desenha salas visitadas, portas e itens.
4. Mostre o minimapa no canto e o mapa completo na pausa.
5. FAÇA: marque visitada a sala ao entrar e faça a sala atual piscar.
6. Deixe o jogador pôr marcadores tocando no mapa completo.

## Arquivos do exercício

- [`lib/mapa/pintor_mapa.dart`](exercicio/lib/mapa/pintor_mapa.dart)

## Pronto quando

- [ ] As salas aparecem no mapa só depois de visitadas
- [ ] A sala atual pisca e o minimapa acompanha o caramelo
- [ ] Portas que exigem habilidade aparecem de outra cor
- [ ] O jogador consegue pôr marcadores no mapa completo

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

