# Gabarito da Aula 34

## IaLuta.quadro e decidir

```dart
void quadro() {
    final o = eu.oponente;
    _vista.addLast(Percepcao((o.position.x - eu.position.x).abs(), o.estaAtacando,
        o.estaRecuperando, eu.game.latidoVindoPara(eu)));
    if (_vista.length <= nivel.atraso) return;          // ainda não "viu" nada
    final p = _vista.removeFirst();

    if (_restante <= 0) decidir(p);
    _restante--;

    final frente = eu.olhaDireita;
    c.esq = c.dir = c.cima = c.baixo = false;
    switch (_acao) {
      case 'frente': if (frente) c.dir = true; else c.esq = true;
      case 'recuar': if (frente) c.esq = true; else c.dir = true;
      case 'defender': if (frente) c.esq = true; else c.dir = true;
      case 'defender_baixo': c.baixo = true; if (frente) c.esq = true; else c.dir = true;
      case 'pular': c.cima = true; if (frente) c.dir = true; else c.esq = true;
      case 'soco_fraco': c.apertar(socoFraco: true); _acao = 'esperar';
      case 'soco_forte': c.apertar(socoForte: true); _acao = 'esperar';
      case 'chute_baixo': c.baixo = true; c.apertar(chute: true); _acao = 'esperar';
      case 'latido': _meiaLua();
    }
  }

  int _passoLatido = 0;
  void _meiaLua() {        // 2, 3, 6 + soco em quadros seguidos
    final f = eu.olhaDireita;
    switch (_passoLatido++) {
      case 0: c.baixo = true;
      case 1: c.baixo = true; if (f) c.dir = true; else c.esq = true;
      case 2: if (f) c.dir = true; else c.esq = true; c.apertar(socoFraco: true);
      default: _acao = 'esperar'; _passoLatido = 0;
    }
  }

  String _sortear(Map<String, int> pesos) {
    final total = pesos.values.reduce((a, b) => a + b);
    var r = rnd.nextInt(total);
    for (final e in pesos.entries) {
      if (r < e.value) return e.key;
      r -= e.value;
    }
    return pesos.keys.last;
  }

  void decidir(Percepcao p) {
    _passoLatido = 0;
    if (p.latidoVindo) {
      _acao = rnd.nextDouble() < 0.4 ? 'pular' : 'defender'; _restante = 20; return;
    }
    if (p.oponenteAtacando && rnd.nextDouble() < nivel.defesa) {
      _acao = 'defender'; _restante = 14; return;
    }
    if (p.oponenteRecuperando && p.distancia < 170 && rnd.nextDouble() < nivel.punicao) {
      _acao = 'soco_forte'; _restante = 1; return;
    }
    if (p.distancia > 320) {
      _acao = _sortear({'frente': 50, 'latido': 25, 'esperar': 25});
      _restante = _acao == 'latido' ? 4 : 20;
    } else {
      _acao = _sortear({'soco_fraco': 30, 'chute_baixo': 25, 'soco_forte': 15, 'recuar': 15, 'frente': 15});
      _restante = (_acao == 'recuar' || _acao == 'frente') ? 12 : 1;
    }
  }
// No Lutador: estaAtacando = atacando e ainda antes do fim dos quadros ativos;
// estaRecuperando = atacando e já na recuperação. No jogo: latidoVindoPara(l) = existe latido do oponente indo na direção de l.
```
