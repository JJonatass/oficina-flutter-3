// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame/collisions.dart';
import 'package:flame/components.dart';
import 'package:flutter/services.dart';

import '../caramelo_game.dart';
import 'osso.dart';
import 'plataforma.dart';

enum EstadoCaramelo { parado, correndo, pulando }

class Caramelo extends SpriteAnimationGroupComponent<EstadoCaramelo>
    with HasGameReference<CarameloGame>, KeyboardHandler, CollisionCallbacks {
  Caramelo({required super.position})
      : super(size: Vector2.all(16), anchor: Anchor.bottomCenter, priority: 10);

  static const gravidade = 600.0;
  static const velocidadeMax = 90.0;
  static const forcaPulo = 260.0;

  final velocidade = Vector2.zero();
  int direcao = 0;
  bool querPular = false;
  bool noChao = false;

  @override
  Future<void> onLoad() async {
    final quadro = Vector2.all(16);
    animations = {
      EstadoCaramelo.parado: await game.loadSpriteAnimation('caramelo_sentado.png',
          SpriteAnimationData.sequenced(amount: 2, stepTime: 0.4, textureSize: quadro)),
      EstadoCaramelo.correndo: await game.loadSpriteAnimation('heroi.png',
          SpriteAnimationData.sequenced(amount: 4, stepTime: 0.1, textureSize: quadro)),
      EstadoCaramelo.pulando: await game.loadSpriteAnimation('caramelo_pulo.png',
          SpriteAnimationData.sequenced(amount: 1, stepTime: 1, textureSize: quadro)),
    };
    current = EstadoCaramelo.parado;
    add(RectangleHitbox(position: Vector2(2, 2), size: Vector2(12, 14)));
  }

  @override
  bool onKeyEvent(KeyEvent event, Set<LogicalKeyboardKey> keysPressed) {
    // FAÇA: calcule direcao (-1, 0 ou 1) e marque querPular
    return true;
  }

  @override
  void update(double dt) {
    super.update(dt);
    velocidade.x = direcao * velocidadeMax;
    if (querPular && noChao) velocidade.y = -forcaPulo;
    querPular = false;
    velocidade.y = (velocidade.y + gravidade * dt).clamp(-forcaPulo, 400);

    current = !noChao
        ? EstadoCaramelo.pulando
        : (direcao == 0 ? EstadoCaramelo.parado : EstadoCaramelo.correndo);

    noChao = false; // o onCollision liga de novo se ainda estiver apoiado
    position += velocidade * dt;

    if ((direcao < 0 && scale.x > 0) || (direcao > 0 && scale.x < 0)) {
      flipHorizontally();
    }
  }

  @override
  void onCollision(Set<Vector2> pontos, PositionComponent other) {
    super.onCollision(pontos, other);
    // FAÇA: se other é Plataforma e o caramelo está caindo com os pés
    // a menos de 8 px do topo, coloque-o em cima e marque noChao
  }

  @override
  void onCollisionStart(Set<Vector2> pontos, PositionComponent other) {
    super.onCollisionStart(pontos, other);
    // FAÇA: se other é Osso, remova o osso
  }
}
