# Gabarito da Aula 24

## CamadaLuz.render

```dart
@override
  void render(Canvas canvas) {
    final area = (game as dynamic).camera.visibleWorldRect as Rect;
    final luzes = game.descendants().whereType<FonteDeLuz>().toList();

    canvas.saveLayer(area, Paint());
    canvas.drawRect(area, Paint()..color = ambiente);
    for (final l in luzes) {
      final c = l.absoluteCenter.toOffset();
      canvas.drawCircle(c, l.raioLuz, Paint()
        ..blendMode = BlendMode.dstOut
        ..shader = RadialGradient(colors: [
          Color.fromRGBO(255, 255, 255, l.intensidade),
          const Color(0x00FFFFFF),
        ]).createShader(Rect.fromCircle(center: c, radius: l.raioLuz)));
    }
    canvas.restore();

    for (final l in luzes) {
      final c = l.absoluteCenter.toOffset();
      canvas.drawCircle(c, l.raioLuz, Paint()
        ..blendMode = BlendMode.plus
        ..shader = RadialGradient(colors: [
          l.corLuz.withValues(alpha: 0.25 * l.intensidade),
          l.corLuz.withValues(alpha: 0),
        ]).createShader(Rect.fromCircle(center: c, radius: l.raioLuz)));
    }
  }
// Em versões antigas do Flutter, troque withValues(alpha: x) por withOpacity(x).
```

## Tocha.update e uso

```dart
@override
  void update(double dt) {
    super.update(dt);
    _t += dt;
    raioLuz = 60 + sin(_t * 7) * 3 + sin(_t * 13) * 2;
  }

// Caramelo:  class CarameloTop ... with FonteDeLuz  ->  no onLoad: raioLuz = 90;
// Tiro:      class Tiro ... with FonteDeLuz       ->  raioLuz = 16; corLuz = Color(0xFF66DDFF);
// Jogo:      world.add(CamadaLuz());
```
