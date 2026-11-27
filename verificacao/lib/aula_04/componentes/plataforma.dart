// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame/collisions.dart';
import 'package:flame/components.dart';
import 'package:material_ui/material_ui.dart';

class Plataforma extends RectangleComponent {
  Plataforma({required super.position, required super.size})
      : super(paint: Paint()..color = const Color(0xFF6B8E3D));

  @override
  Future<void> onLoad() async {
    // FAÇA: adicione um RectangleHitbox passivo
  }
}
