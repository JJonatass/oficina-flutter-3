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
7. Arquivos prontos desta aula (no fim da lista abaixo): `core_game/lib/core_game.dart`. Eles completam o que a aula usa; leia, mas não precisa reescrever.

## Arquivos do exercício

- [`core_game/lib/src/brilho.dart`](exercicio/core_game/lib/src/brilho.dart)
- [`core_game/lib/core_game.dart`](exercicio/core_game/lib/core_game.dart)

## Pronto quando

- [ ] Tiros e ossos têm halo e os tiros deixam rastro
- [ ] Há poeira no ar só onde há luz
- [ ] Saturação e contraste mudam pelo shader, e o dano tira a cor por um instante
- [ ] A opção Efeitos visuais desliga os extras e o FPS sobe

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

