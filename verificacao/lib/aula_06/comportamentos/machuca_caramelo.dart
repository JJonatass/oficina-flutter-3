// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame/components.dart';
import 'package:flame_behaviors/flame_behaviors.dart';

import '../componentes/caramelo.dart';

class MachucaCarameloBehavior extends CollisionBehavior<Caramelo, PositionedEntity> {
  @override
  void onCollisionStart(Set<Vector2> intersectionPoints, Caramelo other) {
    other.levarDano();
  }
}
