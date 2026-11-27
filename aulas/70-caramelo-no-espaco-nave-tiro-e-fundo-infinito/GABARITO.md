# Gabarito da Aula 70

## update e arrastar

```dart
@override
  void update(double dt) {
    final dir = entrada.length2 > 1 ? entrada.normalized() : entrada;
    position += dir * (foco ? velocidadeFoco : velocidade) * dt;
    _prender();
    _recarga -= dt;
    if (atirando && _recarga <= 0) {
      _recarga = cadencia;
      atirar?.call(position + Vector2(0, -24));
    }
  }

  void arrastar(Vector2 delta) {
    position += delta;
    _prender();
  }

  void _prender() {
    position.x = position.x.clamp(limite.left, limite.right);
    position.y = position.y.clamp(limite.top, limite.bottom);
  }
```
