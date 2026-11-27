# Aula 44 · Segredos, melhorias e chefes de área

_Paredes falsas e salas escondidas, pedaços de coração que aumentam a vida, chefes que guardam habilidades e a porcentagem de exploração._

Usa: Aulas 38, 41, 42 e 43

## Teoria

O que faz um metroidvania ser lembrado são os segredos: a parede que parecia sólida e escondia uma sala inteira. Esta aula fecha o jogo com o que recompensa quem explora.

#### Segredos

- **Parede falsa:** um bloco igual aos outros, marcado como `falso` no tileset. Some quando o caramelo encosta ou late nele. Uma pista discreta (uma rachadura de 1 pixel, um som oco) é o que separa segredo de pegadinha.

- **Sala escondida:** não aparece no mapa até ser visitada, nem como borda.

- **Caminho fora de ordem:** jogadores habilidosos às vezes alcançam áreas antes da hora com um pulo preciso. Muitos jogos do gênero deixam isso de propósito, para quem rejoga.

#### Melhorias espalhadas

Coletável | Efeito | Quantos no mundo | 

Pedaço de coração | 4 pedaços = +1 coração de vida máxima | 12 (3 corações extras) | 

Osso dourado | Moeda para a loja do banco central | 30 | 

Coleira nova | Melhoria passiva (mais dano no latido, ímã de ossos) | 3 | 

#### Chefes de área

Cada área termina num chefe que **guarda uma habilidade**: vencer o morcego da cisterna dá o pulo duplo. O chefe usa o que você fez na Aula 38 (golpe avisado, padrões, mudança na metade da vida), e a sala dele trava as portas até o fim da luta. Depois de vencido, ele vai para as mudanças do mundo e não volta.

#### Porcentagem de exploração

No mapa da pausa: salas visitadas + itens pegos + chefes vencidos, sobre o total. "87%" faz o jogador voltar atrás dos 13% que faltam.

Rode o verificador da Aula 41 de novo depois de pôr as paredes falsas: um segredo nunca pode ser o único caminho para a sala final.

## Prática

1. Marque blocos `falso` no tileset e esconda uma sala atrás de uma parede falsa com uma pista discreta.
2. Espalhe 12 pedaços de coração; FAÇA: a cada 4 pegos, a vida máxima aumenta e enche.
3. Crie um chefe de área que trava as portas, usa os padrões da Aula 38 e dá uma habilidade ao ser vencido.
4. FAÇA: calcule a porcentagem de exploração e mostre no mapa da pausa.
5. Rode o verificador do mundo com os segredos e confira que nenhum é obrigatório.
6. Faça uma pessoa da turma jogar do zero e anote onde ela se perdeu e quais segredos achou.

## Arquivos do exercício

- [`lib/mundo/progresso.dart`](exercicio/lib/mundo/progresso.dart)

## Pronto quando

- [ ] Há uma sala escondida atrás de uma parede falsa com pista discreta
- [ ] Pedaços de coração aumentam a vida a cada 4
- [ ] Um chefe de área tranca as portas e entrega uma habilidade
- [ ] A porcentagem de exploração aparece no mapa
- [ ] O verificador confirma que nenhum segredo é obrigatório

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

