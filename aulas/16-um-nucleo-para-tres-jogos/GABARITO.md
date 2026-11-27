# Gabarito da Aula 16

## core_game/lib/src/sensacao.dart

```dart
mixin Sensacao on FlameGame {
  double _congelado = 0;

  void congelar(double segundos) => _congelado = segundos;

  void tremer({double forca = 3}) {
    camera.viewport.add(MoveEffect.by(
      Vector2(forca, 0),
      EffectController(duration: 0.04, alternate: true, repeatCount: 3),
    ));
  }

  @override
  void update(double dt) {
    if (_congelado > 0) {
      _congelado -= dt;
      return;
    }
    super.update(dt);
  }
}
```

## core_game/lib/src/recordes.dart

```dart
Future<int> ler(String nome) async =>
      (await SharedPreferences.getInstance()).getInt(_chave(nome)) ?? 0;

  Future<bool> salvarSeMelhor(String nome, int valor) async {
    final prefs = await SharedPreferences.getInstance();
    if (valor <= (prefs.getInt(_chave(nome)) ?? 0)) return false;
    await prefs.setInt(_chave(nome), valor);
    return true;
  }
```

## caramelo_corre (uso)

```dart
# pubspec.yaml
dependencies:
  core_game:
    path: ../core_game

// lib/caramelo_game.dart
import 'package:core_game/core_game.dart';

class CarameloGame extends FlameGame
    with HasCollisionDetection, HasKeyboardHandlerComponents, Sensacao { ... }

// no PainelFim
const recordes = Recordes('corre');
recordes.salvarSeMelhor('ossos', ossos);

// core_game/lib/src/efeito_tela.dart
final programa = await FragmentProgram.fromAsset('packages/core_game/shaders/tela.frag');
```
