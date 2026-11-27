# Gabarito da Aula 49

## Turbo.passo e sortearItem

```dart
double passo({required bool derrapa, required double velocidade}) {
    if (derrapa && velocidade > 150) {
      derrapando++;
    } else if (derrapando > 0) {
      impulso = switch (nivel) { 2 => 55, 1 => 30, _ => 0 };
      derrapando = 0;
    }
    if (impulso > 0) {
      impulso--;
      return 1.35;
    }
    return 1.0;
  }

Item sortearItem(double posicaoRelativa, Random rnd) {
  const primeiro = [10, 60, 30, 0], meio = [35, 25, 30, 10], ultimo = [40, 5, 20, 35];
  final t = posicaoRelativa.clamp(0.0, 1.0);
  final pesos = List.generate(4, (i) => t < 0.5
      ? primeiro[i] + (meio[i] - primeiro[i]) * (t / 0.5)
      : meio[i] + (ultimo[i] - meio[i]) * ((t - 0.5) / 0.5));
  var r = rnd.nextDouble() * pesos.reduce((a, b) => a + b);
  for (var i = 0; i < 4; i++) {
    if (r < pesos[i]) return Item.values[i];
    r -= pesos[i];
  }
  return Item.ossoTurbo;
}
```
