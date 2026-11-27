# Aula 84 · Campanha, névoa de guerra e IA contra IA

_Uma campanha de mapas com unidades que sobem de nível e podem cair para sempre, névoa de guerra por visão, e torneios de IA contra IA para equilibrar unidades e mapas._

Usa: Aulas 54, 59, 81 e 83

## Teoria

Para virar um jogo completo, os mapas formam uma **campanha**, e as unidades levam a história de uma batalha para a outra.

#### Unidades que crescem

- Experiência por ação (atacar 10, derrotar 30); a cada 100, sobe de nível com aumentos sorteados por taxas de cada classe (o pastor cresce em defesa, a vira-lata em movimento e esquiva).

- No nível 10, escolhe uma promoção (salsicha arqueira → besteira ou batedora).

- **Queda permanente** opcional: unidade derrotada não volta. O jogador escolhe no começo (modo clássico ou casual). Isso muda completamente o peso de cada decisão.

#### Névoa de guerra

Em alguns mapas, só se vê o que as unidades enxergam: cada unidade tem um raio de visão, e uma casa é visível se alguma unidade aliada a vê (distância e, opcionalmente, linha de visão da Aula 81). As casas fora da visão ficam escuras e os inimigos nelas somem. A IA também deve respeitar a névoa, senão ela "trapaceia".

#### Torneio de IA contra IA

Como o jogo é lógica pura com comandos (Aula 82), dá para colocar a IA dos dois lados e rodar centenas de batalhas sem tela:

Pergunta | Experimento | 

Uma unidade está forte demais? | trocar uma unidade por outra do mesmo custo e comparar as vitórias | 

O mapa favorece um lado? | trocar os lados e ver se a taxa de vitória muda | 

Qual personalidade é melhor? | torneio todos contra todos | 

Os resultados dos torneios dependem da IA: uma IA que não sabe usar a arqueira vai dizer que a arqueira é fraca. Desconfie dos números e confira jogando, como na Aula 59.

#### Acabamento

Retratos nas falas antes e depois de cada mapa, tela de preparação para escolher quais unidades levar, câmera que segue a ação na fase inimiga, e o replay da Aula 82 para assistir à melhor batalha da turma.

## Prática

1. Crie a campanha com 5 mapas e a tela de preparação para escolher as unidades.
2. FAÇA: complete a subida de nível com taxas por classe e semente.
3. Acrescente a queda permanente como opção do modo clássico.
4. FAÇA: complete a névoa de guerra pelas visões aliadas e faça a IA respeitá-la.
5. Crie o torneio de IA contra IA sem tela e rode os três experimentos da tabela.
6. Ajuste uma unidade e um mapa com base nos torneios e confira jogando.

## Arquivos do exercício

- [`lib/campanha.dart`](exercicio/lib/campanha.dart)

## Pronto quando

- [ ] A campanha de 5 mapas tem preparação e leva as unidades adiante
- [ ] As unidades sobem de nível pelas taxas da classe e a queda permanente é opcional
- [ ] A névoa de guerra esconde o que ninguém vê, para o jogador e para a IA
- [ ] O torneio de IA contra IA rodou os três experimentos e guiou um ajuste conferido jogando

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

