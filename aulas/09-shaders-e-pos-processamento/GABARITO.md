# Gabarito da Aula 9

## pubspec.yaml (trecho)

```dart
flutter:
  uses-material-design: true
  assets:
    - assets/images/
  shaders:
    - shaders/tela.frag
```

## lib/caramelo_game.dart (trecho)

```dart
final efeito = EfeitoTela();

  @override
  Future<void> onLoad() async {
    // ...
    camera.postProcess = efeito;
  }

  @override
  void update(double dt) {
    super.update(dt);
    if (efeito.dano > 0) {
      efeito.dano = (efeito.dano - dt * 2).clamp(0.0, 1.0);
    }
  }
```
