# Gabarito da Aula 77

## mover, == e hashCode

```dart
(Estado, bool)? mover(Fase f, Point<int> d) {
    final alvo = caramelo + d;
    if (f.paredes.contains(alvo)) return null;
    if (caixas.contains(alvo)) {
      final atras = alvo + d;
      if (f.paredes.contains(atras) || caixas.contains(atras)) return null;
      final novas = {...caixas}..remove(alvo)..add(atras);
      return (Estado(alvo, novas), true);
    }
    return (Estado(alvo, caixas), false);
  }

  @override
  bool operator ==(Object o) =>
      o is Estado && o.caramelo == caramelo && o.caixas.length == caixas.length && o.caixas.containsAll(caixas);

  @override
  int get hashCode => Object.hash(caramelo, Object.hashAllUnordered(caixas));

// Desfazer: pilhaDesfazer.add(atual); atual = novo; pilhaRefazer.clear();
//           desfazer: pilhaRefazer.add(atual); atual = pilhaDesfazer.removeLast();
```
