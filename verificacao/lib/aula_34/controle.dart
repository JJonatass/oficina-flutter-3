// Copiado de uma aula anterior do mesmo projeto.
import 'dart:collection';

class Entrada {
  Entrada(this.direcao, this.socoFraco, this.socoForte, this.chute);
  final int direcao;            // 1 a 9, já espelhada para quem olha à direita
  final bool socoFraco, socoForte, chute;   // apertados NESTE quadro
  bool get algumSoco => socoFraco || socoForte;
}

class Controle {
  bool esq = false, dir = false, cima = false, baixo = false;
  bool _sf = false, _sF = false, _ch = false;   // apertos pendentes
  final historico = ListQueue<Entrada>();

  void apertar({bool socoFraco = false, bool socoForte = false, bool chute = false}) {
    _sf |= socoFraco; _sF |= socoForte; _ch |= chute;
  }

  /// Chamado 1 vez por quadro pelo lutador.
  void registrar(bool olhaDireita) {
    final h = (dir ? 1 : 0) - (esq ? 1 : 0);
    final frente = olhaDireita ? h : -h;
    final v = (cima ? 1 : 0) - (baixo ? 1 : 0);
    final d = 5 + frente + v * 3;            // notação numérica
    historico.addLast(Entrada(d, _sf, _sF, _ch));
    if (historico.length > 30) historico.removeFirst();
    _sf = _sF = _ch = false;
  }

  Entrada get atual => historico.last;

  /// ↓ ↘ → + soco: 2, 3, 6 nessa ordem nos últimos 15 quadros e um soco nos últimos 4.
  bool leuMeiaLua() {
    // FAÇA
    return false;
  }

  /// → → : frente, solta, frente de novo em até 12 quadros.
  bool leuCorrida() {
    // FAÇA
    return false;
  }
}
