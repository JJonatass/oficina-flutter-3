# Gabarito da Aula 4

## lib/caramelo_game.dart

```dart
camera.setBounds(Rectangle.fromLTRB(160, 90, larguraFase - 160, 90));

    camera.backdrop.add(SpriteComponent(
      sprite: await loadSprite('ceu.png'),
      size: Vector2(320, 180),
    ));
    // Rectangle vem de: import 'package:flame/geometry.dart';
```

## lib/componentes/caramelo.dart (update)

```dart
if (position.y > 220) {      // caiu no buraco
      position.setValues(40, 160);
      velocidade.setZero();
    }
```
