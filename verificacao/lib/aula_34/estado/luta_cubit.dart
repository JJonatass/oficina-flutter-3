// Copiado de uma aula anterior do mesmo projeto.
import 'package:flutter_bloc/flutter_bloc.dart';

enum FaseLuta { apresentando, lutando, fimDoRound, fimDaLuta }

class EstadoDaLuta {
  const EstadoDaLuta({this.vida1 = 1000, this.vida2 = 1000, this.relogio = 99,
      this.rounds1 = 0, this.rounds2 = 0, this.round = 1, this.fase = FaseLuta.apresentando});
  final int vida1, vida2, relogio, rounds1, rounds2, round;
  final FaseLuta fase;

  EstadoDaLuta copyWith({int? vida1, int? vida2, int? relogio, int? rounds1, int? rounds2, int? round, FaseLuta? fase}) =>
      EstadoDaLuta(vida1: vida1 ?? this.vida1, vida2: vida2 ?? this.vida2, relogio: relogio ?? this.relogio,
          rounds1: rounds1 ?? this.rounds1, rounds2: rounds2 ?? this.rounds2, round: round ?? this.round,
          fase: fase ?? this.fase);
}

class LutaCubit extends Cubit<EstadoDaLuta> {
  LutaCubit() : super(const EstadoDaLuta());

  void comecar() => emit(state.copyWith(fase: FaseLuta.lutando));
  void vidas(int v1, int v2) => emit(state.copyWith(vida1: v1, vida2: v2));
  void segundo() {
    if (state.fase != FaseLuta.lutando) return;
    emit(state.copyWith(relogio: state.relogio - 1));
    if (state.relogio <= 0) fimDoRound();
  }

  void fimDoRound() {
    // FAÇA: decidir quem ganhou o round (vida 0 ou mais vida no fim do tempo; empate dá ponto aos dois)
    // FAÇA: com 2 rounds, fimDaLuta; senão fimDoRound (o jogo chama proximoRound depois do anúncio)
  }

  void proximoRound() => emit(EstadoDaLuta(rounds1: state.rounds1, rounds2: state.rounds2, round: state.round + 1));
  void revanche() => emit(const EstadoDaLuta());
}
