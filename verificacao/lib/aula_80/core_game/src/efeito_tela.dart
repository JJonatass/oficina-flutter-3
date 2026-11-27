// Copiado de uma aula anterior do mesmo projeto.
import 'dart:ui';

import 'package:flame/components.dart';
import 'package:flame/post_process.dart';

class EfeitoTela extends PostProcess {
  late FragmentShader _shader;
  double dano = 0;

  @override
  Future<void> onLoad() async {
    final programa = await FragmentProgram.fromAsset('shaders/tela.frag');
    _shader = programa.fragmentShader();
  }

  @override
  void postProcess(Vector2 size, Canvas canvas) {
    final imagem = rasterizeSubtree();
    _shader
      ..setFloat(0, size.x)
      ..setFloat(1, size.y)
      ..setFloat(2, dano)
      ..setImageSampler(0, imagem);
    canvas.drawRect(Offset.zero & size.toSize(), Paint()..shader = _shader);
  }
}
