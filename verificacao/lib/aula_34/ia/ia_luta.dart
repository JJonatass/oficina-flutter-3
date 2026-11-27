import 'dart:collection';
import 'dart:math';

import '../controle.dart';
import '../lutador.dart';
import 'niveis.dart';

class Percepcao {
  Percepcao(this.distancia, this.oponenteAtacando, this.oponenteRecuperando, this.latidoVindo);
  final double distancia;
  final bool oponenteAtacando, oponenteRecuperando, latidoVindo;
}

class IaLuta {
  IaLuta({required this.eu, required this.nivel, int semente = 0}) : rnd = Random(semente);

  final Lutador eu;
  final Nivel nivel;
  final Random rnd;
  final _vista = ListQueue<Percepcao>();
  String _acao = 'esperar';
  int _restante = 0;

  Controle get c => eu.controle;

  /// Chamado 1 vez por quadro, antes de eu.quadro().
  void quadro() {
    final o = eu.oponente;
    _vista.addLast(Percepcao((o.position.x - eu.position.x).abs(), o.estaAtacando,
        o.estaRecuperando, eu.game.latidoVindoPara(eu)));
    // FAÇA: só use a percepção de nivel.atraso quadros atrás (descarte as mais velhas)
    // FAÇA: se _restante > 0, continue a ação; senão decidir(percepcao)
    // FAÇA: traduza _acao em c.esq/dir/cima/baixo e c.apertar(...)
  }

  void decidir(Percepcao p) {
    // FAÇA: tabela de situações com sorteio com peso
  }
}
