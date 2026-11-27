# Gabarito da Aula 75

## sortearInicial e combinacoes

```dart
int t;
        do {
          t = rnd.nextInt(tipos);
        } while ((c >= 2 && grade[l][c - 1] == t && grade[l][c - 2] == t) ||
            (l >= 2 && grade[l - 1][c] == t && grade[l - 2][c] == t));
        grade[l][c] = t;

  Set<Point<int>> combinacoes() {
    final r = <Point<int>>{};
    void varrer(int Function(int i, int j) tipoEm, Point<int> Function(int i, int j) casa) {
      for (var i = 0; i < n; i++) {
        var inicio = 0;
        for (var j = 1; j <= n; j++) {
          final quebrou = j == n || tipoEm(i, j) != tipoEm(i, inicio) || tipoEm(i, j) == -1;
          if (quebrou) {
            if (j - inicio >= 3 && tipoEm(i, inicio) != -1) {
              for (var k = inicio; k < j; k++) {
                r.add(casa(i, k));
              }
            }
            inicio = j;
          }
        }
      }
    }
    varrer((l, c) => grade[l][c] ?? -1, (l, c) => Point(c, l));      // linhas
    varrer((c, l) => grade[l][c] ?? -1, (c, l) => Point(c, l));      // colunas
    return r;
  }
```
