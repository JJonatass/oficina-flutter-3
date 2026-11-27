# Gabarito da Aula 68

## dano, envenenar e update

```dart
int dano(int base, TipoDano tipo, Armadura armadura) =>
      (base * tabelaDano[tipo]![armadura]!).round();

  void envenenar(Veneno v) {
    if (venenos.length >= maxVenenos) {
      venenos.sort((a, b) => a.restante.compareTo(b.restante));
      venenos.removeAt(0);
    }
    venenos.add(v);
  }

  (double, double) update(double dt) {
    for (final l in lentidoes) { l.restante -= dt; }
    for (final v in venenos) { v.restante -= dt; }
    lentidoes.removeWhere((l) => l.restante <= 0);
    venenos.removeWhere((v) => v.restante <= 0);
    final maior = lentidoes.fold<double>(0, (m, l) => l.fracao > m ? l.fracao : m);
    final veneno = venenos.fold<double>(0, (s, v) => s + v.danoPorSegundo) * dt;
    return (1 - maior, veneno);
  }
// No inimigo: final (fator, v) = estados.update(dt); progresso += velocidadeBase * fator * dt; vida -= v;
```
