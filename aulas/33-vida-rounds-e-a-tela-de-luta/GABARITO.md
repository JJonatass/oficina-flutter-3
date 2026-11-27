# Gabarito da Aula 33

## fimDoRound

```dart
void fimDoRound() {
    if (state.fase != FaseLuta.lutando) return;
    var r1 = state.rounds1, r2 = state.rounds2;
    if (state.vida1 > state.vida2) {
      r1++;
    } else if (state.vida2 > state.vida1) {
      r2++;
    } else {
      r1++;
      r2++;
    }
    final acabou = (r1 >= 2 || r2 >= 2) && r1 != r2;
    emit(state.copyWith(rounds1: r1, rounds2: r2, fase: acabou ? FaseLuta.fimDaLuta : FaseLuta.fimDoRound));
  }
```

## Câmera lenta no LutaGame

```dart
double _lento = 0;       // segundos restantes de câmera lenta

  void nocaute() { _lento = 1.0; tremer(forca: 10); }

  @override
  void update(double dt) {
    super.update(dt);
    final escala = _lento > 0 ? 0.25 : 1.0;
    _lento = (_lento - dt).clamp(0, 1);
    _acumulado += dt * escala;
    while (_acumulado >= passo) { _acumulado -= passo; quadroDeLuta(); }
    // ...
  }
```

## Barra com dano atrasado (widget)

```dart
class BarraVida extends StatefulWidget {
  const BarraVida({super.key, required this.vida, this.espelhada = false});
  final int vida;
  final bool espelhada;
  @override
  State<BarraVida> createState() => _BarraVidaState();
}

class _BarraVidaState extends State<BarraVida> with SingleTickerProviderStateMixin {
  late double _mostrada = widget.vida.toDouble();
  late final Ticker _t = createTicker((_) {
    if (_mostrada > widget.vida) setState(() => _mostrada = (_mostrada - 8).clamp(widget.vida.toDouble(), 1000));
  })..start();

  @override
  void dispose() { _t.dispose(); super.dispose(); }

  @override
  Widget build(BuildContext context) {
    Widget barra(double v, Color c) => FractionallySizedBox(
        alignment: widget.espelhada ? Alignment.centerRight : Alignment.centerLeft,
        widthFactor: v / 1000, child: Container(color: c));
    return Container(
      height: 26,
      decoration: BoxDecoration(color: Colors.black54, border: Border.all(color: Colors.white, width: 3)),
      child: Stack(fit: StackFit.expand, children: [
        barra(_mostrada, Colors.red.shade700),
        barra(widget.vida.toDouble(), Colors.amber),
      ]),
    );
  }
}
// import 'package:flutter/scheduler.dart' para o Ticker.
```
