# Gabarito da Aula 66

## escolherAlvo e mirarEAtirar

```dart
Inimigo? escolherAlvo(Iterable<Inimigo> inimigos) {
    final a2 = alcance * alcance;
    final perto = inimigos.where((i) => i.vivo && i.position.distanceToSquared(position) <= a2).toList();
    if (perto.isEmpty) return null;
    int Function(Inimigo, Inimigo) cmp = switch (estrategia) {
      Estrategia.primeiro => (a, b) => b.progresso.compareTo(a.progresso),
      Estrategia.ultimo => (a, b) => a.progresso.compareTo(b.progresso),
      Estrategia.maisForte => (a, b) => b.vida.compareTo(a.vida),
      Estrategia.maisPerto => (a, b) =>
          a.position.distanceToSquared(position).compareTo(b.position.distanceToSquared(position)),
    };
    perto.sort(cmp);
    return perto.first;
  }

  bool mirarEAtirar(Inimigo alvo, double dt) {
    final d = alvo.position - position;
    final desejado = atan2(d.y, d.x);
    var dif = desejado - mira;
    while (dif > pi) { dif -= 2 * pi; }
    while (dif < -pi) { dif += 2 * pi; }
    final passo = giroPorSegundo * dt;
    mira += dif.clamp(-passo, passo);
    recarga -= dt;
    if (recarga <= 0 && dif.abs() < 0.1) {
      recarga = 1 / tirosPorSegundo;
      return true;
    }
    return false;
  }
// Catapulta: alvoFuturo = caminho.posicaoEm(alvo.progresso + alvo.velocidade * tempoDeVoo).
```
