# Aula 67 · Mapa aberto: o labirinto feito pelo jogador

_Um modo sem caminho fixo: os gatos seguem um campo de fluxo calculado por busca em largura a partir dos ossos, e é proibido construir uma torre que feche o caminho._

Usa: Aulas 16, 44 e 65

## Teoria

No segundo modo do jogo, o quintal é aberto: o jogador constrói onde quiser e as torres viram as **paredes** do labirinto. Quanto mais longo o caminho que os gatos são obrigados a fazer, mais tempo as torres têm para atirar.

#### Muitos inimigos, um destino

Rodar A* para cada um de 200 gatos seria caro, e todos vão para o mesmo lugar. A solução é o **campo de fluxo**: uma única busca em largura **a partir dos ossos** preenche cada bloco com a distância até eles. Cada gato só olha os 4 vizinhos do bloco onde está e anda para o de menor distância.

```
5 4 3 2 3
6 # # 1 2
7 8 # 0 1     0 = ossos, # = torre
8 9 # 1 2
```

#### Quando recalcular

Só quando uma torre é construída ou vendida. Uma busca em largura numa grade de 30×20 leva microssegundos: pode ser feita na hora do toque.

#### Proibido fechar o caminho

Antes de confirmar uma torre, o jogo calcula o campo **como se ela já estivesse lá**. Se a entrada ficar sem distância (inalcançável) ou se algum gato vivo ficar preso, a construção é recusada e o fantasma fica vermelho. É a mesma ideia do verificador de mundo do metroidvania (Aula 44): provar com busca, não com fé.

#### Gatos voadores

Pombas ignoram o labirinto e voam em linha reta até os ossos. Elas obrigam o jogador a ter torres que atinjam o ar, e não precisam de campo nenhum.

O campo de fluxo também é ótimo para depurar: desenhe os números (ou setas) em cada bloco com uma tecla. Os alunos entendem a busca em largura vendo o labirinto mudar.

## Prática

1. Crie o modo Quintal Aberto com a grade de construção ocupando o mapa todo.
2. FAÇA: complete a busca em largura a partir dos ossos que gera o campo de distâncias.
3. FAÇA: complete a validação que recusa torres que bloqueiam a entrada ou prendem um gato.
4. Faça os gatos andarem para o vizinho de menor distância, com movimento suave entre centros de blocos.
5. Acrescente as pombas voadoras em linha reta e uma torre antiaérea.
6. Mostre o campo (números ou setas) com a tecla F3.

## Arquivos do exercício

- [`lib/fluxo.dart`](exercicio/lib/fluxo.dart)

## Pronto quando

- [ ] Uma busca em largura gera o campo e os gatos seguem para os ossos
- [ ] O campo só é recalculado ao construir ou vender
- [ ] Torres que fecham o caminho ou prendem gatos são recusadas
- [ ] Pombas voam direto e a tecla F3 mostra o campo

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

