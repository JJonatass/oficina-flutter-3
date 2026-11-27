# Gabarito da Aula 78

## cantoMorto e resolver

```dart
bool cantoMorto(Fase f, Point<int> caixa) {
  if (f.marcas.contains(caixa)) return false;
  bool p(int dx, int dy) => f.paredes.contains(Point(caixa.x + dx, caixa.y + dy));
  return (p(0, -1) || p(0, 1)) && (p(-1, 0) || p(1, 0));
}

List<Point<int>>? resolver(Fase f, Estado inicio, {int limite = 200000}) {
  final fila = Queue<Estado>()..add(inicio);
  final veioDe = <Estado, (Estado, Point<int>)?>{inicio: null};
  while (fila.isNotEmpty && veioDe.length < limite) {
    final e = fila.removeFirst();
    if (e.resolvido(f)) {
      final caminho = <Point<int>>[];
      var atual = e;
      while (veioDe[atual] != null) {
        final (ant, d) = veioDe[atual]!;
        caminho.add(d);
        atual = ant;
      }
      return caminho.reversed.toList();
    }
    for (final d in direcoes) {
      final r = e.mover(f, d);
      if (r == null) continue;
      final (novo, empurrou) = r;
      if (veioDe.containsKey(novo)) continue;
      if (empurrou && cantoMorto(f, novo.caramelo + d)) continue;   // a caixa empurrada foi para lá
      veioDe[novo] = (e, d);
      fila.add(novo);
    }
  }
  return null;
}
// Gerador: puxar = caramelo anda de c para c-d e, se havia caixa em c+d, ela vai para c.
```
