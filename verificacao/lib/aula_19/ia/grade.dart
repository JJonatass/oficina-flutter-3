// Copiado de uma aula anterior do mesmo projeto.
import 'package:collection/collection.dart';

typedef Celula = (int, int); // (x, y)

/// Caminho de [inicio] até [fim], incluindo os dois. Vazio se não houver.
List<Celula> aEstrela(List<List<bool>> parede, Celula inicio, Celula fim) {
  int h(Celula c) => (c.$1 - fim.$1).abs() + (c.$2 - fim.$2).abs();
  final custo = <Celula, int>{inicio: 0};
  final veioDe = <Celula, Celula>{};
  final aberta = HeapPriorityQueue<(int, Celula)>((a, b) => a.$1.compareTo(b.$1))
    ..add((h(inicio), inicio));

  while (aberta.isNotEmpty) {
    final (_, atual) = aberta.removeFirst();
    if (atual == fim) {
      // FAÇA: reconstrua o caminho voltando por veioDe
    }
    for (final (dx, dy) in const [(1, 0), (-1, 0), (0, 1), (0, -1)]) {
      // FAÇA: ignore fora da grade e paredes; se o novo custo for menor, atualize e enfileire
    }
  }
  return [];
}
