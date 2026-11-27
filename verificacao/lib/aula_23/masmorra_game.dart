// Copiado de uma aula anterior do mesmo projeto.
// Modelo pronto: o jogo da masmorra com pool de tiros, paredes, inimigos e colisão por quadtree.
// O caramelo top-down vem da Parte 5 (copie caramelo_top.dart e adicione no onLoad).
import 'dart:math';
import 'dart:ui' show Rect;

import 'package:verificacao/aula_23/core_game/core_game.dart';
import 'package:flame/collisions.dart';
import 'package:flame/components.dart';
import 'package:flame/game.dart';
import 'package:flame/input.dart';

import 'combate/tiro.dart';
import 'geracao/masmorra.dart';

/// Guarda componentes fora de uso para reaproveitar, em vez de criar e destruir.
class Pool<T extends Component> {
  Pool(this.criar);
  final T Function() criar;
  final _livres = <T>[];

  T pegar() => _livres.isNotEmpty ? _livres.removeLast() : criar();

  void devolver(T c) {
    c.removeFromParent();
    _livres.add(c);
  }
}

class Parede extends PositionComponent {
  Parede({required super.position, required super.size});

  @override
  Future<void> onLoad() async => add(RectangleHitbox(collisionType: CollisionType.passive));
}

class Inimigo extends SpriteComponent with HasGameReference<MasmorraGame> {
  Inimigo({required super.position}) : super(size: Vector2.all(16), anchor: Anchor.center);
  int vida = 3;

  @override
  Future<void> onLoad() async {
    sprite = await game.loadSprite('gato.png');
    add(CircleHitbox());
  }

  void levarTiro() {
    vida--;
    if (vida <= 0) removeFromParent();
  }
}

class MasmorraGame extends FlameGame
    with HasQuadTreeCollisionDetection, HasKeyboardHandlerComponents, Sensacao {
  MasmorraGame({this.semente = 1})
      : super(camera: CameraComponent.withFixedResolution(width: 320, height: 180));

  final int semente;
  static const bloco = 16.0, colunas = 11, linhas = 9;
  static const larguraSala = colunas * bloco, alturaSala = linhas * bloco;

  late final Masmorra masmorra;
  late final tiros = Pool<Tiro>(Tiro.new);
  final _rnd = Random();

  @override
  Future<void> onLoad() async {
    masmorra = gerarMasmorra(semente);
    initializeCollisionDetection(
      mapDimensions: const Rect.fromLTWH(-3000, -3000, 6000, 6000),
      minimumDistance: 16,
    );
    for (final (sx, sy) in masmorra.salas) {
      _montarSala(sx, sy);
    }
    camera.viewfinder.position = Vector2(larguraSala / 2, alturaSala / 2);
  }

  /// Quatro paredes por sala, com uma porta de 3 blocos onde existe sala vizinha.
  void _montarSala(int sx, int sy) {
    final o = Vector2(sx * larguraSala, sy * alturaSala);
    void lado(Vector2 inicio, Vector2 passo, int n, bool porta) {
      for (var i = 0; i < n; i++) {
        final meio = (i - n ~/ 2).abs() <= 1;
        if (porta && meio) continue;
        world.add(Parede(position: inicio + passo * i.toDouble(), size: Vector2.all(bloco)));
      }
    }

    final s = masmorra.salas;
    lado(o, Vector2(bloco, 0), colunas, s.contains((sx, sy - 1)));
    lado(o + Vector2(0, alturaSala - bloco), Vector2(bloco, 0), colunas, s.contains((sx, sy + 1)));
    lado(o, Vector2(0, bloco), linhas, s.contains((sx - 1, sy)));
    lado(o + Vector2(larguraSala - bloco, 0), Vector2(0, bloco), linhas, s.contains((sx + 1, sy)));
  }

  void atirar(Vector2 origem, Vector2 dir) {
    final t = tiros.pegar()..reiniciar(origem, dir);
    world.add(t);
  }

  /// Um ponto aleatório junto à borda da sala inicial, para as ondas de inimigos.
  Vector2 pontoNaBorda() {
    final x = bloco * 1.5 + _rnd.nextDouble() * (larguraSala - bloco * 3);
    final y = bloco * 1.5 + _rnd.nextDouble() * (alturaSala - bloco * 3);
    return _rnd.nextBool()
        ? Vector2(x, _rnd.nextBool() ? bloco * 1.5 : alturaSala - bloco * 1.5)
        : Vector2(_rnd.nextBool() ? bloco * 1.5 : larguraSala - bloco * 1.5, y);
  }
}
