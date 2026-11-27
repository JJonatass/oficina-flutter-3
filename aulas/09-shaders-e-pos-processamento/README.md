# Aula 9 · Shaders e pós-processamento

_Um programa GLSL que roda na GPU sobre a tela inteira: vinheta permanente e um clarão vermelho quando o caramelo se machuca._

Usa: Aula 6, Oficina Flutter 2 · leitura de efeitos visuais

## Teoria

Um **shader de fragmento** é um pequeno programa que a GPU roda para **cada pixel** da tela, em paralelo. Ele recebe a coordenada do pixel e devolve uma cor. Em vez de desenhar uma vinheta com mil retângulos, você descreve a regra uma vez: quanto mais longe do centro, mais escuro.

#### Como o Flutter usa shaders

- O arquivo `.frag` (GLSL) fica no projeto e é declarado em `flutter: shaders:` no `pubspec.yaml`. O Flutter compila na hora do build.

- No Dart, `FragmentProgram.fromAsset` carrega o programa e `fragmentShader()` cria uma instância.

- Os **uniforms** (valores vindos do Dart) são passados por índice com `setFloat`, na ordem em que aparecem no arquivo. Imagens vão com `setImageSampler`.

#### Pós-processamento na Flame

A classe `PostProcess` da Flame liga o shader à cena. No método `postProcess`, `rasterizeSubtree()` fotografa tudo o que seria desenhado, o shader recebe essa imagem e devolve a imagem transformada. Para a tela toda, use `camera.postProcess`; para um grupo de componentes, `PostProcessComponent`.

```
uniform vec2 uTamanho;      // índices 0 e 1
uniform float uDano;        // índice 2
uniform sampler2D uImagem;  // sampler 0
```

Shaders são caros quando fazem muita conta por pixel. Uma vinheta e uma mistura de cor são baratas; um desfoque com 30 amostras por pixel já pesa no celular.

## Prática

1. Crie a pasta `shaders/` e o arquivo `shaders/tela.frag`.
2. Declare no `pubspec.yaml`, dentro de `flutter:`, a lista `shaders: [shaders/tela.frag]` (veja o gabarito).
3. Crie `lib/efeitos/efeito_tela.dart` e ligue com `camera.postProcess = efeito`.
4. FAÇA: no `update` do jogo, faça `efeito.dano` voltar a 0 em cerca de meio segundo.
5. FAÇA: em `levarDano()`, ponha `game.efeito.dano = 1`.
6. Desafio: crie um uniform `uTempo` e faça a vinheta pulsar quando restar só 1 vida.

## Arquivos do exercício


**shaders/tela.frag**

```
#version 460 core
#include <flutter/runtime_effect.glsl>

uniform vec2 uTamanho;
uniform float uDano;
uniform sampler2D uImagem;

out vec4 fragColor;

void main() {
  vec2 uv = FlutterFragCoord().xy / uTamanho;
  vec4 cor = texture(uImagem, uv);

  float d = distance(uv, vec2(0.5));
  cor.rgb *= 1.0 - smoothstep(0.45, 0.85, d) * 0.6;          // vinheta

  cor.rgb = mix(cor.rgb, vec3(1.0, 0.15, 0.1), uDano * 0.45); // clarão de dano
  fragColor = cor;
}
```
- [`lib/efeitos/efeito_tela.dart`](exercicio/lib/efeitos/efeito_tela.dart)

## Pronto quando

- [ ] A tela tem uma vinheta escura nas bordas
- [ ] Levar dano pinta a tela de vermelho e o efeito some sozinho
- [ ] Você sabe explicar o que é um uniform e por que a ordem importa

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

