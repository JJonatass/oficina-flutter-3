# Aula 59 · Equilíbrio, partida salva e acabamento

_Simular milhares de combates para achar cartas fortes ou fracas demais, salvar a partida no meio, e o acabamento de interface que faz um jogo de cartas parecer profissional._

Usa: Aulas 15, 23, 54 e 58

## Teoria

Num jogo de cartas, uma carta forte demais estraga tudo: ela vira a resposta para qualquer situação. Como no RPG (Aula 54), a lógica pura permite simular.

#### Um jogador automático simples

Para simular, basta uma IA modesta: no turno, se o dano mostrado pelos inimigos for maior que o bloqueio, joga as cartas de defesa mais baratas até cobrir; com a energia que sobra, joga os ataques que dão mais dano por energia. Não precisa jogar bem; precisa jogar **igual** em todas as simulações.

#### A estatística por carta

Rode milhares de combates com baralhos sorteados. Para cada carta, compare a taxa de vitória dos baralhos que **têm** a carta com a dos que **não têm**:

Carta | Vitórias com | Vitórias sem | Diferença | 

Abocanhada Dupla | 71% | 64% | +7 | 

Uivo da Lua | 83% | 62% | +21 (forte demais?) | 

Rolar no Chão | 65% | 66% | −1 | 

Valores de exemplo, só para mostrar o formato. Os de verdade saem do simulador da turma. Diferença muito grande pede ajuste: custo maior, efeito menor ou "exila".

#### Salvar no meio da partida

Fechar o app no andar 9 e voltar no mesmo lugar: salve semente, andar e caminho no mapa, baralho (com cartas melhoradas), relíquias, vida e ossos dourados. O combate em andamento não precisa ser salvo: reabrir volta ao começo dele com a mesma semente, então a mesma sequência de cartas.

#### Acabamento

- **Carta sob o dedo:** sobe, cresce e fica por cima das outras.

- **Palavras-chave:** segurar mostra a explicação (Fraco, Vulnerável, Exila).

- **Pilhas tocáveis:** tocar na compra ou no descarte mostra as cartas que estão lá (em ordem embaralhada, para não entregar a próxima).

- **Números que contam:** vida e bloqueio animam de um valor para o outro, em vez de pular.

- **Som:** cada tipo de carta tem um som (Aula 10); comprar cartas faz um "frrr" de baralho.

## Prática

1. Crie `lib/simulacao/jogador_auto.dart` com a IA simples da aula.
2. FAÇA: complete o simulador que roda N combates com baralhos sorteados e devolve a vitória com e sem cada carta.
3. Rode 5.000 combates, monte a tabela e ajuste as 2 cartas mais desequilibradas.
4. FAÇA: salve e carregue a partida no mapa (semente, andar, caminho, baralho, relíquias, vida, ossos).
5. Acrescente o acabamento da lista: carta sob o dedo, palavras-chave, pilhas tocáveis, números animados e sons.
6. Monte o desafio diário com a semente do dia e um ranking da turma por andar alcançado.

## Arquivos do exercício

- [`lib/simulacao/estatistica.dart`](exercicio/lib/simulacao/estatistica.dart)

## Pronto quando

- [ ] O simulador roda milhares de combates sem tela e gera a tabela por carta
- [ ] As cartas mais desequilibradas foram ajustadas e a tabela melhorou
- [ ] Fechar e abrir o app no meio da partida volta ao mesmo andar com o mesmo baralho
- [ ] O acabamento da lista está no jogo e o desafio diário funciona

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

