# Gabarito da Aula 65

## posicaoEm e Gerador.update

```dart
Vector2 posicaoEm(double progresso) {
    var resta = progresso.clamp(0, total).toDouble();
    for (var i = 0; i < trechos.length; i++) {
      if (resta <= trechos[i]) {
        final t = trechos[i] == 0 ? 0.0 : resta / trechos[i];
        return pontos[i] + (pontos[i + 1] - pontos[i]) * t;
      }
      resta -= trechos[i];
    }
    return pontos.last.clone();
  }

  void update(double dt) {
    t += dt;
    for (final g in grupos) {
      var n = _soltos[g] ?? 0;
      while (n < g.quantidade && t >= g.atraso + n * g.intervalo) {
        soltar(g.tipo);
        n++;
      }
      _soltos[g] = n;
    }
  }
// Fim da onda: gerador.terminouDeSoltar && nenhum inimigo vivo.
```
