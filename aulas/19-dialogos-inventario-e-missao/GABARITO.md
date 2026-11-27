# Gabarito da Aula 19

## visao_dialogo.dart (métodos)

```dart
@override
  FutureOr<bool> onLineStart(DialogueLine line) async {
    quem.value = line.character?.name ?? '';
    fala.value = line.text;
    opcoes.value = [];
    _resposta = Completer<int>();
    await _resposta!.future;
    return true;
  }

  @override
  FutureOr<int?> onChoiceStart(DialogueChoice choice) async {
    final disponiveis = [
      for (var i = 0; i < choice.options.length; i++)
        if (choice.options[i].isAvailable) i
    ];
    opcoes.value = [for (final i in disponiveis) choice.options[i].text];
    _resposta = Completer<int>();
    final escolhida = await _resposta!.future;
    return disponiveis[escolhida];
  }
```

## bairro_cubit.dart

```dart
static const _chave = 'bairro.estado';

  Future<void> carregar() async {
    final p = await SharedPreferences.getInstance();
    final t = p.getString(_chave);
    if (t != null) emit(BairroEstado.fromJson(jsonDecode(t)));
  }

  Future<void> _salvar() async {
    final p = await SharedPreferences.getInstance();
    await p.setString(_chave, jsonEncode(state.toJson()));
  }

  void pegar(String item) {
    emit(BairroEstado(itens: [...state.itens, item], missao: state.missao));
    _salvar();
  }

  void entregar(String item) {
    emit(BairroEstado(itens: [...state.itens]..remove(item), missao: state.missao));
    _salvar();
  }

  void avancarMissao(int n) {
    if (n <= state.missao) return;
    emit(BairroEstado(itens: state.itens, missao: n));
    _salvar();
  }
```

## Iniciar um diálogo (no jogo)

```dart
late final YarnProject yarn;
late final VisaoDialogo visao;

// onLoad
yarn = YarnProject()..parse(await rootBundle.loadString('assets/dialogos/bairro.yarn'));
visao = VisaoDialogo(
  abrir: () { pauseEngine(); overlays.add('dialogo'); },
  fechar: () { overlays.remove('dialogo'); resumeEngine(); },
);

Future<void> conversar(String no) async {
  // passe o andamento da missão para o Yarn antes de começar
  yarn.variables.setVariable(r'$missao', cubit.state.missao);
  await DialogueRunner(yarnProject: yarn, dialogueViews: [visao]).startDialogue(no);
  final m = yarn.variables.getNumericValue(r'$missao').toInt();
  cubit.avancarMissao(m);          // o Yarn pode ter mudado a missão
}
// Confira os nomes de setVariable/getNumericValue na versão do jenny instalada.
```
