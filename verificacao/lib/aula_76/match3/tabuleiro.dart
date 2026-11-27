// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

class Tabuleiro {
  Tabuleiro(this.n, this.tipos, this.rnd) : grade = List.generate(n, (_) => List<int?>.filled(n, null));
  final int n, tipos;
  final Random rnd;
  final List<List<int?>> grade;      // grade[linha][coluna]

  void sortearInicial() {
    for (var l = 0; l < n; l++) {
      for (var c = 0; c < n; c++) {
        // FAÇA: sorteia um tipo que não forme 3 com as duas à esquerda nem com as duas acima
      }
    }
  }

  /// Todas as casas que fazem parte de linhas ou colunas de 3 ou mais iguais.
  Set<Point<int>> combinacoes() {
    final r = <Point<int>>{};
    // FAÇA
    return r;
  }

  void trocar(Point<int> a, Point<int> b) {
    final t = grade[a.y][a.x];
    grade[a.y][a.x] = grade[b.y][b.x];
    grade[b.y][b.x] = t;
  }

  /// Tenta a troca; se não formar nada, desfaz e devolve false.
  bool tentar(Point<int> a, Point<int> b) {
    if ((a.x - b.x).abs() + (a.y - b.y).abs() != 1) return false;
    trocar(a, b);
    if (combinacoes().isEmpty) {
      trocar(a, b);
      return false;
    }
    return true;
  }
}
