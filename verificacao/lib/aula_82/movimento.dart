// Copiado de uma aula anterior do mesmo projeto.
import 'dart:collection';
import 'dart:math';

class Mapa {
  Mapa(this.largura, this.altura, this.custo);
  final int largura, altura;
  final int? Function(Point<int>) custo;          // null = não passa
}

class Alcance {
  final custo = <Point<int>, int>{};
  final veioDe = <Point<int>, Point<int>>{};
}

/// Casas alcançáveis a partir de [origem] com [movimento] pontos.
/// [bloqueio] devolve true para inimigos (não atravessa).
Alcance alcance(Mapa m, Point<int> origem, int movimento, bool Function(Point<int>) bloqueio) {
  final a = Alcance()..custo[origem] = 0;
  final fila = SplayTreeSet<(int, int, int)>((p, q) =>
      p.$1 != q.$1 ? p.$1.compareTo(q.$1) : p.$2 != q.$2 ? p.$2.compareTo(q.$2) : p.$3.compareTo(q.$3));
  fila.add((0, origem.x, origem.y));
  // FAÇA: enquanto houver: tira o de menor custo; para os 4 vizinhos dentro do mapa, passáveis e sem inimigo,
  //       novo = custo + custo do vizinho; se <= movimento e melhor que o conhecido, atualiza e põe na fila
  return a;
}

List<Point<int>> caminho(Alcance a, Point<int> destino) {
  // FAÇA: volta pelo veioDe até a origem e inverte
  return [];
}
