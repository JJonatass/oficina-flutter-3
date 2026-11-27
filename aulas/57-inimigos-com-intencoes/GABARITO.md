# Gabarito da Aula 57

## escolherProxima e valorMostrado

```dart
void escolherProxima() {
    _i = (_i + 1) % padrao.length;
    var candidata = padrao[_i];
    final repetiu = _ultimas.length >= 2 &&
        _ultimas[_ultimas.length - 1] == candidata.tipo &&
        _ultimas[_ultimas.length - 2] == candidata.tipo;
    if (repetiu) {
      final outras = padrao.where((p) => p.tipo != candidata.tipo).toList();
      if (outras.isNotEmpty) candidata = outras[rnd.nextInt(outras.length)];
    }
    _ultimas.add(candidata.tipo);
    if (_ultimas.length > 3) _ultimas.removeAt(0);
    proxima = candidata;
  }

  int valorMostrado(Combatente alvo) {
    if (proxima.tipo != TipoIntencao.ataque) return proxima.valor;
    var d = proxima.valor + forca;
    if (temEstado('fraco')) d = (d * 0.75).floor();
    if (alvo.temEstado('vulneravel')) d = (d * 1.5).floor();
    return d;
  }
// Ícone: proxima.vezes > 1 mostra '${valorMostrado(c)} × ${proxima.vezes}'.
```
