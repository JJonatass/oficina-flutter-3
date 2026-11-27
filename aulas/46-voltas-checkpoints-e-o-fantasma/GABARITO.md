# Gabarito da Aula 46

## Voltas.passou e fantasma

```dart
void passou(int n) {
    if (n == ultimo + 1 && n < totalCheckpoints) {
      ultimo = n;
      return;
    }
    if (n == 0 && ultimo == totalCheckpoints - 1) {
      volta++;
      if (melhor == null || quadros < melhor!) {
        melhor = quadros;
        fantasma = List.of(gravacao);
      }
      quadros = 0;
      gravacao.clear();
      ultimo = 0;
    }
  }

// Fantasma: um SpriteComponent com opacity 0.4.
// A cada passo da corrida: final i = voltas.quadros; se i < fantasma.length,
//   fantasmaComp.position.setValues(fantasma[i][0], fantasma[i][1]); fantasmaComp.angle = fantasma[i][2];
// Na largada, a chegada conta como checkpoint 0 já passado: ultimo começa em 0 depois da primeira passagem.
```
