# Gabarito da Aula 74

## levarDano, update e contarRaspoes

```dart
void levarDano(int d) {
    if (invulneravel || fase == FaseChefe.derrotado) return;
    final antes = vida / vidaMax;
    vida = (vida - d).clamp(0, vidaMax);
    final agora = vida / vidaMax;
    if (vida == 0) {
      fase = FaseChefe.derrotado;
      limparBalas?.call();
    } else if (antes > 0.7 && agora <= 0.7) {
      _entrar(FaseChefe.fase2);
    } else if (antes > 0.35 && agora <= 0.35) {
      _entrar(FaseChefe.fase3);
    }
  }

  void _entrar(FaseChefe f) {
    _proxima = f;
    fase = FaseChefe.transicao;
    _tTransicao = 0;
    limparBalas?.call();
  }

  void update(double dt) {
    if (fase != FaseChefe.transicao) return;
    _tTransicao += dt;
    if (_tTransicao >= 2) fase = _proxima!;
  }

int contarRaspoes(CampoDeBalas c, double nx, double ny, double raioRaspar) {
  var n = 0;
  final r2 = raioRaspar * raioRaspar;
  for (var i = 0; i < c.ativas; i++) {
    if (c.raspada[i] == 1) continue;
    final dx = c.x[i] - nx, dy = c.y[i] - ny;
    if (dx * dx + dy * dy < r2) {
      c.raspada[i] = 1;
      n++;
    }
  }
  return n;
}
// Lembre de copiar raspada[] junto com x, y, vx, vy ao remover uma bala no CampoDeBalas.
```
