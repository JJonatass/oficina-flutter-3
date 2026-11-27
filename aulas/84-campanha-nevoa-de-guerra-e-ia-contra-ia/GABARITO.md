# Gabarito da Aula 84

## ganharExperiencia e visiveis

```dart
int ganharExperiencia(Unidade u, int xp, Taxas t, Random rnd) {
  u.xp += xp;
  var niveis = 0;
  while (u.xp >= 100) {
    u.xp -= 100;
    u.nivel++;
    niveis++;
    if (rnd.nextDouble() < t.vida) u.vidaMax++;
    if (rnd.nextDouble() < t.ataque) u.ataque++;
    if (rnd.nextDouble() < t.defesa) u.defesa++;
    if (rnd.nextDouble() < t.movimento) u.movimento++;
  }
  return niveis;
}

Set<Point<int>> visiveis(Iterable<Unidade> aliados, int largura, int altura,
    bool Function(Point<int> de, Point<int> para) temVisao) {
  final r = <Point<int>>{};
  for (final u in aliados.where((u) => u.vivo)) {
    for (var dy = -u.visao; dy <= u.visao; dy++) {
      for (var dx = -u.visao + dy.abs(); dx <= u.visao - dy.abs(); dx++) {
        final p = Point(u.pos.x + dx, u.pos.y + dy);
        if (p.x < 0 || p.y < 0 || p.x >= largura || p.y >= altura) continue;
        if (temVisao(u.pos, p)) r.add(p);
      }
    }
  }
  return r;
}
// IA com névoa: gerarJogadas só considera inimigos em visiveis(unidadesDosGatos, ...).
```
