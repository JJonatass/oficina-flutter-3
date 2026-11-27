// Copiado de uma aula anterior do mesmo projeto.
import 'dart:ui';

import 'package:flame/components.dart';

class Segmento {
  Segmento(this.z, this.curva, this.y, this.escuro);
  final double z, curva, y;
  final bool escuro;
}

class PistaFalsa3D extends PositionComponent {
  PistaFalsa3D(this.segmentos, {required super.size});

  final List<Segmento> segmentos;
  static const compSegmento = 200.0, larguraPista = 2000.0, alturaCamera = 1000.0;
  static const profundidade = 0.84;      // ~ campo de visão de 100°
  static const distanciaVisao = 300;      // segmentos desenhados

  double posicao = 0;                    // z do carro na pista
  double xJogador = 0;                   // -1 (esquerda) a 1 (direita)

  @override
  void render(Canvas canvas) {
    final w = size.x, h = size.y, base = (posicao ~/ compSegmento) % segmentos.length;
    double dx = 0, x = 0;                 // deslocamento acumulado das curvas
    double? xAnt, yAnt, wAnt;
    for (var n = distanciaVisao; n >= 1; n--) {
      // FAÇA (do fundo para a frente):
      // 1. segmento s = segmentos[(base + n) % length]; zRel = s.z - posicao (some o comprimento da pista se der volta)
      // 2. escala = profundidade / (zRel / 1000)          (medidas do mundo em milhares)
      // 3. xTela = w/2 + escala * (x - xJogador * larguraPista) / 1000 * w/2
      //    yTela = h/2 - escala * (s.y - alturaCamera) / 1000 * h/2
      // 4. larguraTela = escala * larguraPista / 1000 * w/2
      // 5. se há linha anterior: desenhe grama (retângulo da linha), zebra e asfalto (trapézios)
      // 6. acumule a curva: x += dx; dx += s.curva
    }
  }
}
