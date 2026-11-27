# Gabarito da Aula 41

## mundoCompletavel

```dart
while (true) {
    final visitadas = <String>{inicio};
    final fila = Queue<String>()..add(inicio);
    while (fila.isNotEmpty) {
      final s = fila.removeFirst();
      for (final l in ligacoes) {
        // portas funcionam nos dois sentidos com a mesma exigência
        final outra = l.de == s ? l.para : (l.para == s ? l.de : null);
        if (outra == null || visitadas.contains(outra)) continue;
        if (l.exige != null && !habilidades.contains(l.exige)) continue;
        visitadas.add(outra);
        fila.add(outra);
      }
    }
    alcancadas = visitadas;
    final novas = alcancadas.map((s) => habilidadeNaSala[s]).whereType<String>().toSet()
        .difference(habilidades);
    if (novas.isEmpty) break;
    habilidades.addAll(novas);
  }
```

## Pulo duplo e corrida rápida

```dart
int _pulosNoAr = 0;
int _dash = 0;               // quadros restantes da corrida rápida
int _recargaDash = 0;

// no update, depois do pulo normal:
if (noChao) _pulosNoAr = 0;
if (querPularDeNovo && !noChao && habilidades.contains('pulo_duplo') && _pulosNoAr == 0) {
  velocidade.y = -b(14);
  _pulosNoAr = 1;
}
if (apertouDash && habilidades.contains('dash') && _recargaDash <= 0) {
  _dash = 10;                           // ~0,17 s
  _recargaDash = 40;
}
if (_dash > 0) {
  _dash--;
  velocidade.setValues(scale.x.sign * b(16), 0);   // reto, sem gravidade
} else {
  velocidade.y += gravidade * dt;
}
_recargaDash--;
```
