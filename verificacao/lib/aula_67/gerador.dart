// Copiado de uma aula anterior do mesmo projeto.
class Grupo {
  Grupo(this.tipo, this.quantidade, this.intervalo, this.atraso);
  final String tipo;
  final int quantidade;
  final double intervalo, atraso;
}

class Gerador {
  Gerador(this.grupos, this.soltar);
  final List<Grupo> grupos;
  final void Function(String tipo) soltar;
  double t = 0;
  final _soltos = <Grupo, int>{};

  bool get terminouDeSoltar => grupos.every((g) => (_soltos[g] ?? 0) >= g.quantidade);

  void update(double dt) {
    // FAÇA: avança t; para cada grupo, solta enquanto o próximo horário
    //       (atraso + soltos * intervalo) já passou e ainda há inimigos
  }
}
