# Gabarito da Aula 61

## Horta (ações e novo dia)

```dart
bool lavrar(Point<int> p) {
    if (!cultivaveis.contains(p) || blocos.containsKey(p)) return false;
    blocos[p] = Bloco();
    return true;
  }

  bool plantar(Point<int> p, Cultura c, Estacao agora) {
    final b = blocos[p];
    if (b == null || b.cultura != null || !c.estacoes.contains(agora)) return false;
    b.cultura = c;
    return true;
  }

  Cultura? colher(Point<int> p) {
    final b = blocos[p];
    if (b == null || !b.pronto) return null;
    final c = b.cultura!;
    if (c.rebrota) {
      b.estagio = c.estagios.length - 1;
      b.diasNoEstagio = c.estagios.last - c.diasParaRebrotar;
    } else {
      b.cultura = null;
      b.estagio = 0;
      b.diasNoEstagio = 0;
    }
    return c;
  }

  void novoDia(Estacao estacao, {required bool chuva}) {
    final remover = <Point<int>>[];
    blocos.forEach((p, b) {
      final c = b.cultura;
      if (c != null && !c.estacoes.contains(estacao)) {
        b.cultura = null;                       // morreu na troca de estação
        b.estagio = 0;
      } else if (c != null && b.regado && !b.pronto) {
        b.diasNoEstagio++;
        if (b.diasNoEstagio >= c.estagios[b.estagio]) {
          b.estagio++;
          b.diasNoEstagio = 0;
        }
      }
      b.regado = false;
      if (b.cultura == null && rnd.nextDouble() < 0.2) remover.add(p);
    });
    remover.forEach(blocos.remove);
    if (chuva) {
      for (final b in blocos.values) {
        b.regado = true;
      }
    }
  }
```
