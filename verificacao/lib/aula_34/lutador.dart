// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame/components.dart';
import 'package:flutter/services.dart';

import 'luta_game.dart';

enum EstadoLuta { parado, andando, agachado, pulando, atacando, defendendo, atingido, caido, vitoria }

class Lutador extends SpriteAnimationGroupComponent<EstadoLuta>
    with HasGameReference<LutaGame>, KeyboardHandler {
  Lutador({required this.nome, required double x})
      : super(size: Vector2.all(192), anchor: Anchor.bottomCenter, position: Vector2(x, LutaGame.chaoY));

  final String nome;
  late Lutador oponente;

  EstadoLuta estado = EstadoLuta.parado;
  int quadroNoEstado = 0;
  int vida = 1000;
  double vx = 0, vy = 0;
  bool olhaDireita = true;

  // comandos lidos do teclado (na Aula 32 vira um Controle com histórico)
  bool esq = false, dir = false, cima = false, baixo = false;

  @override
  Future<void> onLoad() async {
    // FAÇA: animations = cada EstadoLuta ligado a uma animação exportada do Ateliê de Sprites
    // (ex.: final a = await carregarCaramelo(); EstadoLuta.parado: a[EstadoCaramelo.parado]!, ...)
    // Antes de ter os sprites, use um RectangleComponent colorido como filho para testar.
  }

  void mudar(EstadoLuta novo) {
    if (novo == estado) return;
    estado = novo;
    quadroNoEstado = 0;
  }

  /// Um quadro de lógica (1/60 s). Nada de dt aqui.
  void quadro() {
    quadroNoEstado++;
    // FAÇA: virar para o oponente quando estiver parado, andando ou agachado
    // FAÇA: parado/andando/agachado conforme esq/dir/baixo (andar = 4 px por quadro)
    // FAÇA: pulo: vy = -22 ao pular, gravidade +1,1 por quadro, volta a parado ao tocar o chão
    position.x = position.x.clamp(60, LutaGame.larguraArena - 60);
  }

  @override
  bool onKeyEvent(KeyEvent event, Set<LogicalKeyboardKey> k) {
    if (nome != 'caramelo') return true;
    esq = k.contains(LogicalKeyboardKey.keyA);
    dir = k.contains(LogicalKeyboardKey.keyD);
    cima = k.contains(LogicalKeyboardKey.keyW);
    baixo = k.contains(LogicalKeyboardKey.keyS);
    return true;
  }
}
