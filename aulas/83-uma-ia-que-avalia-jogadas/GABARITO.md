# Gabarito da Aula 83

## gerarJogadas, mapaAmeaca e avaliar

```dart
List<Jogada> gerarJogadas(Batalha b, Unidade u) {
  final r = <Jogada>[];
  for (final casa in b.casasOndePodeParar(u)) {
    r.add(Jogada(u, casa, null));
    for (final inimigo in b.inimigosDe(u)) {
      if (b.podeAtacarDe(u, casa, inimigo)) r.add(Jogada(u, casa, inimigo));
    }
  }
  return r;
}

Map<Point<int>, double> mapaAmeaca(Batalha b, Lado lado) {
  final m = <Point<int>, double>{};
  for (final u in b.unidades.where((u) => u.lado == lado && u.vivo)) {
    final casasAtaque = <Point<int>>{};
    for (final casa in b.casasOndePodeParar(u)) {
      casasAtaque.addAll(b.casasAtacaveisDe(u, casa));
    }
    for (final c in casasAtaque) {
      m[c] = (m[c] ?? 0) + u.ataque.toDouble();
    }
  }
  return m;
}

double avaliar(Batalha b, Jogada j, Pesos p, Map<Point<int>, double> ameaca) {
  var nota = p.terreno * b.defesaTerreno(j.destino) - p.perigo * (ameaca[j.destino] ?? 0);
  final alvo = j.alvo;
  if (alvo != null) {
    final pv = prever(j.unidade.em(j.destino), alvo, b.defesaTerreno(alvo.pos), b.defesaTerreno(j.destino));
    final esperado = pv.dano * pv.acerto;
    final chanceAbate = pv.dano >= alvo.vida ? pv.acerto : 0.0;
    nota += p.dano * esperado + p.abate * chanceAbate + p.alvo * alvo.valor;
    if (pv.temContra) nota -= p.contra * pv.contraDano * pv.contraAcerto * pv.acerto;
  }
  return nota;
}
// Fase inimiga: while (há prontas) { todas as jogadas de todas as prontas; avaliar; executar a maior. }
```
