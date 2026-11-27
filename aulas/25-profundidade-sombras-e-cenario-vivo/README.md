# Aula 25 · Profundidade, sombras e cenário vivo

_Paredes com topo e face, camada de frente que cobre o caramelo, sombras sob os personagens e variação no piso para a sala não parecer repetida._

Usa: Aulas 17 e 24

## Teoria

Visto de cima, um cenário chapado parece um tabuleiro. Três truques de desenho dão volume sem 3D.

#### 1. Paredes com topo e face

Cada parede vira dois blocos: o **topo** (mais claro, onde bate a luz) e a **face** (mais escura, o lado que o jogador vê). No Tiled, isso é só uma camada a mais. A face fica embaixo do topo e projeta uma **sombra** no chão: uma faixa escura e borrada de poucos pixels.

#### 2. Camada de frente

Quando o caramelo passa atrás de uma parede, a parte de cima da parede deve cobri-lo. No Tiled, crie a camada **frente** com o topo das paredes e das árvores. No jogo, ela é desenhada com prioridade acima dos personagens:

```
final frente = mapa.tileMap.getLayer<TileLayer>('frente');
frente?.visible = false;            // não desenha junto do mapa
world.add(CamadaFrente(mapa));      // desenha só essa camada, com priority alta
```

#### 3. Sombras sob os personagens

Uma elipse escura e semitransparente sob os pés "cola" o personagem no chão. No pombo, que voa, a sombra fica mais longe e menor: o jogador entende a altura sem ninguém explicar.

#### Cenário vivo

- **Variação:** 3 ou 4 versões do bloco de piso, sorteadas com peso (a comum sai mais). Desenhe as variações no **modo Blocos** do Ateliê de Sprites, com a prévia comparando um bloco ao lado do outro. Os **Wang sets** do Tiled fazem os cantos das paredes se encaixarem sozinhos.

- **Decoração:** ossadas, teias, poças, rachaduras, sem colisão. Use pouco e longe do caminho principal.

- **Movimento parado:** bandeiras, poeira, água. Cenário que se mexe um pouco parece vivo.

Leitura vem antes de beleza: o jogador precisa distinguir num relance chão, parede, inimigo e item. Decoração nunca pode ter a cor dos inimigos.

## Prática

1. No Tiled, separe as paredes em topo e face e crie a camada `frente`.
2. FAÇA: crie a `CamadaFrente`, que desenha só a camada frente acima dos personagens.
3. FAÇA: crie o componente `Sombra` e coloque como filho do caramelo, dos gatos e dos pombos.
4. Crie 3 variações do piso e sorteie com peso na montagem das salas (Aula 20).
5. Espalhe decoração sem colisão (no máximo 4 por sala) e confira que nada se confunde com inimigo ou item.
6. Tire um print antes e outro depois e compare.

## Arquivos do exercício


**core_game/lib/src/sombra.dart**

```
import 'package:flame/components.dart';
import 'package:flutter/painting.dart';

/// Elipse escura sob os pés. altura = distância do chão (pombos voam).
class Sombra extends PositionComponent with HasAncestor<PositionComponent> {
  Sombra({this.largura = 12, this.altura = 0}) : super(priority: -1);

  final double largura;
  double altura;

  @override
  void render(Canvas canvas) {
    // FAÇA: elipse centrada embaixo do pai; quanto mais alto, menor e mais clara
  }
}
```

**caramelo_masmorra/lib/cenario/camada_frente.dart**

```
import 'dart:ui';

import 'package:flame/components.dart';
import 'package:flame_tiled/flame_tiled.dart';

class CamadaFrente extends Component {
  CamadaFrente(this.mapa) : super(priority: 50000);  // acima dos personagens, abaixo da luz
  final TiledComponent mapa;

  @override
  void render(Canvas canvas) {
    // FAÇA: mostre a camada 'frente', desenhe o mapa e esconda de novo
  }
}
```

## Pronto quando

- [ ] Paredes têm topo, face e sombra no chão
- [ ] O caramelo some atrás do topo das paredes e aparece na frente da base
- [ ] Todos os personagens têm sombra; a do pombo mostra que ele voa
- [ ] O piso tem variação e a decoração não confunde a leitura

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

