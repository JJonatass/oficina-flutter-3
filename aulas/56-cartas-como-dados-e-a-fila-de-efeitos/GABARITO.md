# Gabarito da Aula 56

## Motor.jogar e resolver

```dart
Future<void> jogar(Carta c, Combatente caramelo, Combatente alvo) async {
    if (resolvendo || caramelo.energia < c.custo) return;
    caramelo.energia -= c.custo;
    for (final e in c.efeitos) {
      fila.add(EfeitoNaFila(e, caramelo, e.tipo == TipoEfeito.bloqueio || e.tipo == TipoEfeito.forca ? caramelo : alvo));
    }
    await resolver();
  }

  Future<void> resolver() async {
    resolvendo = true;
    while (fila.isNotEmpty) {
      final f = fila.removeFirst();
      var resultado = f.efeito.valor;
      switch (f.efeito.tipo) {
        case TipoEfeito.dano:
          var d = f.efeito.valor + f.autor.forca;
          if (f.autor.temEstado('fraco')) d = (d * 0.75).floor();
          if (f.alvo.temEstado('vulneravel')) d = (d * 1.5).floor();
          final absorvido = d.clamp(0, f.alvo.bloqueio);
          f.alvo.bloqueio -= absorvido;
          f.alvo.vida -= d - absorvido;
          resultado = d - absorvido;
        case TipoEfeito.bloqueio:
          f.alvo.bloqueio += f.efeito.valor;
        case TipoEfeito.comprar:
          f.autor.comprar?.call(f.efeito.valor);
        case TipoEfeito.aplicar:
          f.alvo.aplicar(f.efeito.estado!, f.efeito.valor);
        case TipoEfeito.forca:
          f.alvo.forca += f.efeito.valor;
      }
      await animar(f, resultado);
    }
    resolvendo = false;
  }
// Começo do turno do caramelo: energia = 3; bloqueio = 0; comprar(5).
```
