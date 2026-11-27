# Gabarito da Aula 6

## lib/estado/jogo_cubit.dart

```dart
void perderVida() {
    if (state.status != StatusJogo.jogando) return;
    final vidas = state.vidas - 1;
    emit(state.copyWith(
      vidas: vidas,
      status: vidas <= 0 ? StatusJogo.perdeu : null,
    ));
  }

  void chegar() {
    if (state.status == StatusJogo.jogando) {
      emit(state.copyWith(status: StatusJogo.venceu));
    }
  }
```

## lib/componentes/placar.dart

```dart
@override
  Future<void> onLoad() async {
    add(_texto);
    onNewState(bloc.state);
  }

  @override
  void onNewState(JogoEstado state) {
    _texto.text = 'Vidas ${state.vidas}   Ossos ${state.ossos}';
  }
```

## lib/caramelo_game.dart (trecho)

```dart
class CarameloGame extends FlameGame
    with HasCollisionDetection, HasKeyboardHandlerComponents {
  CarameloGame({required this.cubit})
      : super(camera: CameraComponent.withFixedResolution(width: 320, height: 180));

  final JogoCubit cubit;

  @override
  Future<void> onLoad() async {
    caramelo = Caramelo(position: Vector2(40, 160));
    await world.add(FlameBlocProvider<JogoCubit, JogoEstado>.value(
      value: cubit,
      children: [...montarFase(), caramelo, ObservadorFim()],
    ));
    camera.viewport.add(FlameBlocProvider<JogoCubit, JogoEstado>.value(
      value: cubit,
      children: [Placar()],
    ));
    // ... câmera
  }
}

class ObservadorFim extends Component
    with FlameBlocListenable<JogoCubit, JogoEstado>, HasGameReference<CarameloGame> {
  @override
  bool listenWhen(JogoEstado anterior, JogoEstado novo) => anterior.status != novo.status;

  @override
  void onNewState(JogoEstado state) {
    if (state.status == StatusJogo.jogando) return;
    game.camera.viewport.add(TextComponent(
      text: state.status == StatusJogo.venceu ? 'Chegou em casa!' : 'Fim de jogo',
      position: Vector2(160, 90),
      anchor: Anchor.center,
    ));
    game.pauseEngine();
  }
}
```

## lib/componentes/caramelo.dart (trecho)

```dart
class Caramelo extends SpriteAnimationGroupComponent<EstadoCaramelo>
    with HasGameReference<CarameloGame>, KeyboardHandler, CollisionCallbacks,
        FlameBlocReader<JogoCubit, JogoEstado> {
  // ...
  void levarDano() {
    if (_invencivel > 0) return;
    _invencivel = 1.0;
    bloc.perderVida();
    // ... quique
  }

  @override
  void onCollisionStart(Set<Vector2> pontos, PositionComponent other) {
    super.onCollisionStart(pontos, other);
    if (other is Osso) {
      other.removeFromParent();
      bloc.pegarOsso();
    }
  }
}
```
