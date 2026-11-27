# Gabarito da Aula 32

## leuMeiaLua e leuCorrida

```dart
bool leuMeiaLua() {
    final h = historico.toList();
    final n = h.length;
    final soco = h.skip((n - 4).clamp(0, n)).any((e) => e.algumSoco);
    if (!soco) return false;
    var procurando = 6;
    for (var i = n - 1; i >= 0 && i >= n - 15; i--) {
      final d = h[i].direcao;
      if (d == procurando) {
        if (procurando == 6) {
          procurando = 3;
        } else if (procurando == 3) {
          procurando = 2;
        } else {
          return true;     // achou 2 → 3 → 6
        }
      }
    }
    return false;
  }

  bool leuCorrida() {
    final h = historico.toList();
    final n = h.length;
    if (n < 3 || h[n - 1].direcao != 6 || h[n - 2].direcao == 6) return false;  // acabou de apertar
    var soltou = false;
    for (var i = n - 2; i >= 0 && i >= n - 12; i--) {
      if (h[i].direcao != 6) {
        soltou = true;
      } else if (soltou) {
        return true;
      }
    }
    return false;
  }
```

## Cancelamento no Lutador.quadro

```dart
if (estado == EstadoLuta.atacando && golpeNome == 'soco_fraco' && jaAcertou &&
        controle.leuMeiaLua() && !game.latidoNaTela(this)) {
      atacar('especial');          // ficha do especial: preparação 10, solta o latido no quadro 11
    }
    if (estado == EstadoLuta.atacando && golpeNome == 'especial' && quadroNoEstado == 11) {
      game.soltarLatido(this);
    }
```
