// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

class Fase {
  Fase(this.paredes, this.marcas, this.largura, this.altura);
  final Set<Point<int>> paredes, marcas;
  final int largura, altura;
}

class Estado {
  Estado(this.caramelo, Set<Point<int>> caixas) : caixas = Set.unmodifiable(caixas);
  final Point<int> caramelo;
  final Set<Point<int>> caixas;

  bool resolvido(Fase f) => caixas.every(f.marcas.contains);

  /// Novo estado após andar em [d], ou null se bloqueado. [empurrou] diz se moveu caixa.
  (Estado, bool)? mover(Fase f, Point<int> d) {
    // FAÇA
    return null;
  }

  // FAÇA: operator == e hashCode (caramelo e caixas, a ordem das caixas não importa)
}
