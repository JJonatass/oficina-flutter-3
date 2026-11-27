// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

import 'package:flame_behaviors/flame_behaviors.dart';

class OndaBehavior extends Behavior<PositionedEntity> {
  OndaBehavior({this.altura = 10, this.frequencia = 3});

  final double altura;
  final double frequencia;
  double? _yBase;
  double _t = 0;

  @override
  void update(double dt) {
    _yBase ??= parent.position.y;
    _t += dt;
    parent.position.y = _yBase! + sin(_t * frequencia) * altura;
  }
}
// Pombo = PatrulhaBehavior(distancia: 80, velocidade: 40) + OndaBehavior() + MachucaCarameloBehavior()
