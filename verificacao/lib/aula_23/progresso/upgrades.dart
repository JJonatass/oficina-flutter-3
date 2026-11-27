// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

import 'atributos.dart';

class Upgrade {
  const Upgrade(this.nome, this.descricao, this.peso, this.aplicar);
  final String nome, descricao;
  final double peso;
  final Atributos Function(Atributos) aplicar;
}

final todosUpgrades = <Upgrade>[
  Upgrade('Patas ligeiras', '+15% de velocidade', 10, (a) => a.copyWith(velocidade: a.velocidade * 1.15)),
  Upgrade('Latido forte', '+1 de dano', 8, (a) => a.copyWith(dano: a.dano + 1)),
  Upgrade('Fôlego', '−15% no tempo entre tiros', 8, (a) => a.copyWith(recarga: a.recarga * 0.85)),
  Upgrade('Faro', '+40% no raio do ímã', 6, (a) => a.copyWith(ima: a.ima * 1.4)),
  Upgrade('Osso dourado', '+1 vida máxima', 3, (a) => a.copyWith(vidaMax: a.vidaMax + 1)),
];

List<Upgrade> sortear(List<Upgrade> todos, Random rnd, {int n = 3}) {
  final restantes = [...todos];
  final escolhidos = <Upgrade>[];
  // FAÇA: sorteio por peso, retirando o escolhido a cada rodada
  return escolhidos;
}
