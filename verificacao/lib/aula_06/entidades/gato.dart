// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame/collisions.dart';
import 'package:flame/components.dart';
import 'package:flame_behaviors/flame_behaviors.dart';

import '../caramelo_game.dart';
import '../comportamentos/machuca_caramelo.dart';
import '../comportamentos/patrulha.dart';

class Gato extends PositionedEntity with HasGameReference<CarameloGame> {
  Gato({required super.position, double distancia = 48})
      : super(
          size: Vector2.all(16),
          anchor: Anchor.bottomCenter,
          behaviors: [
            PatrulhaBehavior(distancia: distancia, velocidade: 30),
            PropagatingCollisionBehavior(RectangleHitbox()),
            MachucaCarameloBehavior(),
          ],
        );

  @override
  Future<void> onLoad() async {
    await add(SpriteAnimationComponent(
      size: size,
      animation: await game.loadSpriteAnimation('gato.png',
          SpriteAnimationData.sequenced(amount: 2, stepTime: 0.3, textureSize: Vector2.all(16))),
    ));
  }
}
