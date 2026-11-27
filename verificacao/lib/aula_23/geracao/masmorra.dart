// Copiado de uma aula anterior do mesmo projeto.
import 'dart:collection';
import 'dart:math';

typedef Pos = (int, int);

class Masmorra {
  Masmorra(this.salas, this.chefe, this.moldes);
  final Set<Pos> salas;
  final Pos chefe;
  final Map<Pos, int> moldes;  // qual molde cada sala usa

  bool temPorta(Pos a, Pos b) => salas.contains(a) && salas.contains(b);
}

const _dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)];

Masmorra gerarMasmorra(int semente, {int total = 9, int nMoldes = 4}) {
  final rnd = Random(semente);
  final salas = <Pos>{(0, 0)};
  var atual = (0, 0);
  // FAÇA: passeio aleatório até salas.length == total

  // FAÇA: BFS a partir de (0, 0) para achar a sala mais distante (chefe)
  const chefe = (0, 0);

  final moldes = {for (final s in salas) s: rnd.nextInt(nMoldes)};
  return Masmorra(salas, chefe, moldes);
}
