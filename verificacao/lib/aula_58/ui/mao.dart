// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

import 'package:material_ui/material_ui.dart';

import '../regras/carta.dart';
import 'carta_widget.dart';

class Mao extends StatelessWidget {
  const Mao({super.key, required this.cartas, required this.largura});
  final List<Carta> cartas;
  final double largura;

  @override
  Widget build(BuildContext context) {
    final n = cartas.length;
    return SizedBox(
      height: 220,
      child: Stack(clipBehavior: Clip.none, children: [
        for (var i = 0; i < n; i++)
          // FAÇA: AnimatedPositioned + AnimatedRotation para cada carta
          //  - t = n == 1 ? 0 : i / (n - 1) - 0.5        (de -0,5 a 0,5)
          //  - espaço entre cartas = min(130, (largura - 160) / max(n - 1, 1))
          //  - left = centro + (i - (n - 1) / 2) * espaço - 70
          //  - giro = t * 0.35 (radianos)  e  top = 20 + (t * t) * 80 (arco)
          Positioned(left: i * 40.0, top: 20, child: CartaArrastavel(carta: cartas[i])),
      ]),
    );
  }
}
