# Gabarito da Aula 1

## lib/caramelo_game.dart (trecho)

```dart
@override
  Color backgroundColor() => const Color(0xFFFFC98B); // pôr do sol

  @override
  Future<void> onLoad() async {
    camera.viewfinder.anchor = Anchor.topLeft;
    // ...
    world.add(TextComponent(text: 'Caramelo Corre: a fuga', position: Vector2(8, 8)));
  }
// A cor do céu muda com hot reload, porque backgroundColor() é chamado a cada quadro.
// O texto só muda com hot restart (R), porque é criado dentro do onLoad.
```
