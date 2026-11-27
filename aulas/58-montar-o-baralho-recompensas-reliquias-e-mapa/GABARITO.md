# Gabarito da Aula 58

## gerarMapa (trechos)

```dart
const pesos = {TipoNo.combate: 50, TipoNo.evento: 20, TipoNo.elite: 12, TipoNo.loja: 8, TipoNo.fogueira: 10};
  TipoNo sortear() {
    var r = rnd.nextInt(100);
    for (final e in pesos.entries) {
      if (r < e.value) return e.key;
      r -= e.value;
    }
    return TipoNo.combate;
  }

  for (var a = 1; a < 13; a++) {
    for (final n in andares[a]) {
      n.tipo = sortear();
    }
  }
  for (final n in andares[13]) {
    n.tipo = TipoNo.fogueira;
  }
  andares[14] = [No(14, 1, TipoNo.chefe)];

  for (var a = 0; a < 13; a++) {
    for (final n in andares[a]) {
      n.ligacoes.add(andares[a + 1][n.coluna]);
      if (rnd.nextDouble() < 0.35) {
        final viz = (n.coluna + (rnd.nextBool() ? 1 : -1)).clamp(0, 2);
        final alvo = andares[a + 1][viz];
        if (!n.ligacoes.contains(alvo)) n.ligacoes.add(alvo);
      }
      for (final l in n.ligacoes) {
        if (n.tipo == TipoNo.loja && l.tipo == TipoNo.loja) l.tipo = TipoNo.combate;
      }
    }
  }
  for (final n in andares[13]) {
    n.ligacoes.add(andares[14].first);
  }
// Cruzamentos: ligar a coluna vizinha só quando o vizinho daquele lado não ligou de volta para cá,
// para as linhas não se cruzarem no desenho.
```

## Sorteio de recompensa

```dart
List<Carta> sortearRecompensa(List<Carta Function()> todas, Random rnd) {
  const peso = [60, 32, 8];                     // comum, incomum, rara
  final escolhidas = <Carta>[];
  final nomes = <String>{};
  while (escolhidas.length < 3) {
    final raridade = () { var r = rnd.nextInt(100); for (var i = 0; i < 3; i++) { if (r < peso[i]) return i; r -= peso[i]; } return 0; }();
    final opcoes = todas.map((f) => f()).where((c) => c.raridade == raridade && !nomes.contains(c.nome)).toList();
    if (opcoes.isEmpty) continue;
    final c = opcoes[rnd.nextInt(opcoes.length)];
    nomes.add(c.nome);
    escolhidas.add(c);
  }
  return escolhidas;
}
```
