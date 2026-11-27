# Gabarito da Aula 45

## Kart.passo

```dart
void passo({required bool acelera, required bool freia, required double volante, required bool derrapa}) {
    const dt = 1 / 60;
    final frente = Vector2(cos(angulo), sin(angulo));
    final lado = Vector2(-frente.y, frente.x);
    var vFrente = velocidade.dot(frente);
    var vLado = velocidade.dot(lado);

    if (acelera) vFrente += aceleracao * dt;
    if (freia) vFrente -= (vFrente > 0 ? freio : re) * dt;
    vFrente *= 1 - piso.atrito * dt;
    vFrente = vFrente.clamp(-re, piso.velMax);

    vLado *= derrapa ? 0.96 : piso.aderencia;

    final fator = (vFrente.abs() / 330).clamp(0.0, 1.0);
    angulo += volante * giroMax * fator * vFrente.sign * (derrapa ? 1.4 : 1.0) * dt;

    velocidade
      ..setFrom(frente * vFrente)
      ..addScaled(lado, vLado);
    position.addScaled(velocidade, dt);
    angle = angulo;
  }

// Piso: a cada passo, pegue o bloco da camada 'fundo' embaixo do kart
// (x ~/ bloco, y ~/ bloco), leia o nome no tileset e escolha pisos[nome] ?? pisos['asfalto'].
// Muro (sólido): desfaça o movimento do passo e inverta a velocidade × 0,4 (quique).
```
