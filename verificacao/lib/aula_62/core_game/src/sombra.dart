// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame/components.dart';
import 'package:flutter/painting.dart';

/// Elipse escura sob os pés. altura = distância do chão (pombos voam).
class Sombra extends PositionComponent with HasAncestor<PositionComponent> {
  Sombra({this.largura = 12, this.altura = 0}) : super(priority: -1);

  final double largura;
  double altura;

  @override
  void render(Canvas canvas) {
    // FAÇA: elipse centrada embaixo do pai; quanto mais alto, menor e mais clara
  }
}
