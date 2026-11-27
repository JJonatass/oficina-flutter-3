# Gabarito da Aula 11

## lib/componentes/caramelo.dart

```dart
if (_desdePedido < tempoBuffer && _desdeChao < tempoCoyote) {
      velocidade.y = -forcaPulo;
      _desdePedido = 1;
      _desdeChao = 1;
      Som.efeito('pulo.wav');
    }
    if (!segurandoPulo && velocidade.y < -60) {
      velocidade.y *= 0.5;
    }

  void aoPousar() {
    poeira();
    add(ScaleEffect.by(Vector2(1.25, 0.8),
        EffectController(duration: 0.06, alternate: true)));
  }

  void poeira() {
    final rnd = Random();
    parent?.add(ParticleSystemComponent(
      position: position.clone(),
      particle: Particle.generate(
        count: 8,
        lifespan: 0.35,
        generator: (i) => AcceleratedParticle(
          speed: Vector2(rnd.nextDouble() * 60 - 30, -rnd.nextDouble() * 40),
          acceleration: Vector2(0, 120),
          child: CircleParticle(
            radius: 1.2,
            paint: Paint()..color = const Color(0xCCE9D8B4),
          ),
        ),
      ),
    ));
  }
// imports: dart:math, flame/effects.dart, flame/particles.dart, material_ui/material_ui.dart
```

## lib/caramelo_game.dart

```dart
double _congelado = 0;

  void congelar(double segundos) => _congelado = segundos;

  void tremer({double forca = 3}) {
    camera.viewport.add(MoveEffect.by(
      Vector2(forca, 0),
      EffectController(duration: 0.04, alternate: true, repeatCount: 3),
    ));
  }

  @override
  void update(double dt) {
    if (_congelado > 0) {      // parada de impacto: o mundo para um instante
      _congelado -= dt;
      return;
    }
    super.update(dt);
    // ... efeito.dano como na Aula 9
  }

// em Caramelo.levarDano():  game.congelar(0.06); game.tremer();
// O tremor vai no viewport porque a câmera.follow reposiciona o viewfinder a cada quadro.
```
