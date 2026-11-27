class Linha {
  Linha(this.carta, this.vitoriasCom, this.vitoriasSem);
  final String carta;
  final double vitoriasCom, vitoriasSem;
  double get diferenca => (vitoriasCom - vitoriasSem) * 100;
}

/// [resultados]: para cada combate simulado, os nomes das cartas no baralho e se venceu.
List<Linha> porCarta(List<({Set<String> baralho, bool venceu})> resultados, Set<String> todas) {
  final linhas = <Linha>[];
  for (final c in todas) {
    // FAÇA: taxa de vitória entre os combates que têm a carta e entre os que não têm
  }
  linhas.sort((a, b) => b.diferenca.compareTo(a.diferenca));
  return linhas;
}
