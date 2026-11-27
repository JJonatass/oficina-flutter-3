// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

import 'batalha.dart';

class Regra {
  Regra(this.condicao, this.acao);
  final bool Function(Lutador eu, Batalha b) condicao;
  final Acao Function(Lutador eu, Batalha b, Random rnd) acao;
}

class IaRegras {
  IaRegras(this.regras, this.rnd);
  final List<Regra> regras;
  final Random rnd;

  Acao decidir(Lutador eu, Batalha b) {
    // FAÇA: a primeira regra cuja condição vale; a última deve ser "sempre"
    throw StateError('sem regra');
  }
}

/// Encontros: chance cresce com os passos desde a última batalha.
class Encontros {
  Encontros(this.tabela, this.rnd);
  final Map<List<String>, int> tabela;   // grupo de inimigos -> peso
  final Random rnd;
  int passos = 0;

  /// Chamado a cada passo no mato. Devolve um grupo ou null.
  List<String>? passo() {
    // FAÇA: passos++; sem chance nos primeiros 10 passos; depois 1% + 0,5% por passo (até 12%)
    //       sorteio com peso na tabela; zera passos quando houver encontro
    return null;
  }
}
