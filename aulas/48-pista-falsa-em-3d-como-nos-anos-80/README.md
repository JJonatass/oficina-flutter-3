# Aula 48 · Pista falsa em 3D, como nos anos 80

_A estrada vista de trás do kart, desenhada só com faixas 2D: segmentos projetados, curvas, subidas e descidas e objetos na beira da pista que crescem ao se aproximar._

Usa: Aulas 9 e 45

## Teoria

Antes do 3D de verdade, os fliperamas faziam corridas vistas de trás do carro com um truque: a estrada é desenhada como **faixas horizontais** que ficam mais estreitas para o fundo. Não há modelo 3D nenhum, só projeção e 2D. É um ótimo exercício de matemática aplicada, e roda leve em qualquer celular.

#### A estrada em segmentos

A pista é uma lista de **segmentos** curtos (por exemplo, 200 unidades de comprimento cada). Cada segmento tem:

- **curva:** quanto a estrada dobra para os lados ali (0 = reta);

- **altura:** o y do segmento (para subidas e descidas);

- **cor:** alterna claro e escuro a cada 3 segmentos, o que cria a sensação de velocidade.

#### Projeção

Para cada segmento à frente da câmera, calcule onde ele aparece na tela. Quanto mais longe (z maior), menor a escala:

```
escala = profundidadeDaCamera / (z_do_segmento − z_da_camera)
x_tela = centro + escala × (x_mundo − x_camera) × metade_da_largura
y_tela = horizonte − escala × (y_mundo − y_camera) × metade_da_altura
largura_da_estrada = escala × largura_da_pista × metade_da_largura
```

Desenhe do fundo para a frente: cada segmento vira um trapézio de grama, a zebra e o asfalto entre a linha dele e a do próximo.

#### Curvas e colinas

- **Curva:** ao percorrer os segmentos à frente, acumule a curva de cada um num deslocamento x. A estrada "vira" sozinha na tela. Em curva, o carro é empurrado para fora (força centrífuga falsa) e o jogador precisa compensar.

- **Colina:** a altura dos segmentos sobe e desce; com a projeção, o horizonte parece subir e a estrada some atrás do topo do morro.

#### Objetos na beira

Placas, árvores e postes são sprites presos a um segmento, desenhados com a escala dele: crescem conforme se aproximam. Os adversários usam o mesmo truque.

Tudo é desenhado num único componente com `render(Canvas)`: polígonos para a estrada e `drawImageRect` para os sprites. O shader de tela da Aula 9 dá o acabamento.

## Prática

1. Crie o modo `Estrada` no Caramelo Kart com um componente `PistaFalsa3D`.
2. Gere 500 segmentos: retas, curvas suaves para os dois lados e duas colinas.
3. FAÇA: complete a projeção e o desenho dos trapézios do fundo para a frente.
4. FAÇA: acumule a curva dos segmentos e empurre o carro para fora nas curvas.
5. Ponha árvores e placas presas a segmentos, escaladas pela projeção.
6. Desenhe o kart visto de trás (sprite novo no Ateliê) no centro de baixo da tela.

## Arquivos do exercício

- [`lib/estrada/pista_falsa_3d.dart`](exercicio/lib/estrada/pista_falsa_3d.dart)

## Pronto quando

- [ ] A estrada aparece em perspectiva, com faixas alternando e sensação de velocidade
- [ ] Curvas viram a estrada e empurram o carro para fora
- [ ] Colinas escondem a estrada atrás do topo
- [ ] Árvores e placas crescem ao se aproximar

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

