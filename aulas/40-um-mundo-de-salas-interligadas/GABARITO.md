# Gabarito da Aula 40

## entrarNaSala

```dart
Future<void> entrarNaSala(String nome, String portaChegada) async {
    if (trocando) return;
    trocando = true;
    await escurecer();                       // OpacityEffect de 0,2 s num retângulo preto do viewport
    pauseLogica = true;

    _mapa?.removeFromParent();
    world.children.whereType<ObjetoDaSala>().forEach((o) => o.removeFromParent());

    final sala = salas[nome]!;
    _mapa = await montarFase(
      world,
      arquivo: sala.arquivo,
      parede: (pos, tam) => Plataforma(position: pos, size: tam),
      objeto: (tipo, pos, props) {
        if (tipo == 'fim') {
          final porta = props['porta'] as String? ?? '';
          world.add(PortaDaSala(position: pos, porta: porta, sala: sala));
          if (porta == portaChegada) caramelo.position.setFrom(pos + Vector2(0, bloco * 2));
        }
        // ossos, inimigos e itens como nas outras partes
      },
    );
    camera.setBounds(Rectangle.fromLTWH(0, 0, _mapa!.width, _mapa!.height), considerViewport: true);
    camera.viewfinder.position = caramelo.position.clone();

    salaAtual = nome;
    pauseLogica = false;
    await clarear();
    trocando = false;
  }
// No Ateliê de Mapas, dê a cada objeto Chegada uma propriedade "porta" (ex.: leste) no código exportado,
// ou use o nome do arquivo e a posição: o importante é a porta saber seu nome.
```
