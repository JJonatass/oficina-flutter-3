// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

import 'batalha.dart';
import 'unidade.dart';

abstract class Comando {
  void executar(Batalha b);
  bool get desfazivel => false;
  void desfazer(Batalha b) {}
}

class Mover extends Comando {
  Mover(this.unidade, this.destino);
  final Unidade unidade;
  final Point<int> destino;
  late Point<int> _origem;

  @override
  void executar(Batalha b) {
    // FAÇA: guarda origem, move e marca estado moveu
  }

  @override
  bool get desfazivel => true;

  @override
  void desfazer(Batalha b) {
    // FAÇA
  }
}

class Atacar extends Comando {
  Atacar(this.unidade, this.alvo, this.semente);
  final Unidade unidade, alvo;
  final int semente;
  @override
  void executar(Batalha b) {
    b.resolverCombate(unidade, alvo, Random(semente));
    unidade.estado = EstadoUnidade.agiu;
  }
}

class Historico {
  final comandos = <Comando>[];

  void fazer(Comando c, Batalha b) {
    c.executar(b);
    comandos.add(c);
  }

  /// Desfaz o último comando se for desfazível (um Mover sem ação depois).
  bool desfazer(Batalha b) {
    // FAÇA
    return false;
  }
}
