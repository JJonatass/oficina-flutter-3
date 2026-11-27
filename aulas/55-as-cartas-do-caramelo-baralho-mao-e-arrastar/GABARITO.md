# Gabarito da Aula 55

## embaralhar e comprar

```dart
void embaralhar(List<Carta> l) {
    for (var i = 0; i < l.length - 1; i++) {
      final j = i + rnd.nextInt(l.length - i);
      final t = l[i];
      l[i] = l[j];
      l[j] = t;
    }
  }

  void comprar(int n) {
    for (var k = 0; k < n; k++) {
      if (mao.length >= 10) return;
      if (compra.isEmpty) {
        if (descarte.isEmpty) return;
        compra.addAll(descarte);
        descarte.clear();
        embaralhar(compra);
      }
      mao.add(compra.removeLast());
    }
  }
```

## Mao.build (leque)

```dart
for (var i = 0; i < n; i++)
          Builder(builder: (context) {
            final t = n == 1 ? 0.0 : i / (n - 1) - 0.5;
            final espaco = min(130.0, (largura - 160) / max(n - 1, 1));
            final centro = largura / 2;
            return AnimatedPositioned(
              key: ValueKey(cartas[i].id),        // cada carta tem um id único
              duration: const Duration(milliseconds: 250),
              curve: Curves.easeOutCubic,
              left: centro + (i - (n - 1) / 2) * espaco - 70,
              top: 20 + t * t * 80,
              child: AnimatedRotation(
                turns: t * 0.35 / (2 * pi),
                duration: const Duration(milliseconds: 250),
                child: CartaArrastavel(carta: cartas[i]),
              ),
            );
          }),

// CartaArrastavel: Draggable<Carta>(data: carta, feedback: CartaWidget(carta, escala: 1.15),
//   childWhenDragging: Opacity(opacity: 0.25, child: CartaWidget(carta)), child: CartaWidget(carta))
// Inimigo: DragTarget<Carta>(onWillAcceptWithDetails: (d) => d.data.alvo == AlvoCarta.inimigo, onAcceptWithDetails: ...)
```
