# Aula 24 · Iluminação 2D

_A masmorra no escuro, com uma luz quente em volta do caramelo, tochas que tremulam e tiros que brilham, feita com camadas de desenho do próprio Flutter._

Usa: Aulas 2, 9 e 21

## Teoria

Luz é a melhoria visual que mais muda um jogo com pouco trabalho. A mesma sala com os mesmos sprites passa de "tela de teste" para "lugar perigoso" quando o fundo escurece e só o que importa fica iluminado.

#### A ideia: um mapa de escuridão com furos

- Uma camada cobre a tela com uma cor escura (a luz ambiente, por exemplo um azul quase preto).

- Cada fonte de luz **apaga** um círculo nessa camada, com borda suave (gradiente radial e `BlendMode.dstOut`).

- Por cima, cada luz soma um pouco da sua **cor** (`BlendMode.plus`): laranja nas tochas, azul nos tiros.

O `canvas.saveLayer` isola a camada: o `dstOut` apaga só a escuridão, não o cenário embaixo.

```
canvas.saveLayer(area, Paint());
canvas.drawRect(area, Paint()..color = ambiente);               // escuridão
for (final l in luzes) {
  canvas.drawCircle(l.centro, l.raio, Paint()
    ..blendMode = BlendMode.dstOut
    ..shader = RadialGradient(colors: [Color(0xFFFFFFFF), Color(0x00FFFFFF)])
        .createShader(Rect.fromCircle(center: l.centro, radius: l.raio)));
}
canvas.restore();
```

#### Quem é luz?

Um mixin `FonteDeLuz` marca qualquer componente que ilumina, com raio, cor e intensidade. A camada procura todos eles a cada quadro. Assim o caramelo, a tocha e o tiro viram luz com uma linha cada.

#### Tremular

Tocha de verdade não tem luz fixa. Varie o raio com duas ondas de frequências diferentes: `raio = 60 + sin(t × 7) × 3 + sin(t × 13) × 2`. Parece irregular sem precisar de sorteio a cada quadro.

Também dá para fazer luz num shader (Aula 9), passando as luzes como uniforms. A versão com canvas funciona igual em todas as plataformas e é mais fácil de depurar; comece por ela.

## Prática

1. Crie `core_game/lib/src/luz.dart` com o mixin `FonteDeLuz` e o componente `CamadaLuz` e exporte no `core_game.dart`.
2. FAÇA: complete o `render` da `CamadaLuz` (escuridão, furos e cor somada).
3. Na masmorra, adicione a camada ao world com `priority` alta (acima de todos os personagens).
4. FAÇA: faça o caramelo (raio 90, cor quente), os tiros (raio 16, ciano) e as tochas (raio 60, laranja, tremulando) virarem luz.
5. Crie a componente `Tocha` lida do mapa (objetos de nome tocha).
6. Compare o FPS com e sem a camada, com 300 tiros na tela (Aula 12).

## Arquivos do exercício


**core_game/lib/src/luz.dart**

```
import 'dart:ui';

import 'package:flame/components.dart';
import 'package:flutter/painting.dart';

mixin FonteDeLuz on PositionComponent {
  double raioLuz = 60;
  Color corLuz = const Color(0xFFFFD08A);
  double intensidade = 1;     // 0 a 1
}

class CamadaLuz extends Component with HasGameReference {
  CamadaLuz({this.ambiente = const Color(0xE6080614)}) : super(priority: 100000);

  Color ambiente;

  @override
  void render(Canvas canvas) {
    final area = (game as dynamic).camera.visibleWorldRect as Rect;
    final luzes = game.descendants().whereType<FonteDeLuz>();

    // FAÇA 1: saveLayer, retângulo de escuridão, um furo dstOut por luz, restore
    // FAÇA 2: para cada luz, some a cor com BlendMode.plus (alfa ~0.25 × intensidade)
  }
}
```

**caramelo_masmorra/lib/cenario/tocha.dart**

```
import 'dart:math';

import 'package:core_game/core_game.dart';
import 'package:flame/components.dart';

class Tocha extends SpriteComponent with HasGameReference, FonteDeLuz {
  Tocha({required super.position}) : super(size: Vector2.all(16), anchor: Anchor.bottomCenter);

  double _t = Random().nextDouble() * 10;  // cada tocha começa num ponto da onda

  @override
  Future<void> onLoad() async {
    sprite = await Sprite.load('tiles.png', srcPosition: Vector2(48, 32), srcSize: Vector2.all(16));
    corLuz = const Color(0xFFFF8A33);
  }

  @override
  void update(double dt) {
    super.update(dt);
    _t += dt;
    // FAÇA: raioLuz tremulando entre ~55 e ~65
  }
}
```

## Pronto quando

- [ ] A masmorra fica escura e só as áreas com luz aparecem
- [ ] As tochas tremulam e cada uma num ritmo
- [ ] Os tiros iluminam o caminho por onde passam
- [ ] Você mediu o FPS com e sem a camada de luz

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

