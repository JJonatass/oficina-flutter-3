# Gabarito da Aula 73

## construtor e porDistancia

```dart
CurvaBezier(this.p0, this.p1, this.p2, this.p3, {int amostras = 50}) {
    var soma = 0.0;
    for (var i = 0; i <= amostras; i++) {
      final p = em(i / amostras);
      if (pontos.isNotEmpty) soma += pontos.last.distanceTo(p);
      pontos.add(p);
      acumulado.add(soma);
    }
  }

  Vector2 porDistancia(double d) {
    if (d <= 0) return pontos.first.clone();
    if (d >= comprimento) return pontos.last.clone();
    var i = 1;
    while (acumulado[i] < d) {
      i++;
    }
    final trecho = acumulado[i] - acumulado[i - 1];
    final t = trecho == 0 ? 0.0 : (d - acumulado[i - 1]) / trecho;
    return pontos[i - 1] + (pontos[i] - pontos[i - 1]) * t;
  }
// Formação em V: para o inimigo k, atraso = |k - meio| * 0.25 e deslocamento x = (k - meio) * 36.
```
