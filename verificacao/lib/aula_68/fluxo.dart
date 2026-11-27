// Copiado de uma aula anterior do mesmo projeto.
import 'dart:collection';
import 'dart:math';

class CampoFluxo {
  CampoFluxo(this.largura, this.altura);
  final int largura, altura;
  late List<int> dist;                       // -1 = inalcançável

  int _i(int x, int y) => y * largura + x;
  int distEm(Point<int> p) => dist[_i(p.x, p.y)];

  /// Busca em largura a partir de [destino], sem passar pelos blocos em [bloqueados].
  void calcular(Point<int> destino, Set<Point<int>> bloqueados) {
    dist = List.filled(largura * altura, -1);
    // FAÇA
  }

  /// Vizinho para onde um inimigo em [p] deve andar (o de menor distância).
  Point<int> proximo(Point<int> p) {
    // FAÇA
    return p;
  }
}

/// Pode construir em [novo] sem fechar a entrada nem prender os inimigos em [ocupados]?
bool podeConstruir(Point<int> novo, CampoFluxo campo, Point<int> destino, Point<int> entrada,
    Set<Point<int>> torres, Iterable<Point<int>> ocupados) {
  // FAÇA: não pode construir sobre inimigos, destino ou entrada;
  //       calcula com a torre nova e confere entrada e cada ocupado; se recusar, restaura o campo
  return false;
}
