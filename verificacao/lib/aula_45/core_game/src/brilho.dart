// Copiado de uma aula anterior do mesmo projeto.
import 'dart:collection';
import 'dart:ui';

import 'package:flame/components.dart';
import 'package:flutter/painting.dart';

class Halo extends PositionComponent {
  Halo({this.raio = 10, this.cor = const Color(0xFF66DDFF)}) : super(priority: -1);
  final double raio;
  final Color cor;

  @override
  void render(Canvas canvas) {
    // FAÇA: círculo com gradiente radial e BlendMode.plus no centro do pai
  }
}

class Rastro extends Component with ParentIsA<PositionComponent> {
  Rastro({this.cor = const Color(0xFF66DDFF), this.tamanho = 6});
  final Color cor;
  final int tamanho;
  final _pontos = Queue<Offset>();

  @override
  void update(double dt) {
    // FAÇA: guarde parent.absoluteCenter; mantenha só as últimas [tamanho]
  }

  @override
  void render(Canvas canvas) {
    // Cuidado: o canvas está no espaço do pai. Converta com parent.absoluteToLocal.
    // FAÇA: linhas entre os pontos, cada vez mais transparentes
  }
}
