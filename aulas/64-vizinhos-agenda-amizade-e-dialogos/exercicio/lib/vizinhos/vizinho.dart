class Compromisso {
  const Compromisso(this.minutos, this.mapa, this.x, this.y);
  final int minutos;
  final String mapa;
  final int x, y;
}

class Fala {
  Fala(this.texto, {this.estacao, this.clima, this.coracoes = 0, this.diaSemana});
  final String texto;
  final String? estacao, clima;
  final int coracoes;
  final int? diaSemana;
  int get especificidade =>
      (estacao != null ? 1 : 0) + (clima != null ? 1 : 0) + (diaSemana != null ? 1 : 0) + (coracoes > 0 ? 1 : 0);
}

class Vizinho {
  Vizinho(this.nome, {required this.agendas, required this.amados, required this.gostados,
      required this.detestados, required this.aniversario, required this.falas});
  final String nome;
  final Map<String, List<Compromisso>> agendas;   // 'ter', 'ter_chuva', 'padrao'...
  final Set<String> amados, gostados, detestados;
  final (String, int) aniversario;                 // (estação, dia)
  final List<Fala> falas;
  int pontos = 0, presentesSemana = 0;
  bool conversouHoje = false;
  int get coracoes => pontos ~/ 250;

  /// Compromisso vigente: o último cujo horário já passou, na agenda do dia e do clima.
  Compromisso destino(String diaSemana, String clima, int minutos) {
    // FAÇA: tenta '${diaSemana}_$clima', depois diaSemana, depois 'padrao'
    throw UnimplementedError();
  }

  /// Dá um presente; devolve a variação de pontos (0 se passou do limite).
  int presentear(String item, {required bool aniversarioHoje}) {
    // FAÇA
    return 0;
  }

  Fala falaDeHoje({required String estacao, required String clima, required int diaSemana}) {
    // FAÇA: entre as falas cujas condições valem, a de maior especificidade
    return falas.first;
  }
}
