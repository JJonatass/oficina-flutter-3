# Gabarito da Aula 48

## render (trecho principal)

```dart
void trapezio(Canvas c, Color cor, double x1, double y1, double w1, double x2, double y2, double w2) {
    c.drawPath(Path()
      ..moveTo(x1 - w1, y1)..lineTo(x2 - w2, y2)..lineTo(x2 + w2, y2)..lineTo(x1 + w1, y1)..close(),
      Paint()..color = cor);
  }

  @override
  void render(Canvas canvas) {
    final w = size.x, h = size.y, total = segmentos.length * compSegmento;
    final base = (posicao ~/ compSegmento) % segmentos.length;
    // calcula as linhas da frente para o fundo (para acumular a curva) e desenha do fundo para a frente
    final linhas = <List<double>>[];
    double x = 0, dx = 0;
    for (var n = 1; n <= distanciaVisao; n++) {
      final s = segmentos[(base + n) % segmentos.length];
      var zRel = s.z - posicao;
      if (zRel <= 0) zRel += total;
      final esc = profundidade / (zRel / 1000);
      linhas.add([
        w / 2 + esc * (x - xJogador * larguraPista) / 1000 * w / 2,
        h / 2 - esc * (s.y - alturaCamera) / 1000 * h / 2,
        esc * larguraPista / 1000 * w / 2,
        s.escuro ? 1 : 0,
      ]);
      x += dx;
      dx += s.curva;
    }
    for (var i = linhas.length - 1; i > 0; i--) {
      final perto = linhas[i - 1], longe = linhas[i];
      if (perto[1] <= longe[1]) continue;              // escondido atrás de uma colina
      final escuro = perto[3] == 1;
      canvas.drawRect(Rect.fromLTRB(0, longe[1], w, perto[1]),
          Paint()..color = escuro ? const Color(0xFF3E8E3A) : const Color(0xFF4FA845));
      trapezio(canvas, escuro ? const Color(0xFFC0392B) : const Color(0xFFF2F2F2),
          perto[0], perto[1], perto[2] * 1.12, longe[0], longe[1], longe[2] * 1.12);
      trapezio(canvas, escuro ? const Color(0xFF6B6B6B) : const Color(0xFF737373),
          perto[0], perto[1], perto[2], longe[0], longe[1], longe[2]);
    }
  }
// Força centrífuga falsa: xJogador -= curvaDoSegmentoAtual × velocidade/velMax × 0,02 a cada passo.
```
