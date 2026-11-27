# Gabarito da Aula 12

## Otimizações

```dart
// 1. Osso: o hitbox já é passivo (Aula 2). Confira!
add(CircleHitbox(collisionType: CollisionType.passive));

// 2. Caramelo.update: sem criar Vector2 novo
position.addScaled(velocidade, dt);

// 3. Osso.update: só anima quando está perto da câmera
@override
void update(double dt) {
  final dx = (position.x - game.camera.viewfinder.position.x).abs();
  if (dx > 220) return;          // fora da tela (160 + margem)
  super.update(dt);
  _tempo += dt;
  position.y = _yBase + sin(_tempo * 4) * 2;
}

// 4. FPS na tela
camera.viewport.add(FpsTextComponent(position: Vector2(270, 4)));
```
