// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

import 'package:flame/components.dart';

import '../kart.dart';

class Personalidade {
  const Personalidade(this.nome, this.velocidade, this.antecedencia, this.desvio);
  final String nome;
  final double velocidade;     // fração da velocidade máxima
  final int antecedencia;      // quantos pontos olha à frente para frear
  final double desvio;         // deslocamento lateral da linha ideal (px)
}

class PilotoIa {
  PilotoIa(this.kart, this.linha, this.p);
  final Kart kart;
  final List<Vector2> linha;
  final Personalidade p;
  int alvo = 0;

  /// Devolve os comandos deste quadro.
  ({bool acelera, bool freia, double volante, bool derrapa}) decidir(double elastico) {
    final ponto = linha[alvo];
    // FAÇA: se o kart está a menos de 70 px do ponto, alvo = próximo (com volta ao 0)
    // FAÇA: volante = ângulo entre o nariz do kart e a direção do ponto, limitado a [-1, 1]
    // FAÇA: curva à frente: ângulo entre os trechos (alvo -> alvo+a) e (alvo+a -> alvo+a+1);
    //       velocidade segura = 330 × (1 - ângulo/π × 0,9) × p.velocidade × elastico
    return (acelera: true, freia: false, volante: 0, derrapa: false);
  }
}
