// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame/collisions.dart';
import 'package:flame/components.dart';

import '../masmorra_game.dart';

class Tiro extends SpriteComponent
    with HasGameReference<MasmorraGame>, CollisionCallbacks {
  Tiro() : super(size: Vector2.all(8), anchor: Anchor.center);

  final direcao = Vector2.zero();
  double _vida = 0;
  static const velocidade = 220.0;

  @override
  Future<void> onLoad() async {
    sprite = await game.loadSprite('tiro.png');
    add(CircleHitbox());
  }

  void reiniciar(Vector2 origem, Vector2 dir) {
    // FAÇA: posição, direção normalizada e vida zerada
  }

  @override
  void update(double dt) {
    super.update(dt);
    // FAÇA: ande; depois de 1,2 s, devolva ao pool (game.tiros.devolver(this))
  }

  @override
  void onCollisionStart(Set<Vector2> pontos, PositionComponent other) {
    super.onCollisionStart(pontos, other);
    // FAÇA: em Parede ou inimigo: dano no inimigo (se for) e devolva ao pool
  }
}
