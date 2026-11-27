import 'dart:math';

import 'unidade.dart';

class Taxas {
  const Taxas({required this.vida, required this.ataque, required this.defesa, required this.movimento});
  final double vida, ataque, defesa, movimento;     // chance de subir 1 em cada nível
}

/// Soma a experiência; a cada 100 sobe um nível com aumentos sorteados. Devolve os níveis ganhos.
int ganharExperiencia(Unidade u, int xp, Taxas t, Random rnd) {
  // FAÇA
  return 0;
}

/// Casas visíveis por ao menos uma unidade de [aliados].
Set<Point<int>> visiveis(Iterable<Unidade> aliados, int largura, int altura,
    bool Function(Point<int> de, Point<int> para) temVisao) {
  // FAÇA: para cada aliado vivo, todas as casas a distância Manhattan <= u.visao com linha de visão
  return {};
}
