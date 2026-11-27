# Gabarito da Aula 47

## PilotoIa.decidir

```dart
({bool acelera, bool freia, double volante, bool derrapa}) decidir(double elastico) {
    if (kart.position.distanceTo(linha[alvo]) < 70) alvo = (alvo + 1) % linha.length;
    final ponto = linha[alvo];

    final desejado = atan2(ponto.y - kart.position.y, ponto.x - kart.position.x);
    var dif = desejado - kart.angulo;
    while (dif > pi) dif -= 2 * pi;
    while (dif < -pi) dif += 2 * pi;
    final volante = (dif * 2).clamp(-1.0, 1.0);

    Vector2 pt(int k) => linha[(alvo + k) % linha.length];
    final a = p.antecedencia;
    final t1 = pt(a) - pt(a - 1), t2 = pt(a + 1) - pt(a);
    final curva = acos((t1.normalized().dot(t2.normalized())).clamp(-1.0, 1.0));   // 0 = reta
    final segura = 330 * (1 - curva / pi * 0.9) * p.velocidade * elastico;
    final v = kart.velocidade.length;

    return (
      acelera: v < segura,
      freia: v > segura + 40,
      volante: volante,
      derrapa: curva > 0.9 && v > 200,
    );
  }
// O desvio lateral: some p.desvio × (perpendicular do trecho) ao ponto mirado.
// Elástico: 1,08 se a IA está muito atrás do jogador no progresso, 0,92 se muito à frente, 1 no meio.
```
