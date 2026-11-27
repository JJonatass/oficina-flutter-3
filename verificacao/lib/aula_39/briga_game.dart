// Copiado de uma aula anterior do mesmo projeto.
// Modelo pronto: o jogo da Briga no Bairro com passo fixo, jogadores, inimigos e ondas.
import 'dart:math';

import 'package:verificacao/aula_39/core_game/core_game.dart';
import 'package:flame/components.dart';
import 'package:flame/game.dart';
import 'package:flame/input.dart';

import 'brigao.dart';

class BrigaGame extends FlameGame with HasKeyboardHandlerComponents, Sensacao {
  BrigaGame({this.criarInimigo})
      : super(camera: CameraComponent.withFixedResolution(width: 960, height: 540));

  /// Quem cria cada tipo de inimigo ('gato', 'gato_grande', 'chefe'...).
  final Brigao Function(String tipo, double x, double p)? criarInimigo;

  static const passo = 1 / 60;
  double _acumulado = 0;
  final jogadores = <Brigao>[];
  final inimigos = <Brigao>[];

  /// x do jogador mais à frente.
  double get jogadoresX => jogadores.isEmpty ? 0 : jogadores.map((j) => j.chao.x).reduce(max);

  bool get semInimigos => inimigos.every((i) => i.vida <= 0);

  /// Solta uma onda dos dois lados da tela, em profundidades diferentes.
  void soltarOnda(List<String> tipos) {
    final criar = criarInimigo;
    if (criar == null) return;
    final cx = camera.viewfinder.position.x;
    for (var i = 0; i < tipos.length; i++) {
      final lado = i.isEven ? 1 : -1;
      final p = Brigao.pMin + (i * 47) % (Brigao.pMax - Brigao.pMin);
      final b = criar(tipos[i], cx + lado * 540, p);
      inimigos.add(b);
      world.add(b);
    }
  }

  @override
  void update(double dt) {
    _acumulado += dt;
    while (_acumulado >= passo) {
      _acumulado -= passo;
      for (final b in [...jogadores, ...inimigos]) {
        b.quadro();
      }
    }
    inimigos.removeWhere((i) {
      if (i.vida > 0) return false;
      i.removeFromParent();
      return true;
    });
    super.update(dt);
  }
}
