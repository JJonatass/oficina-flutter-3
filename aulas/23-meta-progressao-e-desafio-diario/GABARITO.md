# Gabarito da Aula 23

## meta_cubit.dart

```dart
static const _chave = 'masmorra.meta';

  Future<void> carregar() async {
    final t = (await SharedPreferences.getInstance()).getString(_chave);
    if (t != null) emit(MetaEstado.fromJson(jsonDecode(t)));
  }

  Future<void> _salvar() async =>
      (await SharedPreferences.getInstance()).setString(_chave, jsonEncode(state.toJson()));

  void ganhar(int m) {
    emit(MetaEstado(moedas: state.moedas + m, liberados: state.liberados));
    _salvar();
  }

  bool comprar(String item) {
    final preco = precos[item]!;
    if (state.liberados.contains(item) || state.moedas < preco) return false;
    emit(MetaEstado(moedas: state.moedas - preco, liberados: {...state.liberados, item}));
    _salvar();
    return true;
  }
```

## Começar uma partida

```dart
PartidaCubit novaPartida({required bool diario, required MetaEstado meta}) {
  final semente = diario ? sementeDoDia() : DateTime.now().millisecondsSinceEpoch;
  var atributos = const Atributos();
  if (!diario) {
    if (meta.liberados.contains('vida_extra')) atributos = atributos.copyWith(vidaMax: 4);
    if (meta.liberados.contains('ima')) atributos = atributos.copyWith(ima: 40);
  }
  return PartidaCubit(semente: semente, atributos: atributos);
}
```
