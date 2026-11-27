# Gabarito da Aula 80

## alcance e caminho

```dart
while (fila.isNotEmpty) {
    final (c, x, y) = fila.first;
    fila.remove(fila.first);
    final p = Point(x, y);
    if (c > a.custo[p]!) continue;
    for (final d in const [Point(1, 0), Point(-1, 0), Point(0, 1), Point(0, -1)]) {
      final v = p + d;
      if (v.x < 0 || v.y < 0 || v.x >= m.largura || v.y >= m.altura) continue;
      final cv = m.custo(v);
      if (cv == null || bloqueio(v)) continue;
      final novo = c + cv;
      if (novo > movimento) continue;
      if (novo < (a.custo[v] ?? 1 << 30)) {
        a.custo[v] = novo;
        a.veioDe[v] = p;
        fila.add((novo, v.x, v.y));
      }
    }
  }

List<Point<int>> caminho(Alcance a, Point<int> destino) {
  final r = <Point<int>>[destino];
  var atual = destino;
  while (a.veioDe.containsKey(atual)) {
    atual = a.veioDe[atual]!;
    r.add(atual);
  }
  return r.reversed.toList();
}
// Casas onde pode PARAR: a.custo.keys sem as ocupadas por aliados (a própria origem pode).
```
