// Copiado de uma aula anterior do mesmo projeto.
import 'package:flutter_bloc/flutter_bloc.dart';

enum StatusJogo { jogando, venceu, perdeu }

class JogoEstado {
  const JogoEstado({this.vidas = 3, this.ossos = 0, this.status = StatusJogo.jogando});

  final int vidas;
  final int ossos;
  final StatusJogo status;

  JogoEstado copyWith({int? vidas, int? ossos, StatusJogo? status}) => JogoEstado(
        vidas: vidas ?? this.vidas,
        ossos: ossos ?? this.ossos,
        status: status ?? this.status,
      );
}

class JogoCubit extends Cubit<JogoEstado> {
  JogoCubit() : super(const JogoEstado());

  void pegarOsso() => emit(state.copyWith(ossos: state.ossos + 1));

  void perderVida() {
    // FAÇA
  }

  void chegar() {
    // FAÇA
  }

  void reiniciar() => emit(const JogoEstado());
}
