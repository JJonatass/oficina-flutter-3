# Gabarito da Aula 69

## gerarOnda

```dart
Map<String, int> gerarOnda(int n, Random rnd) {
  final r = <String, int>{};
  var orcamento = 10 * pow(1.15, n).toDouble();
  if (n % 10 == 0) {
    r['gato_grandao'] = 1;
    orcamento -= 12;
  }
  final liberados = tipos.where((t) => t.liberaNaOnda <= n).toList()..shuffle(rnd);
  final escolhidos = liberados.take(2).toList();
  var i = 0;
  while (escolhidos.isNotEmpty) {
    final t = escolhidos[i % escolhidos.length];
    if (t.ameaca > orcamento) {
      escolhidos.remove(t);                 // não cabe mais; tenta o outro
      continue;
    }
    r[t.nome] = (r[t.nome] ?? 0) + 1;
    orcamento -= t.ameaca;
    i++;
  }
  return r;
}
// Velocidade: acumulado += dt * velocidadeJogo; while (acumulado >= passo) { sim.passo(passo); acumulado -= passo; }
```
