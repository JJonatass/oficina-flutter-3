// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame/components.dart';
import 'package:flame/game.dart';
import 'package:flutter/widgets.dart';

class CarameloGame extends FlameGame {
  CarameloGame()
      : super(
          camera: CameraComponent.withFixedResolution(width: 320, height: 180),
        );

  @override
  Color backgroundColor() => const Color(0xFF8FD3F0); // FAÇA: troque a cor

  @override
  Future<void> onLoad() async {
    camera.viewfinder.anchor = Anchor.topLeft;

    world.add(RectangleComponent(
      position: Vector2(0, 160),
      size: Vector2(320, 20),
      paint: Paint()..color = const Color(0xFF6B8E3D),
    ));

    // FAÇA: troque o texto do título
    world.add(TextComponent(text: 'Caramelo Corre', position: Vector2(8, 8)));
  }
}
