// Copiado de uma aula anterior do mesmo projeto.
import 'dart:ui';

import 'package:flame/components.dart';
import 'package:flame_tiled/flame_tiled.dart';

class CamadaFrente extends Component {
  CamadaFrente(this.mapa) : super(priority: 50000);  // acima dos personagens, abaixo da luz
  final TiledComponent mapa;

  @override
  void render(Canvas canvas) {
    // FAÇA: mostre a camada 'frente', desenhe o mapa e esconda de novo
  }
}
