# Gabarito da Aula 26

## Halo e Rastro

```dart
// Halo.render
  @override
  void render(Canvas canvas) {
    final pai = parent! as PositionComponent;
    final c = Offset(pai.size.x / 2, pai.size.y / 2);
    canvas.drawCircle(c, raio, Paint()
      ..blendMode = BlendMode.plus
      ..shader = RadialGradient(colors: [cor.withValues(alpha: 0.55), cor.withValues(alpha: 0)])
          .createShader(Rect.fromCircle(center: c, radius: raio)));
  }

// Rastro
  @override
  void update(double dt) {
    _pontos.addFirst(parent.absoluteCenter.toOffset());
    while (_pontos.length > tamanho) { _pontos.removeLast(); }
  }

  @override
  void render(Canvas canvas) {
    final pts = _pontos.map((p) => parent.absoluteToLocal(Vector2(p.dx, p.dy)).toOffset()).toList();
    for (var i = 0; i < pts.length - 1; i++) {
      final a = 1 - i / pts.length;
      canvas.drawLine(pts[i], pts[i + 1], Paint()
        ..color = cor.withValues(alpha: 0.6 * a)
        ..strokeWidth = 2 * a);
    }
  }
// Um tiro do pool (Aula 21) precisa limpar _pontos em reiniciar().
```

## tela.frag (acréscimos)

```dart
uniform vec2 uTamanho;     // 0, 1
uniform float uDano;       // 2
uniform float uSaturacao;  // 3
uniform float uContraste;  // 4
uniform sampler2D uImagem;

// depois da vinheta e antes do clarão de dano:
float cinza = dot(cor.rgb, vec3(0.299, 0.587, 0.114));
cor.rgb = mix(vec3(cinza), cor.rgb, uSaturacao);
cor.rgb = clamp((cor.rgb - 0.5) * uContraste + 0.5, 0.0, 1.0);

// EfeitoTela: ..setFloat(3, saturacao)..setFloat(4, contraste)
```
