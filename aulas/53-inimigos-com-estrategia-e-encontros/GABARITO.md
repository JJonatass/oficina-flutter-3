# Gabarito da Aula 53

## decidir e passo

```dart
Acao decidir(Lutador eu, Batalha b) {
    for (final r in regras) {
      if (r.condicao(eu, b)) return r.acao(eu, b, rnd);
    }
    throw StateError('A última regra deve ser sempre verdadeira');
  }

  List<String>? passo() {
    passos++;
    if (passos < 10) return null;
    final chance = min(0.12, 0.01 + 0.005 * (passos - 10));
    if (rnd.nextDouble() >= chance) return null;
    passos = 0;
    final total = tabela.values.reduce((a, b) => a + b);
    var r = rnd.nextInt(total);
    for (final e in tabela.entries) {
      if (r < e.value) return e.key;
      r -= e.value;
    }
    return tabela.keys.last;
  }
```

## Regras do gato de rua

```dart
final regrasGato = [
  Regra((eu, b) => eu.vida < eu.vidaMax * 0.3 && eu.energia >= 4,
      (eu, b, rnd) => UsarHabilidade(eu, [eu], lamberFerida, rnd)),
  Regra((eu, b) => b.herois.any((h) => h.vivo && h.vida < h.vidaMax * 0.25),
      (eu, b, rnd) => Atacar(eu, [b.herois.firstWhere((h) => h.vivo && h.vida < h.vidaMax * 0.25)])),
  Regra((eu, b) => true,
      (eu, b, rnd) {
        final vivos = b.herois.where((h) => h.vivo).toList();
        return Atacar(eu, [vivos[rnd.nextInt(vivos.length)]]);
      }),
];
```
