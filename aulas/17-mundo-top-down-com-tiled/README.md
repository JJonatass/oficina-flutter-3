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


**caramelo_bairro/lib/bairro_game.dart**

```
import 'package:core_game/core_game.dart';
import 'package:flame/collisions.dart';
import 'package:flame/components.dart';
import 'package:flame/game.dart';
import 'package:flame/geometry.dart';
import 'package:flame_tiled/flame_tiled.dart';
import 'package:material_ui/material_ui.dart';

import 'caramelo_top.dart';

class Parede extends PositionComponent {
  Parede({required super.position, required super.size});
  @override
  Future<void> onLoad() async => add(RectangleHitbox(collisionType: CollisionType.passive));
}

class BairroGame extends FlameGame
    with HasCollisionDetection, HasKeyboardHandlerComponents, Sensacao {
  BairroGame() : super(camera: CameraComponent.withFixedResolution(width: 320, height: 180));

  late CarameloTop caramelo;
  late JoystickComponent joystick;

  @override
  Future<void> onLoad() async {
    final mapa = await TiledComponent.load('bairro.tmx', Vector2.all(16));
    await world.add(mapa);

    // FAÇA: para cada objeto da camada 'paredes', adicione uma Parede
    // FAÇA: crie o caramelo no objeto de nome 'caramelo'

    joystick = JoystickComponent(
      knob: CircleComponent(radius: 12, paint: Paint()..color = Colors.white70),
      background: CircleComponent(radius: 30, paint: Paint()..color = Colors.white24),
      margin: const EdgeInsets.only(left: 24, bottom: 24),
    );
    camera.viewport.add(joystick);

    camera.follow(caramelo);
    camera.setBounds(Rectangle.fromLTWH(0, 0, mapa.width, mapa.height), considerViewport: true);
  }
}
```

**caramelo_bairro/lib/caramelo_top.dart**

```
import 'dart:math';

import 'package:flame/collisions.dart';
import 'package:flame/components.dart';
import 'package:flutter/services.dart';

import 'bairro_game.dart';

class CarameloTop extends SpriteAnimationComponent
    with HasGameReference<BairroGame>, KeyboardHandler, CollisionCallbacks {
  CarameloTop({required super.position})
      : super(size: Vector2.all(16), anchor: Anchor.center);

  static const velocidade = 70.0;
  final _teclas = Vector2.zero();
  final _direcao = Vector2.zero();

  @override
  Future<void> onLoad() async {
    animation = await game.loadSpriteAnimation('heroi.png',
        SpriteAnimationData.sequenced(amount: 4, stepTime: 0.12, textureSize: Vector2.all(16)));
    add(RectangleHitbox(position: Vector2(3, 8), size: Vector2(10, 8))); // só os pés
  }

  @override
  bool onKeyEvent(KeyEvent event, Set<LogicalKeyboardKey> k) {
    bool tem(LogicalKeyboardKey a, LogicalKeyboardKey b) => k.contains(a) || k.contains(b);
    _teclas.setValues(
      (tem(LogicalKeyboardKey.arrowRight, LogicalKeyboardKey.keyD) ? 1 : 0) -
          (tem(LogicalKeyboardKey.arrowLeft, LogicalKeyboardKey.keyA) ? 1 : 0).toDouble(),
      (tem(LogicalKeyboardKey.arrowDown, LogicalKeyboardKey.keyS) ? 1 : 0) -
          (tem(LogicalKeyboardKey.arrowUp, LogicalKeyboardKey.keyW) ? 1 : 0).toDouble(),
    );
    return true;
  }

  @override
  void update(double dt) {
    super.update(dt);
    // FAÇA: _direcao = joystick (se mexido) ou teclas, normalizada
    // FAÇA: ande, vire o sprite para o lado certo e anime só quando anda
    // FAÇA: priority = position.y.toInt()
  }

  @override
  void onCollision(Set<Vector2> pontos, PositionComponent other) {
    super.onCollision(pontos, other);
    // FAÇA: se other é Parede, empurre para fora pelo eixo de menor sobreposição
  }
}
```

## Pronto quando

- [ ] O bairro do Tiled aparece e a câmera fica dentro do mapa
- [ ] O caramelo anda em 8 direções com a mesma velocidade na diagonal
- [ ] Ele não atravessa paredes e desliza ao encostar de lado
- [ ] Passa atrás e na frente dos vizinhos conforme a altura
- [ ] Dá para jogar com o joystick no celular

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

