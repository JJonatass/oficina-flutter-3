import 'dart:math';

import '../batalha/batalha.dart';

class Relatorio {
  Relatorio(this.vitorias, this.turnosMedios, this.vidaQueSobra);
  final double vitorias, turnosMedios, vidaQueSobra;
  @override
  String toString() =>
      'vitórias ${(vitorias * 100).toStringAsFixed(0)}% · turnos ${turnosMedios.toStringAsFixed(1)} · '
      'vida ${(vidaQueSobra * 100).toStringAsFixed(0)}%';
}

/// Roda [n] batalhas sem tela. [criar] monta heróis e inimigos novos a cada batalha.
Future<Relatorio> simular(int n, Batalha Function(Random rnd) criar, Acao Function(Lutador, Batalha, Random) iaHeroi,
    Acao Function(Lutador, Batalha, Random) iaInimigo, {int semente = 1}) async {
  final rnd = Random(semente);
  var vitorias = 0, turnos = 0;
  var vida = 0.0;
  for (var i = 0; i < n; i++) {
    final b = criar(rnd)..comecar();
    var t = 0;
    // FAÇA: enquanto a fase não for vitória/derrota (e t < 200): escolha a ação do atual
    //       (herói ou inimigo) e await b.executar(acao); t++
    // FAÇA: some vitórias, turnos e a fração de vida que sobrou nos heróis
  }
  return Relatorio(vitorias / n, turnos / n, vida / n);
}
