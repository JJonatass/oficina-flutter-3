// Copiado de uma aula anterior do mesmo projeto.
import 'dart:collection';

class Ligacao {
  const Ligacao(this.de, this.para, {this.exige});
  final String de, para;
  final String? exige;          // habilidade necessária, ou null
}

class Resultado {
  Resultado(this.completavel, this.alcancadas);
  final bool completavel;
  final Set<String> alcancadas;
}

/// Busca em largura repetida: a cada rodada, as habilidades achadas abrem novas portas.
Resultado mundoCompletavel({
  required String inicio,
  required String fim,
  required List<Ligacao> ligacoes,
  required Map<String, String> habilidadeNaSala,   // sala -> habilidade que se pega lá
}) {
  final habilidades = <String>{};
  var alcancadas = <String>{};
  while (true) {
    // FAÇA: BFS a partir de 'inicio' usando só ligações cuja exigência está em 'habilidades'
    // FAÇA: junte as habilidades das salas alcançadas; se nada novo apareceu, pare
    break;
  }
  return Resultado(alcancadas.contains(fim), alcancadas);
}
