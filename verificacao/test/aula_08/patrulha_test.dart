import 'package:verificacao/aula_08/comportamentos/patrulha.dart';
import 'package:flame/components.dart';
import 'package:flame_behaviors/flame_behaviors.dart';
import 'package:flame_test/flame_test.dart';
import 'package:flutter_test/flutter_test.dart';

/// PositionedEntity é abstrata: esta subclasse mínima só recebe os comportamentos.
class EntidadeTeste extends PositionedEntity {
  EntidadeTeste({super.position, super.size, super.behaviors});
}

void main() {
  testWithFlameGame('anda para a direita', (game) async {
    final e = EntidadeTeste(
      position: Vector2(100, 0),
      size: Vector2.all(16),
      behaviors: [PatrulhaBehavior(distancia: 30, velocidade: 30)],
    );
    game.world.add(e);
    await game.ready();
    game.update(0.5);
    expect(e.position.x, closeTo(115, 0.01));
  });

  testWithFlameGame('vira ao chegar na distância', (game) async {
    // FAÇA: avance até passar de 130 e confira que volta para a esquerda
  });
}
