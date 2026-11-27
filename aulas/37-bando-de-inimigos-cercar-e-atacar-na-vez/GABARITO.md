# Gabarito da Aula 37

## pedir e vagaPara

```dart
bool pedir(Brigao inimigo, Brigao jogador) {
    final s = _tickets.putIfAbsent(jogador, () => <Brigao>{});
    if (s.contains(inimigo)) return true;
    if (s.length >= maxTickets) return false;
    s.add(inimigo);
    return true;
  }

  Vector2 vagaPara(Brigao inimigo, Brigao jogador, Iterable<Brigao> outros) {
    final livres = vagas(jogador).where((v) => outros
        .where((o) => o != inimigo)
        .every((o) => o.chao.distanceTo(v) > 40)).toList();
    final lista = livres.isEmpty ? vagas(jogador) : livres;
    lista.sort((a, b) => a.distanceTo(inimigo.chao).compareTo(b.distanceTo(inimigo.chao)));
    return lista.first;
  }

// No inimigo, a cada 20 quadros:
//   temTicket = diretor.pedir(this, alvo);
//   alvoDoPasso = temTicket ? alvo.chao (encostar e atacar) : diretor.vagaPara(this, alvo, bando);
// Ao terminar o ataque ou apanhar: diretor.devolver(this).
```
