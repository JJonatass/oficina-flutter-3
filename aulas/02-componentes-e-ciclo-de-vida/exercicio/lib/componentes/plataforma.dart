import 'package:flame/collisions.dart';
import 'package:flame/components.dart';
import 'package:flutter/material.dart';

class Plataforma extends RectangleComponent {
  Plataforma({required super.position, required super.size})
      : super(paint: Paint()..color = const Color(0xFF6B8E3D));

  @override
  Future<void> onLoad() async {
    // FAÇA: adicione um RectangleHitbox passivo
  }
}
