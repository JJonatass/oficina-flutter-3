// Copiado de uma aula anterior do mesmo projeto.
// Modelo pronto: o desenho da carta e a versão arrastável.
import 'package:flutter/widgets.dart';

import '../regras/carta.dart';

class CartaWidget extends StatelessWidget {
  const CartaWidget(this.carta, {super.key, this.escala = 1});
  final Carta carta;
  final double escala;

  @override
  Widget build(BuildContext context) {
    final ataque = carta.alvo == AlvoCarta.inimigo;
    return Transform.scale(
      scale: escala,
      child: Container(
        width: 140,
        height: 190,
        padding: const EdgeInsets.all(8),
        decoration: BoxDecoration(
          color: const Color(0xFFFFF4E0),
          borderRadius: BorderRadius.circular(12),
          border: Border.all(color: ataque ? const Color(0xFFB4442C) : const Color(0xFF2B6CB0), width: 3),
          boxShadow: const [BoxShadow(color: Color(0x40000000), blurRadius: 6, offset: Offset(0, 3))],
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Container(
              width: 28,
              height: 28,
              alignment: Alignment.center,
              decoration: const BoxDecoration(color: Color(0xFF2B6CB0), shape: BoxShape.circle),
              child: Text('${carta.custo}',
                  style: const TextStyle(color: Color(0xFFFFFFFF), fontWeight: FontWeight.bold)),
            ),
            const SizedBox(height: 8),
            Text(carta.nome,
                style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 16, color: Color(0xFF3A2A1A))),
            const Spacer(),
            Text(ataque ? 'Ataque' : 'Habilidade',
                style: const TextStyle(fontSize: 12, color: Color(0xFF7A6A5A))),
          ],
        ),
      ),
    );
  }
}

class CartaArrastavel extends StatelessWidget {
  const CartaArrastavel({super.key, required this.carta});
  final Carta carta;

  @override
  Widget build(BuildContext context) => Draggable<Carta>(
        data: carta,
        feedback: CartaWidget(carta, escala: 1.15),
        childWhenDragging: Opacity(opacity: 0.25, child: CartaWidget(carta)),
        child: CartaWidget(carta),
      );
}
