# Aula 68 · Economia, melhorias e tipos de dano

_Moedas por abate e juros, vender por 70%, árvores de melhoria com escolhas exclusivas, armadura e tipos de dano, e efeitos de lentidão e veneno que se acumulam do jeito certo._

Usa: Aulas 52, 57 e 66

## Teoria

Num tower defense, cada moeda é uma decisão: mais uma torre barata ou melhorar a que já existe? O jogo fica interessante quando nenhuma resposta é sempre certa.

#### Entrada de moedas

- Abate: cada inimigo dá um valor (gato 5, grandão 30).

- Bônus por chamar a onda mais cedo, proporcional ao tempo poupado.

- Juros: no fim da onda, +5% das moedas guardadas (máximo 50). Premia quem economiza, mas arriscar demais perde ossos.

- Vender devolve 70% de tudo que foi gasto na torre: mudar de ideia custa.

#### Melhorias com caminhos

Cada torre tem 3 níveis de melhoria e, no nível 3, uma **escolha exclusiva**: o regador vira "mangueira" (molha em linha, mais dano) ou "irrigador" (área, lentidão maior). Escolhas exclusivas fazem duas partidas no mesmo mapa serem diferentes.

#### Armadura e tipos de dano

Dano \ Inimigo | Gato comum | Gato de capacete | Pomba | 

Impacto (catapulta) | 100% | 50% | não atinge | 

Água (regador) | 100% | 100% | 50% | 

Som (latidor) | 100% | 150% | 100% | 

A tabela é dado (um mapa de mapas). Ela força o jogador a misturar torres, em vez de só construir a melhor.

#### Efeitos que se acumulam

Lentidão de duas torres não pode somar 60% + 60% = parado. Regras comuns: **lentidão** usa só a mais forte ativa; **veneno** soma as pilhas até um máximo, cada uma com sua duração. A velocidade final é calculada a cada quadro a partir da lista de efeitos ativos, nunca guardada alterada (senão um bug deixa o gato lento para sempre).

Mostre os efeitos no inimigo: azul para molhado e lento, verde pulsando para veneno. O jogador precisa ver por que um gato está andando devagar.

## Prática

1. Crie as moedas por abate, bônus de onda antecipada e juros.
2. Crie a tela da torre com melhorias, a escolha exclusiva do nível 3 e o botão Vender (70%).
3. FAÇA: complete o dano com a tabela de tipos e armaduras.
4. FAÇA: complete a velocidade com lentidão (a mais forte) e o veneno com pilhas.
5. Mostre os efeitos no inimigo com cores e partículas.
6. Monte uma onda com gatos de capacete e pombas e confira que só uma torre não resolve.

## Arquivos do exercício

- [`lib/efeitos.dart`](exercicio/lib/efeitos.dart)

## Pronto quando

- [ ] Moedas entram por abate, onda antecipada e juros; vender devolve 70%
- [ ] As melhorias têm uma escolha exclusiva no nível 3
- [ ] A tabela de dano muda o resultado contra capacetes e pombas
- [ ] Lentidão não acumula, veneno acumula até 5 e os efeitos aparecem no inimigo

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

