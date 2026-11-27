# Gabarito da Aula 76

## gravidade, preencher e acharJogada

```dart
void gravidade() {
    for (var c = 0; c < n; c++) {
      var escrever = n - 1;
      for (var l = n - 1; l >= 0; l--) {
        final v = grade[l][c];
        if (v != null) {
          grade[l][c] = null;
          grade[escrever][c] = v;
          escrever--;
        }
      }
    }
  }

  void preencher() {
    for (var l = 0; l < n; l++) {
      for (var c = 0; c < n; c++) {
        grade[l][c] ??= rnd.nextInt(tipos);
      }
    }
  }

  (Point<int>, Point<int>)? acharJogada() {
    for (var l = 0; l < n; l++) {
      for (var c = 0; c < n; c++) {
        final a = Point(c, l);
        for (final b in [Point(c + 1, l), Point(c, l + 1)]) {
          if (b.x >= n || b.y >= n) continue;
          trocar(a, b);
          final ok = combinacoes().isNotEmpty;
          trocar(a, b);
          if (ok) return (a, b);
        }
      }
    }
    return null;
  }
// Laço: var nivel = 1; while ((m = combinacoes()).isNotEmpty) { remover(m, nivel); await anim; gravidade(); preencher(); await anim; nivel++; }
```
