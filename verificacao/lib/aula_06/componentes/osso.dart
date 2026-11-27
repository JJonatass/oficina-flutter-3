// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

import 'package:flame/components.dart';
import '../caramelo_game.dart';

class Osso extends SpriteAnimationComponent with HasGameReference<CarameloGame> {
  Osso({required super.position}) : super(size: Vector2.all(16));

  double _tempo = 0;
  late final double _yBase = position.y;

  @override
  Future<void> onLoad() async {
    // FAÇA: carregue osso.png com 6 quadros de 16×16
  }

  @override
  void update(double dt) {
    super.update(dt);
    // FAÇA: faça o osso subir e descer 2 pixels com sin()
  }
}
