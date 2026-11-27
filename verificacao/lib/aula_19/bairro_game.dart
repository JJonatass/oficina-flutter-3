// Copiado de uma aula anterior do mesmo projeto.
import 'package:verificacao/aula_19/core_game/core_game.dart';
import 'package:flame/collisions.dart';
import 'package:flame/components.dart';
import 'package:flame/game.dart';
import 'package:flame/input.dart';
import 'package:flame/experimental.dart';
import 'package:flame/geometry.dart';
import 'package:flame_tiled/flame_tiled.dart';
import 'package:material_ui/material_ui.dart';

import 'caramelo_top.dart';

class Parede extends PositionComponent {
  Parede({required super.position, required super.size});
  @override
  Future<void> onLoad() async => add(RectangleHitbox(collisionType: CollisionType.passive));
}

class BairroGame extends FlameGame
    with HasCollisionDetection, HasKeyboardHandlerComponents, Sensacao {
  BairroGame() : super(camera: CameraComponent.withFixedResolution(width: 320, height: 180));

  late CarameloTop caramelo;
  late JoystickComponent joystick;

  @override
  Future<void> onLoad() async {
    final mapa = await TiledComponent.load('bairro.tmx', Vector2.all(16));
    await world.add(mapa);

    // FAÇA: para cada objeto da camada 'paredes', adicione uma Parede
    // FAÇA: crie o caramelo no objeto de nome 'caramelo'

    joystick = JoystickComponent(
      knob: CircleComponent(radius: 12, paint: Paint()..color = Colors.white70),
      background: CircleComponent(radius: 30, paint: Paint()..color = Colors.white24),
      margin: const EdgeInsets.only(left: 24, bottom: 24),
    );
    camera.viewport.add(joystick);

    camera.follow(caramelo);
    camera.setBounds(Rectangle.fromLTWH(0, 0, mapa.width, mapa.height), considerViewport: true);
  }
}
