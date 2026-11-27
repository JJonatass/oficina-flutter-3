# Gabarito da Aula 71

## disparar, atualizar e render

```dart
void disparar(double px, double py, double pvx, double pvy, int t) {
    if (ativas >= capacidade) return;
    x[ativas] = px; y[ativas] = py; vx[ativas] = pvx; vy[ativas] = pvy; tipo[ativas] = t;
    ativas++;
  }

  bool atualizar(double dt, double nx, double ny, double raio) {
    var acertou = false;
    final r2 = (raio + 4) * (raio + 4);
    var i = 0;
    while (i < ativas) {
      x[i] += vx[i] * dt;
      y[i] += vy[i] * dt;
      if (!area.inflate(16).contains(Offset(x[i], y[i]))) {
        ativas--;                                  // copia a última para cá
        x[i] = x[ativas]; y[i] = y[ativas]; vx[i] = vx[ativas]; vy[i] = vy[ativas]; tipo[i] = tipo[ativas];
        continue;                                  // não avança i: a bala copiada ainda não foi movida
      }
      final dx = x[i] - nx, dy = y[i] - ny;
      if (dx * dx + dy * dy < r2) acertou = true;
      i++;
    }
    return acertou;
  }

  @override
  void render(Canvas canvas) {
    final transf = <RSTransform>[], rects = <Rect>[];
    for (var i = 0; i < ativas; i++) {
      final r = recortes[tipo[i]];
      transf.add(RSTransform.fromComponents(rotation: 0, scale: 1,
          anchorX: r.width / 2, anchorY: r.height / 2, translateX: x[i], translateY: y[i]));
      rects.add(r);
    }
    canvas.drawAtlas(atlas, transf, rects, null, null, null, Paint());
  }
// Atenção: a bala copiada é movida duas vezes neste quadro? Não: 'continue' sem i++ faz ela ser processada
// agora, e ela ainda não tinha sido movida, porque vinha do fim da lista.
```
