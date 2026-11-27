// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame/components.dart';

class Caminho {
  Caminho(this.pontos) {
    for (var i = 0; i < pontos.length - 1; i++) {
      trechos.add(pontos[i].distanceTo(pontos[i + 1]));
    }
    total = trechos.fold(0, (a, b) => a + b);
  }
  final List<Vector2> pontos;
  final trechos = <double>[];
  late final double total;

  /// Posição a [progresso] pixels do começo (presa entre 0 e total).
  Vector2 posicaoEm(double progresso) {
    // FAÇA: percorre os trechos descontando o comprimento até achar o trecho; interpola
    return pontos.first.clone();
  }
}
