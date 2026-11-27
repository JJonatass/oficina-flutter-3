// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame/components.dart';

class CurvaBezier {
  CurvaBezier(this.p0, this.p1, this.p2, this.p3, {int amostras = 50}) {
    // FAÇA: pré-calcula 'amostras + 1' pontos com t de 0 a 1 e os comprimentos acumulados
  }
  final Vector2 p0, p1, p2, p3;
  final pontos = <Vector2>[];
  final acumulado = <double>[];
  double get comprimento => acumulado.last;

  Vector2 em(double t) {
    final u = 1 - t;
    return p0 * (u * u * u) + p1 * (3 * u * u * t) + p2 * (3 * u * t * t) + p3 * (t * t * t);
  }

  /// Posição a [d] pixels do começo, com velocidade constante.
  Vector2 porDistancia(double d) {
    // FAÇA: acha o par de amostras em que d cai e interpola
    return p0.clone();
  }
}
