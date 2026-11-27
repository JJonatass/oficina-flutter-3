import 'dart:math';

import 'package:flutter_test/flutter_test.dart';
import 'package:verificacao/aula_51/batalha/batalha.dart';
import 'package:verificacao/aula_51/batalha/formulas.dart';

void main() {
  test('média perto da base e crítico na taxa certa', () {
    final rnd = Random(42);
    final a = Lutador('caramelo', vidaMax: 100, ataque: 20, defesa: 8, velocidade: 10)..sorte = 20;
    final alvo = Lutador('gato', vidaMax: 100, ataque: 10, defesa: 10, velocidade: 8);
    var soma = 0, criticos = 0;
    const n = 10000;
    for (var i = 0; i < n; i++) {
      final r = calcularDano(a, alvo, rnd: rnd);
      if (r.critico) criticos++; else soma += r.dano;
    }
    // FAÇA: base = 20 × 1 − 10 ÷ 2 = 15; média dos não críticos entre 14,5 e 15,5
    // FAÇA: taxa de crítico esperada = 5% + 20/4 % = 10%, entre 9% e 11%
  });
}
