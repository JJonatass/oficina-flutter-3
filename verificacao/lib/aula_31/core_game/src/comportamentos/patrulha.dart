// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame_behaviors/flame_behaviors.dart';

class PatrulhaBehavior extends Behavior<PositionedEntity> {
  PatrulhaBehavior({required this.distancia, required this.velocidade});

  final double distancia;
  final double velocidade;
  double? _inicioX;
  int _sentido = 1;

  @override
  void update(double dt) {
    _inicioX ??= parent.position.x;
    // FAÇA: ande no sentido atual; ao passar da distância, inverta e vire o sprite
  }
}
