# Gabarito da Aula 30

## LutaGame.update

```dart
@override
  void update(double dt) {
    super.update(dt);
    _acumulado += dt;
    while (_acumulado >= passo) {
      _acumulado -= passo;
      quadroDeLuta();
    }
    final meio = (p1.position.x + p2.position.x) / 2;
    camera.viewfinder.position = Vector2(meio.clamp(480, larguraArena - 480), 300);
  }
```

## Lutador.quadro

```dart
void quadro() {
    quadroNoEstado++;
    final noChao = position.y >= LutaGame.chaoY;
    final livre = estado == EstadoLuta.parado || estado == EstadoLuta.andando || estado == EstadoLuta.agachado;

    if (livre) {
      final deveOlharDireita = oponente.position.x > position.x;
      if (deveOlharDireita != olhaDireita) {
        olhaDireita = deveOlharDireita;
        flipHorizontally();
      }
      if (cima && noChao) {
        vy = -22;
        vx = ((dir ? 1 : 0) - (esq ? 1 : 0)) * 5.0;
        mudar(EstadoLuta.pulando);
      } else if (baixo) {
        vx = 0;
        mudar(EstadoLuta.agachado);
      } else {
        vx = ((dir ? 1 : 0) - (esq ? 1 : 0)) * 4.0;
        mudar(vx == 0 ? EstadoLuta.parado : EstadoLuta.andando);
      }
    }

    if (!noChao || vy < 0) vy += 1.1;
    position.x += vx;
    position.y += vy;
    if (position.y >= LutaGame.chaoY) {
      position.y = LutaGame.chaoY;
      vy = 0;
      if (estado == EstadoLuta.pulando) mudar(EstadoLuta.parado);
    }
    // não deixa um se afastar mais que a tela
    final dist = (position.x - oponente.position.x).abs();
    if (dist > 880) position.x -= vx;
    position.x = position.x.clamp(60, LutaGame.larguraArena - 60);
    if (animations?.containsKey(estado) ?? false) current = estado;   // a animação acompanha o estado
  }
```
