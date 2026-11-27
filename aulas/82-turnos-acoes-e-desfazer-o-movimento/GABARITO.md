# Gabarito da Aula 82

## Mover e Historico.desfazer

```dart
@override
  void executar(Batalha b) {
    _origem = unidade.pos;
    unidade.pos = destino;
    unidade.estado = EstadoUnidade.moveu;
  }

  @override
  void desfazer(Batalha b) {
    unidade.pos = _origem;
    unidade.estado = EstadoUnidade.pronta;
  }

  bool desfazer(Batalha b) {
    if (comandos.isEmpty || !comandos.last.desfazivel) return false;
    final c = comandos.removeLast();
    if (c is Mover && c.unidade.estado != EstadoUnidade.moveu) {
      comandos.add(c);                 // já agiu depois de mover: não volta
      return false;
    }
    c.desfazer(b);
    return true;
  }
// Replay: final nova = Batalha.do(mapaInicial); for (final c in gravados) c.executar(nova);
```
