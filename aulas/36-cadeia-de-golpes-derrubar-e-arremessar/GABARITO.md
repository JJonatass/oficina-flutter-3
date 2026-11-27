# Gabarito da Aula 36

## apertouSoco e registrarAcerto

```dart
void apertouSoco() {
    if (golpeNome == null) {
      _elo = 0;
      comecarGolpe(cadeia[0]);
      return;
    }
    final g = golpes[golpeNome]!;
    final depoisDoAtivo = quadroGolpe > g.preparacao + g.ativo;
    if (_acertouElo && depoisDoAtivo && _elo < cadeia.length - 1) {
      _elo++;
      comecarGolpe(cadeia[_elo]);
    }
  }

  void registrarAcerto(Brigao alvo) {
    jaAcertou.add(alvo);
    _acertouElo = true;
    combo.somar();
    if (golpeNome == 'finalizador') {
      alvo.derrubar(olhaDireita ? 1 : -1);
    } else {
      alvo.atordoar(16);
    }
  }

// No inimigo:
  void derrubar(int direcao) {
    estado = EstadoBrigao.derrubado;
    vz = 10; vx = 6.0 * direcao;      // arco: z sobe e cai
    quadroNoEstado = 0;
  }
// derrubado: quando z volta a 0, fica 40 quadros no chão; depois levantando: 30 quadros invencível, piscando.
// Ao fim do golpe (quadroGolpe > g.total) sem novo aperto: golpeNome = null e _elo = 0.
```
