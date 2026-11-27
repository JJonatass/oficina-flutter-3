# Gabarito da Aula 21

## lib/combate/tiro.dart (métodos)

```dart
void reiniciar(Vector2 origem, Vector2 dir) {
    position.setFrom(origem);
    direcao..setFrom(dir)..normalize();
    _vida = 0;
  }

  @override
  void update(double dt) {
    super.update(dt);
    position.addScaled(direcao, velocidade * dt);
    _vida += dt;
    if (_vida > 1.2) game.tiros.devolver(this);
  }

  @override
  void onCollisionStart(Set<Vector2> pontos, PositionComponent other) {
    super.onCollisionStart(pontos, other);
    if (other is Inimigo) other.levarTiro();
    if (other is Parede || other is Inimigo) game.tiros.devolver(this);
  }
```

## Tiro automático no caramelo

```dart
double _recarga = 0;

// no update do caramelo
_recarga -= dt;
if (_recarga <= 0) {
  final alvo = game.world.children.query<Inimigo>().fold<Inimigo?>(null, (melhor, i) =>
      melhor == null || i.position.distanceToSquared(position) <
          melhor.position.distanceToSquared(position) ? i : melhor);
  if (alvo != null && alvo.position.distanceTo(position) < 160) {
    game.atirar(position, alvo.position - position);
    _recarga = 0.35;
  }
}
// query<T>() precisa de world.children.register<Inimigo>() no onLoad do jogo,
// ou use world.children.whereType<Inimigo>() se forem poucos.
```

## lib/combate/ondas.dart

```dart
class Ondas extends Component with HasGameReference<MasmorraGame> {
  int onda = 0;
  double _espera = 2;

  @override
  void update(double dt) {
    _espera -= dt;
    if (_espera > 0 || game.world.children.whereType<Inimigo>().isNotEmpty) return;
    onda++;
    for (var i = 0; i < 4 + 2 * onda; i++) {
      game.world.add(Inimigo(position: game.pontoNaBorda()));
    }
    _espera = 3;
  }
}
```
