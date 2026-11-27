// Copiado de uma aula anterior do mesmo projeto.
import 'dart:ui';

import 'package:flame/components.dart';

import 'controle.dart';
import 'golpes.dart';

/// Base do caramelo e dos inimigos. Posição real = (x, p) no chão + altura z.
class Brigao extends PositionComponent {
  Brigao({required double x, required double p})
      : chao = Vector2(x, p),
        super(size: Vector2(96, 150), anchor: Anchor.bottomCenter);

  static const pMin = 330.0, pMax = 500.0;
  static const faixa = 20.0;        // diferença de profundidade que ainda acerta

  final Vector2 chao;               // x e p
  double z = 0, vz = 0;
  bool olhaDireita = true;
  final controle = Controle();
  int vida = 100;

  bool get noAr => z > 0;

  /// Um quadro de lógica (passo fixo, como na luta).
  void quadro() {
    // FAÇA: andar em x (4 px) e p (2,5 px) pelo controle quando estiver no chão
    // FAÇA: pulo: vz = 14 ao apertar cima no chão; z += vz; vz -= 0.9; z mínimo 0
    chao.y = chao.y.clamp(pMin, pMax);
    // FAÇA: position = (x, p - z) e priority = p
  }

  /// Sombra no chão, mesmo durante o pulo.
  @override
  void render(Canvas canvas) {
    final escala = (1 - z / 200).clamp(0.5, 1.0);
    final c = Offset(size.x / 2, size.y + z);     // o pai já foi deslocado para cima em z
    canvas.drawOval(Rect.fromCenter(center: c, width: 70 * escala, height: 18 * escala),
        Paint()..color = Color.fromRGBO(0, 0, 0, 0.35 * escala));
    super.render(canvas);
  }

  /// Golpe acerta se as caixas se tocam no plano x/altura E estão na mesma faixa.
  bool acerta(Brigao alvo, Rect caixaGolpe, Rect caixaDano) {
    // FAÇA
    return false;
  }
}
