# Aula 74 · Chefe em fases, raspar balas e placar

_Um chefe com fases por vida e padrões novos em cada uma, a bomba que limpa a tela, pontos por raspar balas, multiplicador, tremor de tela e o placar da turma._

Usa: Aulas 26, 33, 72 e 73

## Teoria

O chefe, a **Gata-Mãe**, é a prova final de tudo que o jogador aprendeu na fase.

#### Fases por vida

Vida | Fase | Padrões | 

100% a 70% | 1 | leques mirados e anéis lentos | 

70% a 35% | 2 | espiral dupla e filhotes em formação | 

35% a 0% | 3, desesperada | flor rápida e mira a cada 1 s | 

Na troca de fase, todas as balas viram pontos (somem com um brilho), o chefe fica invulnerável por 2 segundos e muda de cor. É uma pausa para respirar e um aviso claro de que vem coisa nova. É uma máquina de estados (Aula 33).

#### A bomba

O jogador começa com 3 bombas. Usar uma limpa todas as balas inimigas, causa dano a todos os inimigos e dá 2 segundos de invulnerabilidade. Com as listas da Aula 71, limpar a tela é `ativas = 0`. Ao levar dano com uma bomba disponível, há meio segundo para usá-la ("bomba de pânico"): perdoa reflexos lentos.

#### Raspar (graze)

Passar **perto** de uma bala, sem tocar a hitbox, dá pontos e enche o multiplicador. Isso convida o jogador a se arriscar perto das balas, e só é possível por causa da hitbox pequena. Cada bala só pode ser raspada uma vez (um bit marcado nela).

#### Multiplicador e placar

- Pontos de abate × multiplicador (1 a 8). Raspar e abater em sequência sobem o multiplicador; ser atingido zera.

- Bombas não usadas e vidas sobrando no fim da fase viram bônus.

- O placar salva nome, pontos e semente; com a fase roteirizada, todos jogam exatamente a mesma partida.

#### Tremor e impacto

Tremor de tela curto ao levar dano, ao usar bomba e ao destruir o chefe; congelamento de 3 quadros (hit stop, Aula 31) no golpe final. Com moderação: o jogador precisa enxergar as balas.

Ofereça uma opção de acessibilidade para desligar o tremor e diminuir o brilho das explosões. Jogos de nave piscam muito.

## Prática

1. FAÇA: complete a máquina de estados do chefe com as três fases por vida e a transição.
2. Crie a bomba (limpa balas, dano em todos, invulnerabilidade) e a bomba de pânico.
3. FAÇA: complete o raspar com uma marca por bala e o multiplicador.
4. Acrescente tremor de tela e hit stop no golpe final, com opção para desligar.
5. Monte a tela de resultado com bônus e o placar da turma.
6. Jogue a fase inteira e ajuste os padrões do chefe para serem difíceis mas justos.

## Arquivos do exercício

- [`lib/chefe.dart`](exercicio/lib/chefe.dart)
- [`lib/raspar.dart`](exercicio/lib/raspar.dart)

## Pronto quando

- [ ] O chefe muda de padrão em 70% e 35% com transição invulnerável
- [ ] A bomba limpa a tela e a bomba de pânico perdoa reflexos lentos
- [ ] Raspar dá pontos uma vez por bala e o multiplicador sobe e zera certo
- [ ] Tremor e hit stop funcionam e podem ser desligados, e o placar da turma salva

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

