// Copiado de uma aula anterior do mesmo projeto.
import 'package:material_ui/material_ui.dart';
import 'package:flutter_bloc/flutter_bloc.dart';

import '../caramelo_game.dart';
import '../estado/jogo_cubit.dart';

class Hud extends StatelessWidget {
  const Hud({super.key, required this.game});
  final CarameloGame game;

  @override
  Widget build(BuildContext context) {
    // FAÇA: BlocBuilder<JogoCubit, JogoEstado> mostrando vidas e ossos
    // e um IconButton de pausa que chama game.pauseEngine() e abre 'pausa'
    return const SizedBox.shrink();
  }
}

class ControlesToque extends StatelessWidget {
  const ControlesToque({super.key, required this.game});
  final CarameloGame game;

  Widget _botao(IconData icone, VoidCallback aoApertar, VoidCallback aoSoltar) {
    return Listener(
      onPointerDown: (_) => aoApertar(),
      onPointerUp: (_) => aoSoltar(),
      onPointerCancel: (_) => aoSoltar(),
      child: Container(
        width: 64, height: 64, margin: const EdgeInsets.all(8),
        decoration: BoxDecoration(color: Colors.white24, borderRadius: BorderRadius.circular(32)),
        child: Icon(icone, color: Colors.white, size: 32),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    // FAÇA: Align no rodapé com ← → à esquerda e o pulo à direita
    return const SizedBox.shrink();
  }
}
