// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

import 'package:flame/components.dart';

class Piso {
  const Piso(this.velMax, this.atrito, this.aderencia);
  final double velMax, atrito, aderencia;
}

const pisos = {
  'asfalto': Piso(330, 0.6, 0.85),
  'grama': Piso(170, 2.2, 0.80),
  'areia': Piso(130, 3.0, 0.78),
  'gelo': Piso(330, 0.3, 0.97),
};

class Kart extends SpriteComponent {
  Kart({required super.position}) : super(size: Vector2.all(48), anchor: Anchor.center);

  double angulo = 0;                 // radianos; 0 = direita
  final velocidade = Vector2.zero();
  Piso piso = pisos['asfalto']!;

  static const aceleracao = 360.0, freio = 520.0, re = 110.0, giroMax = 2.8;

  /// Um passo de lógica (1/60 s).
  void passo({required bool acelera, required bool freia, required double volante, required bool derrapa}) {
    const dt = 1 / 60;
    final frente = Vector2(cos(angulo), sin(angulo));
    final lado = Vector2(-frente.y, frente.x);
    var vFrente = velocidade.dot(frente);
    var vLado = velocidade.dot(lado);

    // FAÇA: acelerar/frear/ré; atrito proporcional (vFrente *= 1 - piso.atrito * dt); limitar a piso.velMax
    // FAÇA: aderência: vLado *= derrapa ? 0.96 : piso.aderencia
    // FAÇA: girar: angulo += volante * giroMax * (|vFrente| / 330, até 1) * sinal(vFrente) * dt (× 1,4 derrapando)

    velocidade
      ..setFrom(frente * vFrente)
      ..addScaled(lado, vLado);
    position.addScaled(velocidade, dt);
    angle = angulo;
  }
}
