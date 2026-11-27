// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

import '../tempo/relogio.dart';
import 'cultura.dart';

class Bloco {
  bool regado = false;
  Cultura? cultura;
  int diasNoEstagio = 0;
  int estagio = 0;
  bool get pronto => cultura != null && estagio >= cultura!.estagios.length;
}

class Horta {
  Horta(this.cultivaveis, this.rnd);
  final Set<Point<int>> cultivaveis;
  final Random rnd;
  final blocos = <Point<int>, Bloco>{};       // ausente = grama

  bool lavrar(Point<int> p) {
    // FAÇA: só em cultivável e ainda grama
    return false;
  }

  bool plantar(Point<int> p, Cultura c, Estacao agora) {
    // FAÇA: bloco lavrado e vazio, e a cultura cresce nesta estação
    return false;
  }

  void regar(Point<int> p) => blocos[p]?.regado = true;

  /// Devolve a cultura colhida (ou null). Se rebrota, volta ao penúltimo estágio.
  Cultura? colher(Point<int> p) {
    // FAÇA
    return null;
  }

  void novoDia(Estacao estacao, {required bool chuva}) {
    // FAÇA: para cada bloco: morre fora da estação; se regado e não pronto, avança dias e estágio;
    //       seca a água; lavrado vazio volta a grama com 20% de chance; chuva rega tudo no fim
  }
}
