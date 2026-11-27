# Aula 17 · Mundo top-down com Tiled

_O bairro do caramelo desenhado no Tiled e carregado com flame_tiled: paredes, objetos, profundidade por Y e joystick na tela._

Usa: Aula 16, Oficina Flutter 2 · mapas do Tiled

## Teoria

O segundo jogo, **Caramelo no Bairro**, é uma aventura vista de cima: ruas, casas, uma praça, vizinhos para conversar e gatos que perseguem. Sem gravidade, o caramelo anda em 8 direções.

#### Do Tiled para a Flame

Na Oficina 2 você montou mapas no simulador. Aqui o pacote `flame_tiled` lê o `.tmx` do editor Tiled de verdade. Por padrão, ele procura os mapas em `assets/tiles/`.

```
final mapa = await TiledComponent.load('bairro.tmx', Vector2.all(16));
world.add(mapa);

final objetos = mapa.tileMap.getLayer<ObjectGroup>('objetos')!;
for (final o in objetos.objects) {
  if (o.name == 'caramelo') { ... }      // posição inicial
}
```

Organize o mapa em camadas com papel claro: **chão** e **casas** (blocos desenhados), **paredes** (retângulos de colisão) e **objetos** (pontos com nome: caramelo, vizinhos, gatos, itens).

#### Profundidade por Y

Visto de cima, quem está mais embaixo na tela deve ser desenhado na frente. A regra é uma linha: `priority = position.y.toInt()` no `update` de cada personagem. Assim o caramelo passa atrás de um vizinho quando está acima dele.

#### Movimento em 8 direções

Somando as teclas, a diagonal vira o vetor (1, 1), de comprimento 1,41: o caramelo andaria 41% mais rápido na diagonal. Normalize o vetor antes de multiplicar pela velocidade. No celular, um `JoystickComponent` no viewport dá a mesma direção pelo `relativeDelta`.

Paredes no top-down são resolvidas empurrando o caramelo para fora pelo lado de menor sobreposição. É a mesma ideia do pouso da Aula 3, nos dois eixos.

## Prática

1. Crie `caramelo_bairro` com `flutter create`, adicione `flame`, `flame_tiled` e o `core_game`.
2. No Tiled, monte um bairro de 40×30 blocos de 16 px com `tiles.png`: camadas chão, casas, paredes (objetos retangulares) e objetos (pontos com nome).
3. Salve em `assets/tiles/` (o .tmx e o tileset) e declare a pasta no pubspec.
4. FAÇA: carregue o mapa, crie uma `Parede` para cada retângulo da camada paredes e o caramelo no ponto caramelo.
5. FAÇA: complete o movimento em 8 direções, a resolução de paredes e a profundidade por Y.
6. Adicione o joystick no viewport e limite a câmera ao tamanho do mapa.

## Arquivos do exercício

- [`caramelo_bairro/lib/bairro_game.dart`](exercicio/caramelo_bairro/lib/bairro_game.dart)
- [`caramelo_bairro/lib/caramelo_top.dart`](exercicio/caramelo_bairro/lib/caramelo_top.dart)

## Pronto quando

- [ ] O bairro do Tiled aparece e a câmera fica dentro do mapa
- [ ] O caramelo anda em 8 direções com a mesma velocidade na diagonal
- [ ] Ele não atravessa paredes e desliza ao encostar de lado
- [ ] Passa atrás e na frente dos vizinhos conforme a altura
- [ ] Dá para jogar com o joystick no celular

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

