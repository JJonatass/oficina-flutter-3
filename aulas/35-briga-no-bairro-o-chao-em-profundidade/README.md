# Aula 35 · Briga no Bairro: o chão em profundidade

_Andar para os lados e para o fundo da rua, pular com uma altura separada, ordenar o desenho pela profundidade e acertar só quem está na mesma faixa._

Usa: Aulas 17, 25, 30 e 31

## Teoria

O quinto jogo, **Briga no Bairro**, é um beat ’em up como os de fliperama: o caramelo atravessa a rua da esquerda para a direita, enfrentando bandos de gatos. Ele junta duas coisas que você já fez: a **luta** da Parte 8 (golpes com dados por quadro) e a **profundidade** do top-down (Aula 17).

#### Três eixos num jogo 2D

Eixo | Significa | Na tela | 

x | Avançar pela rua | Horizontal | 

p (profundidade) | Mais perto ou mais longe da calçada | Vertical, dentro da faixa de chão | 

z (altura) | Pulo, ser arremessado | Sobe na tela, mas a sombra fica no chão | 

A posição desenhada é `(x, p − z)`. A **sombra** fica sempre em `(x, p)`: é ela que diz ao jogador onde o personagem está de verdade quando pula.

#### Quem fica na frente

Como no top-down, quem está mais perto da câmera (maior p) é desenhado por cima: `priority = p.toInt()`. A altura z **não** entra nessa conta; um gato pulando continua atrás de quem está mais perto.

#### Acertar na mesma faixa

As caixas de golpe e de dano da Aula 31 continuam valendo no plano x/altura. Agora há uma regra a mais: o golpe só acerta se a diferença de profundidade for pequena (cerca de 20 px). Sem isso, um soco na calçada acertaria um gato no meio da rua.

A faixa de chão tem limites (por exemplo, p entre 330 e 500 na tela de 540): o caramelo não sobe nas paredes nem sai pela parte de baixo.

## Prática

1. Crie o projeto `briga_no_bairro` com o `core_game` e copie `golpes.dart` e `controle.dart` da Parte 8.
2. Monte a rua no Ateliê de Mapas: calçada, muros e fachadas no fundo, faixa de asfalto onde se anda, 6 telas de comprimento.
3. FAÇA: complete o `Brigao` com x, p e z, sombra e prioridade pela profundidade.
4. FAÇA: complete o pulo usando só o eixo z (gravidade em z, a profundidade não muda no ar).
5. Coloque 3 gatos parados em profundidades diferentes e confira que o caramelo passa na frente e atrás deles.
6. Ligue o soco fraco da Parte 8 e confira que ele só acerta gatos na mesma faixa.

## Arquivos do exercício

- [`lib/brigao.dart`](exercicio/lib/brigao.dart)

## Pronto quando

- [ ] O caramelo anda para os lados e para o fundo dentro da faixa de chão
- [ ] O pulo sobe em altura e a sombra fica no chão
- [ ] Quem está mais perto da câmera é desenhado na frente, mesmo pulando
- [ ] O soco só acerta gatos na mesma faixa de profundidade

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

