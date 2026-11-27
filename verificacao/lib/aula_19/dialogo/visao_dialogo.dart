import 'dart:async';

import 'package:flutter/foundation.dart';
import 'package:jenny/jenny.dart';

/// Ponte entre o jenny e o overlay Flutter 'dialogo'.
class VisaoDialogo extends DialogueView {
  VisaoDialogo({required this.abrir, required this.fechar});
  final VoidCallback abrir, fechar;

  final fala = ValueNotifier<String>('');
  final quem = ValueNotifier<String>('');
  final opcoes = ValueNotifier<List<String>>([]);
  Completer<int>? _resposta;

  /// O overlay chama: -1 = continuar, 0..n = escolha.
  void responder(int i) => _resposta?.complete(i);

  @override
  FutureOr<void> onDialogueStart() {
    abrir();
  }

  @override
  FutureOr<void> onDialogueFinish() {
    fechar();
  }

  @override
  FutureOr<bool> onLineStart(DialogueLine line) async {
    // FAÇA: preencha quem/fala, limpe opcoes e espere responder(-1)
    return true;
  }

  @override
  FutureOr<int?> onChoiceStart(DialogueChoice choice) async {
    // FAÇA: preencha opcoes com o texto das disponíveis e devolva o índice escolhido
    return 0;
  }
}
