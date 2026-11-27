// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame/components.dart';
import 'package:flame/effects.dart';
import 'package:flame/game.dart';

mixin Sensacao on FlameGame {
  double _congelado = 0;

  // FAÇA: congelar(segundos) e tremer({forca}) como na Aula 11

  @override
  void update(double dt) {
    // FAÇA: enquanto congelado, só desconte o tempo e não chame super.update
    super.update(dt);
  }
}
