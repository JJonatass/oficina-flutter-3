// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

import 'carta.dart';

class Pilhas {
  Pilhas(List<Carta> baralho, this.rnd) : compra = [...baralho] {
    embaralhar(compra);
  }

  final Random rnd;
  final List<Carta> compra;
  final mao = <Carta>[], descarte = <Carta>[], exilio = <Carta>[];

  /// Fisher-Yates: troca cada posição i com uma sorteada entre i e o fim.
  void embaralhar(List<Carta> l) {
    // FAÇA
  }

  /// Compra [n] cartas; se a pilha de compra acabar, o descarte é embaralhado e vira compra.
  void comprar(int n) {
    // FAÇA (limite de 10 cartas na mão)
  }

  void fimDoTurno() {
    descarte.addAll(mao);
    mao.clear();
  }
}
