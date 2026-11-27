// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame/components.dart';

import '../briga_game.dart';

class Trecho {
  Trecho(this.fimX, this.ondas);
  final double fimX;                     // onde a câmera trava
  final List<List<String>> ondas;        // tipos de inimigo de cada onda
}

class Trechos extends Component with HasGameReference<BrigaGame> {
  Trechos(this.lista);
  final List<Trecho> lista;
  int atual = 0, onda = 0;
  bool travado = false;
  double cameraX = 480;

  @override
  void update(double dt) {
    final g = game;
    final x = g.jogadoresX;              // x do jogador mais à frente
    // FAÇA:
    // - sem trava: cameraX = max(cameraX, x - 200), limitada ao fimX do trecho atual - 480
    // - ao chegar no fimX: travar e soltar a primeira onda (g.soltarOnda(tipos))
    // - travado e g.semInimigos: próxima onda ou, se acabou, destrava, mostra SIGA → e avança o trecho
    g.camera.viewfinder.position = Vector2(cameraX, 270);
  }
}
