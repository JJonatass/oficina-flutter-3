// Copiado de uma aula anterior do mesmo projeto.
import 'dart:ui';

import 'package:flame/components.dart';
import 'package:flutter/painting.dart';

mixin FonteDeLuz on PositionComponent {
  double raioLuz = 60;
  Color corLuz = const Color(0xFFFFD08A);
  double intensidade = 1;     // 0 a 1
}

class CamadaLuz extends Component with HasGameReference {
  CamadaLuz({this.ambiente = const Color(0xE6080614)}) : super(priority: 100000);

  Color ambiente;

  @override
  void render(Canvas canvas) {
    final area = (game as dynamic).camera.visibleWorldRect as Rect;
    final luzes = game.descendants().whereType<FonteDeLuz>();

    // FAÇA 1: saveLayer, retângulo de escuridão, um furo dstOut por luz, restore
    // FAÇA 2: para cada luz, some a cor com BlendMode.plus (alfa ~0.25 × intensidade)
  }
}
