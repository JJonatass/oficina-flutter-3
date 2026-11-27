# Gabarito da Aula 2

## lib/componentes/plataforma.dart

```dart
@override
  Future<void> onLoad() async {
    add(RectangleHitbox(collisionType: CollisionType.passive));
  }
```

## lib/componentes/osso.dart

```dart
@override
  Future<void> onLoad() async {
    animation = await game.loadSpriteAnimation(
      'osso.png',
      SpriteAnimationData.sequenced(amount: 6, stepTime: 0.1, textureSize: Vector2.all(16)),
    );
    add(CircleHitbox(collisionType: CollisionType.passive));
  }

  @override
  void update(double dt) {
    super.update(dt);
    _tempo += dt;
    position.y = _yBase + sin(_tempo * 4) * 2;
  }
```

## lib/caramelo_game.dart (onLoad)

```dart
@override
  Future<void> onLoad() async {
    camera.viewfinder.anchor = Anchor.topLeft;
    await world.addAll([
      Plataforma(position: Vector2(0, 160), size: Vector2(320, 20)),
      Plataforma(position: Vector2(120, 120), size: Vector2(64, 8)),
      Plataforma(position: Vector2(220, 90), size: Vector2(64, 8)),
      Osso(position: Vector2(144, 100)),
      Osso(position: Vector2(244, 70)),
      Osso(position: Vector2(40, 140)),
    ]);
  }
```
