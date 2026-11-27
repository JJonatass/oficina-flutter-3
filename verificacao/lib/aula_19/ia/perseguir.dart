// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame/components.dart';
import 'package:flame_behaviors/flame_behaviors.dart';

import '../bairro_game.dart';
import 'grade.dart';

enum EstadoGato { patrulha, alerta, persegue, volta }

class PerseguirBehavior extends Behavior<PositionedEntity>
    with HasGameReference<BairroGame> {
  PerseguirBehavior({this.velocidade = 45});
  final double velocidade;

  EstadoGato estado = EstadoGato.patrulha;
  Vector2? _origem;
  List<Celula> _caminho = [];
  double _relogio = 0;

  Celula _celula(Vector2 p) => ((p.x / 16).floor(), (p.y / 16).floor());
  Vector2 _centro(Celula c) => Vector2(c.$1 * 16 + 8, c.$2 * 16 + 8);

  @override
  void update(double dt) {
    _origem ??= parent.position.clone();
    final dist = parent.position.distanceTo(game.caramelo.position);
    _relogio += dt;
    switch (estado) {
      case EstadoGato.patrulha:
        // FAÇA: se dist < 80 -> alerta (zere o relógio)
        break;
      case EstadoGato.alerta:
        // FAÇA: depois de 0,4 s -> persegue
        break;
      case EstadoGato.persegue:
        // FAÇA: a cada 0,5 s recalcule _caminho até o caramelo; ande; se dist > 140 -> volta
        break;
      case EstadoGato.volta:
        // FAÇA: caminho até _origem; ao chegar -> patrulha
        break;
    }
  }

  void _andar(double dt) {
    if (_caminho.length < 2) return;
    final alvo = _centro(_caminho[1]);
    final passo = alvo - parent.position;
    if (passo.length < 1) {
      _caminho.removeAt(0);
      return;
    }
    parent.position.addScaled(passo.normalized(), velocidade * dt);
  }
}
