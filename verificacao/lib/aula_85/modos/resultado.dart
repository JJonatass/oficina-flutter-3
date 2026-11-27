class ResultadoFase {
  const ResultadoFase({required this.venceu, this.ossos = 0, this.moedas = 0});
  final bool venceu;
  final int ossos;
  final int moedas;
}

// No PainelFim de cada modo:
// Navigator.pop(context, ResultadoFase(venceu: venceu, ossos: estado.ossos));
