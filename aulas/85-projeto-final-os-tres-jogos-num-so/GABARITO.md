# Gabarito da Aula 85

## campanha_cubit.dart

```dart
static const _chave = 'aventura.campanha';

  Future<void> carregar() async {
    final t = (await SharedPreferences.getInstance()).getString(_chave);
    if (t != null) emit(Campanha.fromJson(jsonDecode(t)));
  }

  Future<void> _salvar() async =>
      (await SharedPreferences.getInstance()).setString(_chave, jsonEncode(state.toJson()));

  void concluirFase(int n, int ossos) {
    final nova = recompensas[n];
    emit(Campanha(
      fases: {...state.fases, n},
      habilidades: {...state.habilidades, if (nova != null) nova},
      moedas: state.moedas + ossos,
      missao: state.missao,
    ));
    _salvar();
  }

  void ganharMoedas(int m) {
    emit(Campanha(fases: state.fases, habilidades: state.habilidades,
        moedas: state.moedas + m, missao: state.missao));
    _salvar();
  }
```

## Pulo duplo no caramelo de plataforma

```dart
// CarameloGame recebe as habilidades ao ser criado:
//   CarameloGame(cubit: ..., habilidades: campanha.state.habilidades)

int _pulosNoAr = 0;

// no update, depois do pulo normal:
if (noChao) _pulosNoAr = 0;
if (_desdePedido < tempoBuffer && !noChao && _desdeChao >= tempoCoyote &&
    game.habilidades.contains('pulo_duplo') && _pulosNoAr == 0) {
  velocidade.y = -forcaPulo * 0.85;
  _pulosNoAr = 1;
  _desdePedido = 1;
  poeira();
}
```
