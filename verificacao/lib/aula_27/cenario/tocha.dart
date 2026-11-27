// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';
import 'dart:ui';

import 'package:verificacao/aula_27/core_game/core_game.dart';
import 'package:flame/components.dart';

class Tocha extends SpriteComponent with HasGameReference, FonteDeLuz {
  Tocha({required super.position}) : super(size: Vector2.all(16), anchor: Anchor.bottomCenter);

  double _t = Random().nextDouble() * 10;  // cada tocha começa num ponto da onda

  @override
  Future<void> onLoad() async {
    sprite = await Sprite.load('tiles.png', srcPosition: Vector2(48, 32), srcSize: Vector2.all(16));
    corLuz = const Color(0xFFFF8A33);
  }

  @override
  void update(double dt) {
    super.update(dt);
    _t += dt;
    // FAÇA: raioLuz tremulando entre ~55 e ~65
  }
}
