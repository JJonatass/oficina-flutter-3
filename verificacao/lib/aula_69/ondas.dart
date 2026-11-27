import 'dart:math';

class TipoInimigo {
  const TipoInimigo(this.nome, this.ameaca, this.liberaNaOnda);
  final String nome;
  final double ameaca;
  final int liberaNaOnda;
}

const tipos = [
  TipoInimigo('gato', 1, 1), TipoInimigo('gato_rapido', 1.5, 3),
  TipoInimigo('gato_capacete', 3, 5), TipoInimigo('pomba', 2, 8),
];

/// Devolve quantos de cada tipo a onda [n] terá.
Map<String, int> gerarOnda(int n, Random rnd) {
  final r = <String, int>{};
  var orcamento = 10 * pow(1.15, n).toDouble();
  // FAÇA: a cada 10 ondas, põe 1 'gato_grandao' (ameaça 12) e desconta
  // FAÇA: escolhe até 2 tipos liberados e compra alternando entre eles até o orçamento acabar
  return r;
}
