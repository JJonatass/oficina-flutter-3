# Aula 53 · Inimigos com estratégia e encontros

_Inimigos decidindo por regras em ordem de prioridade, chefes com fases, encontros aleatórios por área e a fuga._

Usa: Aulas 22, 38, 50 e 52

## Teoria

Um inimigo que só ataca o herói mais próximo vira rotina na terceira batalha. Com poucas regras, ele passa a parecer que pensa.

#### Regras em ordem de prioridade

Cada inimigo tem uma lista de regras "se isso, faça aquilo". A cada turno, a primeira regra cuja condição vale é usada. Muitos RPGs famosos deixam o jogador montar listas assim para os próprios aliados.

Prioridade | Se... | Então... | 

1 | minha vida < 30% e tenho cura | me curar | 

2 | algum herói está com vida < 25% | atacar esse herói | 

3 | nenhum herói está envenenado | Arranhão Venenoso no herói mais forte | 

4 | sempre | atacar um herói sorteado | 

Tipos diferentes têm listas diferentes: o pombo prefere atordoar, o gato grandão prefere bater forte, a gata das sombras põe o grupo para dormir.

#### Chefes com fases

Como no beat ’em up (Aula 38), o chefe muda com a vida: na fase 2 ganha regras novas e um ataque em área avisado com um turno de antecedência ("O Rei dos Gatos está se preparando..."). O aviso dá ao jogador a chance de defender ou curar antes.

#### Encontros aleatórios

No mapa, cada passo em área de mato tem uma pequena chance de encontro. Cada área tem uma **tabela de encontros** com pesos (Aula 22): grupos de inimigos possíveis e o nível deles. Com poucos passos desde a última batalha, a chance é menor; assim o jogador não luta duas vezes seguidas.

#### Fugir

A chance de fuga depende da diferença de velocidade entre os grupos e cresce a cada tentativa falhada. Contra chefes, não dá para fugir.

Os inimigos usam as mesmas ações da Aula 50. A IA só escolhe ação e alvo; quem executa é a mesma `Batalha`.

## Prática

1. Crie `lib/batalha/ia_regras.dart`.
2. FAÇA: complete a avaliação das regras em ordem de prioridade.
3. Escreva listas de regras para 4 tipos de inimigo.
4. Crie um chefe com duas fases e um ataque em área avisado um turno antes.
5. FAÇA: complete os encontros aleatórios por passos e tabela de área.
6. Faça a fuga com chance crescente e bloqueada em chefes.

## Arquivos do exercício

- [`lib/batalha/ia_regras.dart`](exercicio/lib/batalha/ia_regras.dart)

## Pronto quando

- [ ] Cada tipo de inimigo segue sua lista de regras e age de jeito diferente
- [ ] O chefe muda de fase e avisa o ataque em área um turno antes
- [ ] Os encontros aleatórios respeitam a tabela da área e não vêm em sequência
- [ ] A fuga tem chance crescente e não funciona contra chefes

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

