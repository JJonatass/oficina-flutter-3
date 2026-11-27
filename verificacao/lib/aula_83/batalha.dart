// Copiado de uma aula anterior do mesmo projeto.
// Modelo pronto: o estado da batalha e as consultas que os comandos e a IA usam.
import 'dart:math';

import 'combate.dart';
import 'movimento.dart';
import 'unidade.dart';

class Batalha {
  Batalha({required this.mapa, required this.unidades, required this.defesa, required this.bloqueiaVisao});
  final Mapa mapa;
  final List<Unidade> unidades;
  final int Function(Point<int> casa) defesa;
  final bool Function(Point<int> casa) bloqueiaVisao;

  int defesaTerreno(Point<int> p) => defesa(p);

  Unidade? unidadeEm(Point<int> p) {
    for (final u in unidades) {
      if (u.vivo && u.pos == p) return u;
    }
    return null;
  }

  Iterable<Unidade> inimigosDe(Unidade u) => unidades.where((o) => o.vivo && o.lado != u.lado);

  static int distancia(Point<int> a, Point<int> b) => (a.x - b.x).abs() + (a.y - b.y).abs();

  /// Casas onde a unidade pode terminar o movimento (atravessa aliados, não para sobre eles).
  Iterable<Point<int>> casasOndePodeParar(Unidade u) {
    final a = alcance(mapa, u.pos, u.movimento, (p) {
      final o = unidadeEm(p);
      return o != null && o.lado != u.lado;
    });
    return a.custo.keys.where((p) {
      final o = unidadeEm(p);
      return o == null || o == u;
    });
  }

  /// Casas que a unidade atacaria se estivesse em [casa].
  Iterable<Point<int>> casasAtacaveisDe(Unidade u, Point<int> casa) sync* {
    for (var dy = -u.alcanceMax; dy <= u.alcanceMax; dy++) {
      for (var dx = -u.alcanceMax; dx <= u.alcanceMax; dx++) {
        final p = Point(casa.x + dx, casa.y + dy);
        final d = dx.abs() + dy.abs();
        if (d < u.alcanceMin || d > u.alcanceMax) continue;
        if (p.x < 0 || p.y < 0 || p.x >= mapa.largura || p.y >= mapa.altura) continue;
        if (temVisao(casa, p, bloqueiaVisao)) yield p;
      }
    }
  }

  bool podeAtacarDe(Unidade u, Point<int> casa, Unidade alvo) {
    final d = distancia(casa, alvo.pos);
    return d >= u.alcanceMin && d <= u.alcanceMax && temVisao(casa, alvo.pos, bloqueiaVisao);
  }

  /// Ataque e contra-ataque com a fórmula da Aula 81 e um Random com semente.
  void resolverCombate(Unidade atacante, Unidade alvo, Random rnd) {
    final pv = prever(atacante, alvo, defesaTerreno(alvo.pos), defesaTerreno(atacante.pos));
    int golpe(int dano, double acerto) {
      if (rnd.nextDouble() >= acerto) return 0;
      return rnd.nextDouble() < 0.05 ? dano * 2 : dano;
    }

    alvo.vida = max(0, alvo.vida - golpe(pv.dano, pv.acerto));
    if (alvo.vivo && pv.temContra) {
      atacante.vida = max(0, atacante.vida - golpe(pv.contraDano, pv.contraAcerto));
    }
  }
}
