// Copiado de uma aula anterior do mesmo projeto.
import 'dart:collection';

import 'carta.dart';
import 'combatente.dart';

class EfeitoNaFila {
  EfeitoNaFila(this.efeito, this.autor, this.alvo);
  final Efeito efeito;
  final Combatente autor, alvo;
}

class Motor {
  Motor({required this.animar});
  final Future<void> Function(EfeitoNaFila e, int resultado) animar;   // a tela anima e completa
  final fila = Queue<EfeitoNaFila>();
  bool resolvendo = false;

  Future<void> jogar(Carta c, Combatente caramelo, Combatente alvo) async {
    // FAÇA: se resolvendo, ignora; põe todos os efeitos de c na fila; resolve
  }

  Future<void> resolver() async {
    // FAÇA: enquanto a fila tiver efeitos: tira o primeiro, aplica (dano passa pelo bloqueio,
    //       força soma no dano, fraco tira 25%), await animar(e, resultado)
  }
}
