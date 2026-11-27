// Copiado de uma aula anterior do mesmo projeto.
import 'dart:ui';

import 'package:flame/components.dart';

class Nave extends PositionComponent {
  static const velocidade = 260.0, velocidadeFoco = 110.0, raioHitbox = 3.0, cadencia = 0.08;
  final entrada = Vector2.zero();      // direção dos controles (-1 a 1)
  bool foco = false, atirando = false;
  double _recarga = 0;
  late Rect limite;                    // área da tela onde a nave pode ficar
  void Function(Vector2 origem)? atirar;

  @override
  void update(double dt) {
    // FAÇA: normaliza a entrada (diagonal não é mais rápida), aplica velocidade ou velocidadeFoco,
    //       prende position dentro de limite; cadência de tiro
  }

  /// Arraste relativo do dedo: a nave anda o mesmo deslocamento do dedo.
  void arrastar(Vector2 delta) {
    // FAÇA
  }
}
