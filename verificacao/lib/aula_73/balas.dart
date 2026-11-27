// Copiado de uma aula anterior do mesmo projeto.
import 'dart:typed_data';
import 'dart:ui';

import 'package:flame/components.dart';

class CampoDeBalas extends Component {
  CampoDeBalas(this.atlas, this.recortes, {this.capacidade = 6000});
  final Image atlas;
  final List<Rect> recortes;             // um recorte da folha por tipo de bala
  final int capacidade;
  late final x = Float32List(capacidade), y = Float32List(capacidade);
  late final vx = Float32List(capacidade), vy = Float32List(capacidade);
  late final tipo = Uint8List(capacidade);
  int ativas = 0;
  Rect area = const Rect.fromLTWH(0, 0, 360, 640);

  void disparar(double px, double py, double pvx, double pvy, int t) {
    // FAÇA: se couber, escreve na posição 'ativas' e incrementa
  }

  /// Avança as balas; devolve true se alguma tocou o círculo (nx, ny, raio).
  bool atualizar(double dt, double nx, double ny, double raio) {
    // FAÇA: move; remove as que saíram de area (copiando a última para i); testa colisão (raio da bala = 4)
    return false;
  }

  @override
  void render(Canvas canvas) {
    // FAÇA: monte RSTransform.fromComponents para cada bala e chame canvas.drawAtlas
  }
}
