// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

import 'batalha.dart';
import 'combate.dart';
import 'unidade.dart';

class Pesos {
  const Pesos({this.dano = 1, this.abate = 20, this.alvo = 1, this.contra = 1, this.perigo = 0.5, this.terreno = 1});
  final double dano, abate, alvo, contra, perigo, terreno;
}

class Jogada {
  Jogada(this.unidade, this.destino, this.alvo);
  final Unidade unidade;
  final Point<int> destino;
  final Unidade? alvo;           // null = esperar
  double nota = 0;
}

List<Jogada> gerarJogadas(Batalha b, Unidade u) {
  // FAÇA: para cada casa onde pode parar, uma jogada de esperar e uma para cada inimigo atacável dali
  return [];
}

/// Para cada casa, o dano total que as unidades de [lado] poderiam causar ali no próximo turno.
Map<Point<int>, double> mapaAmeaca(Batalha b, Lado lado) {
  // FAÇA
  return {};
}

double avaliar(Batalha b, Jogada j, Pesos p, Map<Point<int>, double> ameaca) {
  // FAÇA
  return 0;
}
