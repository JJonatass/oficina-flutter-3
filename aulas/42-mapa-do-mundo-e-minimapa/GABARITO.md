# Gabarito da Aula 42

## PintorMapa.paint

```dart
@override
  void paint(Canvas canvas, Size size) {
    final fundo = Paint()..color = const Color(0xFF243246);
    final borda = Paint()
      ..color = const Color(0xFFB8C6D8)
      ..style = PaintingStyle.stroke
      ..strokeWidth = 2;
    final destaque = Paint()..color = const Color(0xFFFFD24A);
    for (final e in salas.entries) {
      if (!visitadas.contains(e.key)) continue;
      final s = e.value;
      final r = Rect.fromLTWH(s.x * celula, s.y * celula, s.largura * celula, s.altura * celula).deflate(2);
      canvas.drawRect(r, e.key == atual && piscando ? destaque : fundo);
      canvas.drawRect(r, borda);
    }
  }
// Portas: para cada Ligacao entre duas salas visitadas, um traço curto no meio da borda comum;
// vermelho se l.exige != null e o caramelo ainda não tem a habilidade.
// O piscar vem de um Timer.periodic de 400 ms no widget que usa o pintor.
```
