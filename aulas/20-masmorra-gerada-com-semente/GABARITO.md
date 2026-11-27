# Gabarito da Aula 20

## lib/geracao/masmorra.dart (trechos)

```dart
while (salas.length < total) {
    final (dx, dy) = _dirs[rnd.nextInt(4)];
    atual = (atual.$1 + dx, atual.$2 + dy);
    salas.add(atual);
  }

  final dist = <Pos, int>{(0, 0): 0};
  final fila = Queue<Pos>()..add((0, 0));
  var chefe = (0, 0);
  while (fila.isNotEmpty) {
    final s = fila.removeFirst();
    if (dist[s]! > dist[chefe]!) chefe = s;
    for (final (dx, dy) in _dirs) {
      final v = (s.$1 + dx, s.$2 + dy);
      if (salas.contains(v) && !dist.containsKey(v)) {
        dist[v] = dist[s]! + 1;
        fila.add(v);
      }
    }
  }
```

## test/masmorra_test.dart

```dart
void main() {
  test('mesma semente, mesma masmorra', () {
    final a = gerarMasmorra(42), b = gerarMasmorra(42);
    expect(a.salas, b.salas);
    expect(a.chefe, b.chefe);
  });

  test('chefe longe do início e total certo', () {
    for (var s = 0; s < 50; s++) {
      final m = gerarMasmorra(s);
      expect(m.salas.length, 9);
      expect(m.chefe, isNot((0, 0)));
    }
  });
}
```

## Montagem de uma sala

```dart
void montarSala(Masmorra m, Pos s) {
  final origem = Vector2(s.$1 * 11 * 16.0, s.$2 * 9 * 16.0);
  final linhas = [...moldes[m.moldes[s]!]].map((l) => l.split('')).toList();
  if (m.temPorta(s, (s.$1, s.$2 - 1))) linhas[0][5] = '.';
  if (m.temPorta(s, (s.$1, s.$2 + 1))) linhas[8][5] = '.';
  if (m.temPorta(s, (s.$1 - 1, s.$2))) linhas[4][0] = '.';
  if (m.temPorta(s, (s.$1 + 1, s.$2))) linhas[4][10] = '.';
  for (var y = 0; y < 9; y++) {
    for (var x = 0; x < 11; x++) {
      final p = origem + Vector2(x * 16.0, y * 16.0);
      switch (linhas[y][x]) {
        case '#': world.add(Parede(position: p, size: Vector2.all(16)));
        case 'g': if (s != (0, 0)) world.add(Gato(position: p + Vector2.all(8)));
      }
    }
  }
}
```
