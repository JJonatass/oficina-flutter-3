# Gabarito da Aula 62

## adicionar, mover e dividir

```dart
int adicionar(Pilha nova) {
    var resto = nova.qtd;
    for (final p in espacos) {
      if (resto == 0) break;
      if (p != null && p.combina(nova) && p.qtd < p.item.pilhaMax) {
        final cabe = (p.item.pilhaMax - p.qtd).clamp(0, resto);
        p.qtd += cabe;
        resto -= cabe;
      }
    }
    for (var i = 0; i < espacos.length && resto > 0; i++) {
      if (espacos[i] == null) {
        final q = resto.clamp(0, nova.item.pilhaMax);
        espacos[i] = Pilha(nova.item, q, qualidade: nova.qualidade);
        resto -= q;
      }
    }
    return resto;
  }

  void mover(int de, int para) {
    final a = espacos[de], b = espacos[para];
    if (a == null || de == para) return;
    if (b != null && b.combina(a)) {
      final cabe = (b.item.pilhaMax - b.qtd).clamp(0, a.qtd);
      b.qtd += cabe;
      a.qtd -= cabe;
      if (a.qtd == 0) espacos[de] = null;
    } else {
      espacos[de] = b;
      espacos[para] = a;
    }
  }

  void dividir(int i) {
    final p = espacos[i];
    if (p == null || p.qtd < 2) return;
    final vazio = espacos.indexOf(null);
    if (vazio < 0) return;
    final metade = p.qtd ~/ 2;
    p.qtd -= metade;
    espacos[vazio] = Pilha(p.item, metade, qualidade: p.qualidade);
  }
```
