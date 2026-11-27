// Copiado de uma aula anterior do mesmo projeto.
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
