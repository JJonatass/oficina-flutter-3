# Gabarito da Aula 25

## Sombra.render

```dart
@override
  void render(Canvas canvas) {
    final pai = parent as PositionComponent;
    final escala = (1 - altura / 40).clamp(0.4, 1.0);
    final w = largura * escala, h = w * 0.35;
    final centro = Offset(pai.size.x / 2, pai.size.y + altura - 1);
    canvas.drawOval(
      Rect.fromCenter(center: centro, width: w, height: h),
      Paint()..color = Color.fromRGBO(0, 0, 0, 0.45 * escala),
    );
  }
// Uso: caramelo.add(Sombra());  pombo.add(Sombra(altura: 10));
```

## CamadaFrente.render

```dart
@override
  void render(Canvas canvas) {
    final frente = mapa.tileMap.getLayer<TileLayer>('frente');
    final fundo = mapa.tileMap.map.layers.where((l) => l.name != 'frente').toList();
    if (frente == null) return;
    for (final l in fundo) { l.visible = false; }
    frente.visible = true;
    mapa.tileMap.render(canvas);
    frente.visible = false;
    for (final l in fundo) { l.visible = true; }
  }
// Mais simples e mais rápido para mapas grandes: dois .tmx (bairro.tmx e bairro_frente.tmx)
// e dois TiledComponent, o segundo com priority alta.
```
