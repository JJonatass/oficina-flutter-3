// Copiado de uma aula anterior do mesmo projeto.
import 'package:material_ui/material_ui.dart';

import '../mundo/salas.dart';

class PintorMapa extends CustomPainter {
  PintorMapa({required this.salas, required this.visitadas, required this.atual,
      required this.piscando, this.celula = 28});

  final Map<String, SalaNoMapa> salas;   // nome -> retângulo na grade (x, y, largura, altura em células)
  final Set<String> visitadas;
  final String atual;
  final bool piscando;
  final double celula;

  @override
  void paint(Canvas canvas, Size size) {
    for (final e in salas.entries) {
      if (!visitadas.contains(e.key)) continue;
      // FAÇA: retângulo da sala (fundo escuro, borda clara); a atual em amarelo quando piscando
      // FAÇA: traços nas portas (cor de alerta se a porta exige habilidade que falta)
    }
  }

  @override
  bool shouldRepaint(PintorMapa old) =>
      old.visitadas.length != visitadas.length || old.atual != atual || old.piscando != piscando;
}

class SalaNoMapa {
  const SalaNoMapa(this.x, this.y, this.largura, this.altura);
  final int x, y, largura, altura;
}
