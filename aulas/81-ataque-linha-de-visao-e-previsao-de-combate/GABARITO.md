# Gabarito da Aula 81

## linha e prever

```dart
List<Point<int>> linha(Point<int> a, Point<int> b) {
  final r = <Point<int>>[];
  var x = a.x, y = a.y;
  final dx = (b.x - a.x).abs(), dy = -(b.y - a.y).abs();
  final sx = a.x < b.x ? 1 : -1, sy = a.y < b.y ? 1 : -1;
  var erro = dx + dy;
  while (true) {
    if (x == b.x && y == b.y) break;
    final e2 = 2 * erro;
    if (e2 >= dy) { erro += dy; x += sx; }
    if (e2 <= dx) { erro += dx; y += sy; }
    if (!(x == b.x && y == b.y)) r.add(Point(x, y));
  }
  return r;
}

Previsao prever(Unidade atacante, Unidade alvo, int defTerrenoAlvo, int defTerrenoAtacante) {
  int dano(Unidade a, Unidade d, int def) => max(1, a.ataque - (d.defesa + def));
  double acerto(int def) => (0.9 - 0.1 * def).clamp(0.1, 1.0);
  final d = dano(atacante, alvo, defTerrenoAlvo);
  final dist = (atacante.pos.x - alvo.pos.x).abs() + (atacante.pos.y - alvo.pos.y).abs();
  final temContra = alvo.vida > d && dist >= alvo.alcanceMin && dist <= alvo.alcanceMax;
  return Previsao(d, acerto(defTerrenoAlvo), dano(alvo, atacante, defTerrenoAtacante),
      acerto(defTerrenoAtacante), temContra);
}
// A previsão mostra o pior caso do contra-ataque (supõe que o primeiro golpe acertou).
```
