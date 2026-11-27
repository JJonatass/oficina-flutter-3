// Copiado de uma aula anterior do mesmo projeto.
import 'package:verificacao/aula_31/core_game/core_game.dart';
import 'package:flame/components.dart';
import 'package:flame/game.dart';
import 'package:flame/input.dart';

import 'lutador.dart';

class LutaGame extends FlameGame with HasKeyboardHandlerComponents, Sensacao {
  LutaGame() : super(camera: CameraComponent.withFixedResolution(width: 960, height: 540));

  static const passo = 1 / 60;
  static const chaoY = 470.0;
  static const larguraArena = 1600.0;
  double _acumulado = 0;

  late Lutador p1, p2;

  @override
  Future<void> onLoad() async {
    p1 = Lutador(nome: 'caramelo', x: 600);
    p2 = Lutador(nome: 'gato', x: 1000);
    p1.oponente = p2;
    p2.oponente = p1;
    await world.addAll([p1, p2]);
    camera.viewfinder.anchor = Anchor.center;
  }

  @override
  void update(double dt) {
    super.update(dt);
    // FAÇA: passo fixo chamando quadroDeLuta()
    // FAÇA: câmera no ponto médio dos dois (x), y fixo em 300
  }

  void quadroDeLuta() {
    p1.quadro();
    p2.quadro();
    // Aula 31: verificar acertos aqui
  }
}
