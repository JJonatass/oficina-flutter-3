class Objetivo {
  Objetivo({this.coletar = const {}, this.pontosMin = 0, required this.jogadas});
  final Map<int, int> coletar;         // tipo -> quantidade
  final int pontosMin, jogadas;
}

class Partida {
  final coletados = <int, int>{};
  int pontos = 0, jogadasUsadas = 0;
}

/// Estrelas do match-3: 0 se não cumpriu; 1, 2 ou 3 pelos limites de pontos [p2] e [p3].
int estrelasMatch3(Objetivo o, Partida p, int p2, int p3) {
  // FAÇA
  return 0;
}

/// Estrelas do empurra-caixas pela comparação com a solução ótima.
int estrelasSokoban({required bool resolveu, required int empurroes, required int otimo}) {
  // FAÇA
  return 0;
}
