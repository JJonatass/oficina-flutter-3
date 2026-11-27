# Gabarito da Aula 72

## Emissor.update (disparo)

```dart
var base = mirar ? atan2(ny - ey, nx - ex) : rad(angulo);
    base += rad(_giroAcumulado) + rad(ondaAmplitude) * sin(_t * ondaFrequencia);
    final ab = rad(abertura);
    for (var i = 0; i < balas; i++) {
      double a;
      if (balas == 1) {
        a = base;
      } else if (abertura >= 360) {
        a = base + i * 2 * pi / balas;                 // anel: não repete a primeira na última
      } else {
        a = base - ab / 2 + ab * i / (balas - 1);       // leque
      }
      campo.disparar(ex, ey, cos(a) * velocidade, sin(a) * velocidade, tipo);
    }
    _giroAcumulado += giro;
// Espiral: Emissor(balas: 1, giro: 13, intervalo: 0.03)
// Flor: dois emissores de anel (balas 12, abertura 360) com giro 7 e -7
```
