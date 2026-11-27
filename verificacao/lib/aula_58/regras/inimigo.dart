// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

import 'combatente.dart';

enum TipoIntencao { ataque, defesa, fortalecer, atrapalhar }

class Intencao {
  const Intencao(this.tipo, {this.valor = 0, this.vezes = 1, this.estado});
  final TipoIntencao tipo;
  final int valor, vezes;
  final String? estado;
}

class Inimigo extends Combatente {
  Inimigo(super.nome, {required super.vidaMax, required this.padrao, required this.rnd});
  final List<Intencao> padrao;
  final Random rnd;
  int _i = 0;
  final _ultimas = <TipoIntencao>[];
  late Intencao proxima = padrao.first;

  /// Escolhe a próxima intenção: segue o ciclo, mas nunca a mesma três vezes seguidas.
  void escolherProxima() {
    // FAÇA
  }

  /// Valor mostrado no ícone: inclui a Força do inimigo e o Vulnerável/Fraco envolvidos.
  int valorMostrado(Combatente alvo) {
    // FAÇA
    return proxima.valor;
  }
}
