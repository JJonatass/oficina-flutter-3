# Gabarito da Aula 27

## Usar o código exportado pelo Ateliê

```dart
// caramelo.dart veio no pacote exportado; caramelo.png em assets/images/
import 'caramelo.dart';

class Caramelo extends SpriteAnimationGroupComponent<EstadoCaramelo> ... {
  @override
  Future<void> onLoad() async {
    animations = await carregarCaramelo();
    current = EstadoCaramelo.parado;
    // ...
  }
}
// O enum EstadoCaramelo agora tem as animações do Ateliê:
// parado, andar, correr, pular, atacar, dano.
// Ajuste o update do caramelo para escolher entre elas.
```
