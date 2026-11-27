// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

import 'batalha.dart';

enum Elemento { normal, agua, som, luz }

class Resultado {
  Resultado(this.dano, {this.critico = false, this.fraqueza = false, this.resistiu = false});
  final int dano;
  final bool critico, fraqueza, resistiu;
}

Resultado calcularDano(Lutador a, Lutador alvo, {double poder = 1.0, Elemento elemento = Elemento.normal,
    required Random rnd}) {
  // FAÇA: base, variação, crítico (5% + sorte/4 %), elemento (alvo.fraquezas / alvo.resistencias),
  //       defesa pela metade se alvo.defendendo, mínimo 1
  return Resultado(1);
}
