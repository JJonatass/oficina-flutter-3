# Aula 26 · Brilho, rastros e cor

_Halo em volta do que é claro, rastro atrás dos tiros, poeira no ar e um ajuste de cor final no shader de tela._

Usa: Aulas 9, 11 e 24

## Teoria

Depois da luz e das sombras, os últimos detalhes são os que fazem a tela "brilhar". São efeitos pequenos e baratos.

#### Brilho (bloom) barato

Um bloom de verdade borra a tela inteira e pesa no celular. O truque usado em muitos jogos 2D: desenhar um **halo** só atrás do que deve brilhar. Um círculo com gradiente radial e `BlendMode.plus`, um pouco maior que o tiro, já dá o efeito.

#### Rastros

Guarde as últimas posições do tiro numa fila curta (6 posições) e desenhe uma linha que vai ficando transparente. O olho entende a direção e a velocidade na hora.

#### Poeira no ar

Um `ParticleSystemComponent` que gera, sem parar, poucas partículas lentas perto do caramelo. Com a camada de luz da Aula 24, elas só aparecem onde há luz, como poeira num raio de sol.

#### Ajuste de cor no shader

O shader de tela da Aula 9 ganha dois uniforms: **saturação** e **contraste**. Cada parte do jogo pode ter seu clima: bairro mais quente e saturado, masmorra mais fria. No dano, a saturação cai por um instante, o que reforça o impacto.

```
float cinza = dot(cor.rgb, vec3(0.299, 0.587, 0.114));
cor.rgb = mix(vec3(cinza), cor.rgb, uSaturacao);      // 0 = preto e branco
cor.rgb = (cor.rgb - 0.5) * uContraste + 0.5;
```

Cada efeito sozinho parece pouco. Desligue todos e ligue um por um: é assim que se decide o que fica e com que força.

## Prática

1. FAÇA: crie o componente `Halo` e coloque nos tiros e nos ossos.
2. FAÇA: crie o `Rastro`, que desenha as últimas 6 posições do pai.
3. Adicione a poeira ambiente em volta do caramelo (4 partículas por segundo, vida de 2 s).
4. Acrescente `uSaturacao` e `uContraste` ao `tela.frag` e ao `EfeitoTela`.
5. No dano, derrube a saturação para 0,3 e volte a 1 em meio segundo.
6. Monte uma tela de opções com a chave Efeitos visuais (liga e desliga halo, rastro e poeira) para celulares fracos.

## Arquivos do exercício


**core_game/lib/src/brilho.dart**

```
import 'dart:collection';
import 'dart:ui';

import 'package:flame/components.dart';
import 'package:flutter/painting.dart';

class Halo extends PositionComponent {
  Halo({this.raio = 10, this.cor = const Color(0xFF66DDFF)}) : super(priority: -1);
  final double raio;
  final Color cor;

  @override
  void render(Canvas canvas) {
    // FAÇA: círculo com gradiente radial e BlendMode.plus no centro do pai
  }
}

class Rastro extends Component with ParentIsA<PositionComponent> {
  Rastro({this.cor = const Color(0xFF66DDFF), this.tamanho = 6});
  final Color cor;
  final int tamanho;
  final _pontos = Queue<Offset>();

  @override
  void update(double dt) {
    // FAÇA: guarde parent.absoluteCenter; mantenha só as últimas [tamanho]
  }

  @override
  void render(Canvas canvas) {
    // Cuidado: o canvas está no espaço do pai. Converta com parent.absoluteToLocal.
    // FAÇA: linhas entre os pontos, cada vez mais transparentes
  }
}
```

## Pronto quando

- [ ] Tiros e ossos têm halo e os tiros deixam rastro
- [ ] Há poeira no ar só onde há luz
- [ ] Saturação e contraste mudam pelo shader, e o dano tira a cor por um instante
- [ ] A opção Efeitos visuais desliga os extras e o FPS sobe

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

