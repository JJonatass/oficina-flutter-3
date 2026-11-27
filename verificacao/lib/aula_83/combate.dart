// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

import 'unidade.dart';

/// Casas entre a e b (sem incluir as pontas) pela reta de Bresenham.
List<Point<int>> linha(Point<int> a, Point<int> b) {
  final r = <Point<int>>[];
  // FAÇA
  return r;
}

bool temVisao(Point<int> a, Point<int> b, bool Function(Point<int>) bloqueiaVisao) =>
    linha(a, b).every((p) => !bloqueiaVisao(p));

class Previsao {
  Previsao(this.dano, this.acerto, this.contraDano, this.contraAcerto, this.temContra);
  final int dano, contraDano;
  final double acerto, contraAcerto;
  final bool temContra;
}

Previsao prever(Unidade atacante, Unidade alvo, int defTerrenoAlvo, int defTerrenoAtacante) {
  // FAÇA: dano e acerto da fórmula; contra-ataque se o alvo sobrevive ao dano e o atacante está no alcance dele
  throw UnimplementedError();
}
