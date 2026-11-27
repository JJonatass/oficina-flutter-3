// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame/components.dart';
import 'package:flame_bloc/flame_bloc.dart';

import '../estado/jogo_cubit.dart';

class Placar extends PositionComponent
    with FlameBlocListenable<JogoCubit, JogoEstado> {
  final _texto = TextComponent(position: Vector2(6, 4));

  @override
  Future<void> onLoad() async {
    add(_texto);
    // FAÇA: mostre o estado inicial (bloc.state)
  }

  @override
  void onNewState(JogoEstado state) {
    // FAÇA: atualize _texto.text
  }
}
