# Gabarito da Aula 3

## lib/componentes/caramelo.dart (métodos)

```dart
@override
  bool onKeyEvent(KeyEvent event, Set<LogicalKeyboardKey> keysPressed) {
    final esq = keysPressed.contains(LogicalKeyboardKey.arrowLeft) ||
        keysPressed.contains(LogicalKeyboardKey.keyA);
    final dir = keysPressed.contains(LogicalKeyboardKey.arrowRight) ||
        keysPressed.contains(LogicalKeyboardKey.keyD);
    direcao = (dir ? 1 : 0) - (esq ? 1 : 0);
    if (event is KeyDownEvent &&
        (event.logicalKey == LogicalKeyboardKey.space ||
            event.logicalKey == LogicalKeyboardKey.arrowUp)) {
      querPular = true;
    }
    return true;
  }

  @override
  void onCollision(Set<Vector2> pontos, PositionComponent other) {
    super.onCollision(pontos, other);
    if (other is Plataforma && velocidade.y >= 0) {
      final topo = other.position.y;
      if (position.y - topo < 8) {
        position.y = topo;
        velocidade.y = 0;
        noChao = true;
      }
    }
  }

  @override
  void onCollisionStart(Set<Vector2> pontos, PositionComponent other) {
    super.onCollisionStart(pontos, other);
    if (other is Osso) other.removeFromParent();
  }
```

## lib/caramelo_game.dart (trecho)

```dart
class CarameloGame extends FlameGame
    with HasCollisionDetection, HasKeyboardHandlerComponents {
  // ...
  late Caramelo caramelo;

  @override
  Future<void> onLoad() async {
    // ... plataformas e ossos
    caramelo = Caramelo(position: Vector2(40, 160));
    await world.add(caramelo);
  }
}
```
