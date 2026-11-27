import 'package:flame/game.dart';
import 'package:flutter/widgets.dart';

import 'caramelo_game.dart';
import 'estado/jogo_cubit.dart';

void main() {
  final cubit = JogoCubit();
  runApp(GameWidget(game: CarameloGame(cubit: cubit)));
}
