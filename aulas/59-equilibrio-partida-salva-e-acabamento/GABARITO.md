# Gabarito da Aula 59

## porCarta

```dart
for (final c in todas) {
    final com = resultados.where((r) => r.baralho.contains(c)).toList();
    final sem = resultados.where((r) => !r.baralho.contains(c)).toList();
    if (com.isEmpty || sem.isEmpty) continue;
    double taxa(List<({Set<String> baralho, bool venceu})> l) => l.where((r) => r.venceu).length / l.length;
    linhas.add(Linha(c, taxa(com), taxa(sem)));
  }
```

## Jogador automático (turno)

```dart
Future<void> jogarTurno(Combate c) async {
  final perigo = c.inimigos.where((i) => i.vivo).fold<int>(0, (s, i) => s + i.valorMostrado(c.caramelo) * i.proxima.vezes);
  final mao = [...c.pilhas.mao];
  // 1. defesa barata até cobrir o perigo
  for (final carta in mao.where((x) => x.efeitos.any((e) => e.tipo == TipoEfeito.bloqueio)).toList()
    ..sort((a, b) => a.custo.compareTo(b.custo))) {
    if (c.caramelo.bloqueio >= perigo || c.caramelo.energia < carta.custo) break;
    await c.jogar(carta, c.caramelo);
  }
  // 2. ataques com mais dano por energia
  double danoPorEnergia(Carta x) => x.efeitos.where((e) => e.tipo == TipoEfeito.dano).fold<int>(0, (s, e) => s + e.valor) / max(1, x.custo);
  for (final carta in c.pilhas.mao.where((x) => x.alvo == AlvoCarta.inimigo).toList()
    ..sort((a, b) => danoPorEnergia(b).compareTo(danoPorEnergia(a)))) {
    if (c.caramelo.energia < carta.custo) continue;
    final alvo = c.inimigos.where((i) => i.vivo).reduce((a, b) => a.vida < b.vida ? a : b);
    await c.jogar(carta, alvo);
  }
  await c.encerrarTurno();
}
```
