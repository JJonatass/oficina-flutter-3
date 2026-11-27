// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame/game.dart';
import 'package:material_ui/material_ui.dart';
import 'package:flutter_bloc/flutter_bloc.dart';

import '../caramelo_game.dart';
import '../estado/jogo_cubit.dart';
import 'overlays.dart';

class TelaJogo extends StatefulWidget {
  const TelaJogo({super.key});
  @override
  State<TelaJogo> createState() => _TelaJogoState();
}

class _TelaJogoState extends State<TelaJogo> {
  late CarameloGame _jogo = _novoJogo();

  CarameloGame _novoJogo() {
    final cubit = context.read<JogoCubit>()..reiniciar();
    return CarameloGame(cubit: cubit);
  }

  void reiniciar() => setState(() => _jogo = _novoJogo());

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.black,
      body: GameWidget<CarameloGame>(
        key: ObjectKey(_jogo),
        game: _jogo,
        overlayBuilderMap: {
          'hud': (context, game) => Hud(game: game),
          'controles': (context, game) => ControlesToque(game: game),
          'pausa': (context, game) => PainelPausa(game: game),
          'fim': (context, game) => PainelFim(game: game, aoReiniciar: reiniciar),
        },
        initialActiveOverlays: const ['hud', 'controles'],
      ),
    );
  }
}
