# Gabarito da Aula 17

## bairro_game.dart (onLoad)

```dart
final paredes = mapa.tileMap.getLayer<ObjectGroup>('paredes')!;
    for (final o in paredes.objects) {
      await world.add(Parede(position: Vector2(o.x, o.y), size: Vector2(o.width, o.height)));
    }

    final objetos = mapa.tileMap.getLayer<ObjectGroup>('objetos')!;
    final inicio = objetos.objects.firstWhere((o) => o.name == 'caramelo');
    caramelo = CarameloTop(position: Vector2(inicio.x, inicio.y));
    await world.add(caramelo);
```

## caramelo_top.dart (update e onCollision)

```dart
@override
  void update(double dt) {
    super.update(dt);
    if (!game.joystick.delta.isZero()) {
      _direcao.setFrom(game.joystick.relativeDelta);
    } else {
      _direcao.setFrom(_teclas);
    }
    if (_direcao.length2 > 1) _direcao.normalize();

    position.addScaled(_direcao, velocidade * dt);
    if ((_direcao.x < 0 && scale.x > 0) || (_direcao.x > 0 && scale.x < 0)) flipHorizontally();
    playing = !_direcao.isZero();
    priority = position.y.toInt();
  }

  @override
  void onCollision(Set<Vector2> pontos, PositionComponent other) {
    super.onCollision(pontos, other);
    if (other is! Parede) return;
    final a = children.whereType<RectangleHitbox>().first.toAbsoluteRect();
    final b = other.toRect();
    final dx = min(a.right - b.left, b.right - a.left);
    final dy = min(a.bottom - b.top, b.bottom - a.top);
    if (dx < dy) {
      position.x += a.center.dx < b.center.dx ? -dx : dx;
    } else {
      position.y += a.center.dy < b.center.dy ? -dy : dy;
    }
  }
```
