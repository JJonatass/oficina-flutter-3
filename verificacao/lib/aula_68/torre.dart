// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

import 'package:flame/components.dart';

import 'inimigo.dart';

enum Estrategia { primeiro, ultimo, maisForte, maisPerto }

class Torre extends PositionComponent {
  Torre({required this.alcance, required this.tirosPorSegundo, required this.giroPorSegundo});
  final double alcance, tirosPorSegundo, giroPorSegundo;
  Estrategia estrategia = Estrategia.primeiro;
  double recarga = 0;
  double mira = 0;                 // ângulo atual do canhão

  Inimigo? escolherAlvo(Iterable<Inimigo> inimigos) {
    // FAÇA: filtra vivos no alcance (distância ao quadrado) e escolhe pela estratégia
    return null;
  }

  /// Gira em direção ao alvo e devolve true se pode atirar neste quadro.
  bool mirarEAtirar(Inimigo alvo, double dt) {
    // FAÇA: ângulo desejado; diferença normalizada entre -pi e pi; gira no máximo giroPorSegundo*dt;
    //       recarga -= dt; atira se recarga <= 0 e diferença < 0.1
    return false;
  }
}
