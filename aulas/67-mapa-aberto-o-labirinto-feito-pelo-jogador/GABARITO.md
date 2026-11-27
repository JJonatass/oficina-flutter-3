# Gabarito da Aula 67

## calcular, proximo e podeConstruir

```dart
void calcular(Point<int> destino, Set<Point<int>> bloqueados) {
    dist = List.filled(largura * altura, -1);
    final fila = Queue<Point<int>>()..add(destino);
    dist[_i(destino.x, destino.y)] = 0;
    const dirs = [Point(1, 0), Point(-1, 0), Point(0, 1), Point(0, -1)];
    while (fila.isNotEmpty) {
      final p = fila.removeFirst();
      for (final d in dirs) {
        final v = Point(p.x + d.x, p.y + d.y);
        if (v.x < 0 || v.y < 0 || v.x >= largura || v.y >= altura) continue;
        if (bloqueados.contains(v) || dist[_i(v.x, v.y)] != -1) continue;
        dist[_i(v.x, v.y)] = dist[_i(p.x, p.y)] + 1;
        fila.add(v);
      }
    }
  }

  Point<int> proximo(Point<int> p) {
    var melhor = p;
    var melhorD = distEm(p);
    for (final d in const [Point(1, 0), Point(-1, 0), Point(0, 1), Point(0, -1)]) {
      final v = Point(p.x + d.x, p.y + d.y);
      if (v.x < 0 || v.y < 0 || v.x >= largura || v.y >= altura) continue;
      final dv = distEm(v);
      if (dv >= 0 && (melhorD < 0 || dv < melhorD)) {
        melhor = v;
        melhorD = dv;
      }
    }
    return melhor;
  }

bool podeConstruir(Point<int> novo, CampoFluxo campo, Point<int> destino, Point<int> entrada,
    Set<Point<int>> torres, Iterable<Point<int>> ocupados) {
  if (novo == destino || novo == entrada || ocupados.contains(novo) || torres.contains(novo)) return false;
  campo.calcular(destino, {...torres, novo});
  final ok = campo.distEm(entrada) >= 0 && ocupados.every((p) => campo.distEm(p) >= 0);
  if (!ok) campo.calcular(destino, torres);           // restaura o campo anterior
  return ok;
}
```
