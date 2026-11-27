// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

import 'tabuleiro.dart';

extension Cascata on Tabuleiro {
  /// Desce os petiscos em cada coluna para ocupar os buracos (null).
  void gravidade() {
    // FAÇA: para cada coluna, de baixo para cima, um "escritor" desce os não nulos
  }

  void preencher() {
    // FAÇA: sorteia nas casas nulas
  }

  /// Uma troca que forma combinação, ou null se não houver.
  (Point<int>, Point<int>)? acharJogada() {
    // FAÇA: tenta cada casa com a da direita e a de baixo; desfaz depois de testar
    return null;
  }
}
