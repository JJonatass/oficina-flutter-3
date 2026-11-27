# Gabarito da Aula 60

## avancar e proximoDia

```dart
void avancar(double dt) {
    if (pausado) return;
    _acumulado += dt;
    while (_acumulado >= segundosPorPasso) {
      _acumulado -= segundosPorPasso;
      minutos += 10;
      _eventos.add(NovaHora(minutos));
      if (minutos >= 26 * 60) {
        desmaiar();
        return;
      }
    }
  }

  void proximoDia() {
    minutos = 6 * 60;
    _acumulado = 0;
    dia++;
    if (dia > 28) {
      dia = 1;
      final proxima = (estacao.index + 1) % 4;
      if (proxima == 0) ano++;
      estacao = Estacao.values[proxima];
      _eventos.add(NovaEstacao(estacao));
    }
    _eventos.add(NovoDia(dia, estacao));
  }
// Na cama: relogio.proximoDia(); caramelo.energia = caramelo.energiaMax; await salvar();
```
