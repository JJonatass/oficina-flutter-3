# Gabarito da Aula 5

## lib/comportamentos/patrulha.dart (update)

```dart
@override
  void update(double dt) {
    _inicioX ??= parent.position.x;
    parent.position.x += _sentido * velocidade * dt;
    if ((parent.position.x - _inicioX!).abs() >= distancia) {
      _sentido = -_sentido;
      parent.flipHorizontally();
    }
  }
```

## lib/comportamentos/onda.dart

```dart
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
```

## lib/componentes/caramelo.dart (dano)

```dart
double _invencivel = 0;

  void levarDano() {
    if (_invencivel > 0) return;
    _invencivel = 1.0;
    velocidade.y = -180;
    position.x -= 12 * scale.x.sign;   // empurra para trás de onde olha
  }

  // no update:
  if (_invencivel > 0) {
    _invencivel -= dt;
    opacity = (_invencivel * 10).floor().isEven ? 1 : 0.3;  // pisca
  } else {
    opacity = 1;
  }
```
