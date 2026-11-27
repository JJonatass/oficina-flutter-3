# Gabarito da Aula 8

## test/jogo_cubit_test.dart

```dart
test('perder 3 vidas termina o jogo', () {
    final c = JogoCubit();
    c.perderVida();
    c.perderVida();
    expect(c.state.status, StatusJogo.jogando);
    c.perderVida();
    expect(c.state.vidas, 0);
    expect(c.state.status, StatusJogo.perdeu);
  });

  test('depois de perder, chegar não vira vitória', () {
    final c = JogoCubit();
    for (var i = 0; i < 3; i++) {
      c.perderVida();
    }
    c.chegar();
    expect(c.state.status, StatusJogo.perdeu);
  });
```

## test/patrulha_test.dart

```dart
testWithFlameGame('vira ao chegar na distância', (game) async {
    final e = PositionedEntity(
      position: Vector2(100, 0),
      size: Vector2.all(16),
      behaviors: [PatrulhaBehavior(distancia: 30, velocidade: 30)],
    );
    game.world.add(e);
    await game.ready();
    game.update(1.1);              // x = 133: passou de 30 e virou
    final xNaVolta = e.position.x;
    game.update(0.5);
    expect(e.position.x, lessThan(xNaVolta));
    expect(e.scale.x, -1);         // o sprite virou
  });
```
