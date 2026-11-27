# Gabarito da Aula 29

## Caramelo em blocos (plataforma)

```dart
import 'package:core_game/core_game.dart';

class Caramelo extends SpriteAnimationGroupComponent<EstadoCaramelo> ... {
  Caramelo({required super.position})
      : super(size: Vector2.all(bloco), anchor: Anchor.bottomCenter, priority: 10);

  static final gravidade = b(37.5);
  static final velocidadeMax = b(5.625);
  static final forcaPulo = b(16.25);

  // hitbox proporcional
  add(RectangleHitbox(position: Vector2.all(b(0.125)), size: Vector2(b(0.75), b(0.875))));

  // pouso: tolerância de meio bloco
  if (position.y - topo < b(0.5)) { ... }
}

// Jogo
CarameloGame() : super(camera: CameraComponent.withFixedResolution(
    width: larguraTela, height: alturaTela));
```

## Testes em blocos

```dart
testWithFlameGame('patrulha anda 0,94 bloco em meio segundo', (game) async {
  final e = PositionedEntity(position: Vector2(b(6.25), 0), size: Vector2.all(bloco),
      behaviors: [PatrulhaBehavior(distancia: b(1.875), velocidade: b(1.875))]);
  game.world.add(e);
  await game.ready();
  game.update(0.5);
  expect(e.position.x, closeTo(b(6.25) + b(0.9375), 0.01));
});
// Passa com bloco = 16 e continua passando com bloco = 48.
```
