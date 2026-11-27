// Copiado de uma aula anterior do mesmo projeto.
// Modelo pronto: o gato que segue o caminho da Aula 65 pelo progresso.
import 'package:flame/components.dart';

import 'caminho.dart';

class Inimigo extends PositionComponent {
  Inimigo({required this.caminho, this.velocidade = 40, this.vidaMax = 30, this.ossos = 1, this.moedas = 5})
      : vida = vidaMax,
        super(size: Vector2.all(48), anchor: Anchor.center);

  final Caminho caminho;
  final double velocidade;
  final int vidaMax, ossos, moedas;
  int vida;
  double progresso = 0;

  bool get chegou => progresso >= caminho.total;
  bool get vivo => vida > 0 && !chegou;

  void levarDano(int d) {
    vida = (vida - d).clamp(0, vidaMax);
    if (vida == 0) removeFromParent();
  }

  @override
  void update(double dt) {
    super.update(dt);
    progresso += velocidade * dt;
    position.setFrom(caminho.posicaoEm(progresso));
    if (chegou) removeFromParent();
  }
}
