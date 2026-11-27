// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame/components.dart';

class Voltas {
  Voltas(this.totalCheckpoints);
  final int totalCheckpoints;

  int volta = 0;
  int ultimo = -1;               // último checkpoint válido (-1 = largada)
  int quadros = 0;               // quadros da volta atual
  int? melhor;                   // melhor volta em quadros
  final gravacao = <List<double>>[];      // [x, y, angulo] por quadro
  List<List<double>> fantasma = [];

  void passo(Vector2 pos, double angulo) {
    quadros++;
    gravacao.add([pos.x, pos.y, angulo]);
  }

  /// Chamado quando o kart cruza o checkpoint [n] (a chegada é o checkpoint 0).
  void passou(int n) {
    // FAÇA:
    // - se n é o próximo (ultimo + 1), aceita: ultimo = n
    // - se n == 0 e ultimo == totalCheckpoints - 1: volta completa
    //     volta++; se quadros < melhor (ou não havia melhor): melhor = quadros e fantasma = cópia da gravação
    //     zera quadros, gravacao e ultimo = 0
  }

  static String tempo(int q) {
    final s = q / 60;
    return '${(s ~/ 60)}:${(s % 60).toStringAsFixed(2).padLeft(5, '0')}';
  }
}
