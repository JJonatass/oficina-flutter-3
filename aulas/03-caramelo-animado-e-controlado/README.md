# Aula 3 · Caramelo animado e controlado

_Animações por estado, teclado, gravidade e pouso nas plataformas: o caramelo vira personagem jogável._

Usa: Aula 2, Oficina Flutter 2 · sprites, teclado e máquina de estados

## Teoria

O caramelo tem três estados visuais: **parado**, **correndo** e **pulando**. O `SpriteAnimationGroupComponent` guarda uma animação por estado; basta trocar `current`.

```
enum EstadoCaramelo { parado, correndo, pulando }

class Caramelo extends SpriteAnimationGroupComponent<EstadoCaramelo> { ... }

animations = { EstadoCaramelo.parado: sentado, EstadoCaramelo.correndo: andando, ... };
current = EstadoCaramelo.correndo;
```

#### Teclado na Flame

O jogo recebe o mixin `HasKeyboardHandlerComponents`, e o componente que quer as teclas recebe `KeyboardHandler`. O método `onKeyEvent` traz o evento e o conjunto de teclas apertadas agora.

- Use `keysPressed` para o que é contínuo (andar).

- Use `event is KeyDownEvent` para o que acontece uma vez (pular).

#### Física de plataforma, sem motor de física

Para um jogo de plataforma, a física manual dá mais controle que o Forge2D. A cada quadro:

- velocidade horizontal = direção × velocidade máxima;

- se pediu pulo e está no chão, velocidade vertical = −força do pulo;

- a gravidade soma na velocidade vertical;

- a posição anda `velocidade × dt`.

A detecção de colisão da Flame roda **depois** dos `update`. Por isso o pouso é resolvido no `onCollision`: se o caramelo está caindo e os pés estão perto do topo da plataforma, ele é colocado em cima e `noChao` vira verdadeiro para o próximo quadro.

Com `anchor: Anchor.bottomCenter`, a posição do caramelo é a dos pés. Isso simplifica o pouso e faz o `flipHorizontally()` virar o sprite no lugar.

## Prática

1. No jogo, adicione os mixins `HasCollisionDetection` e `HasKeyboardHandlerComponents`.
2. Crie `lib/componentes/caramelo.dart` com o código abaixo.
3. FAÇA: complete o `onKeyEvent` (setas ou A/D andam, espaço ou seta para cima pula).
4. FAÇA: complete o `onCollision` para pousar nas plataformas.
5. FAÇA: faça o caramelo pegar ossos com `onCollisionStart` e remover o osso.
6. Adicione o caramelo ao world em (40, 160) e guarde-o num campo `late Caramelo caramelo` do jogo.

## Arquivos do exercício

- [`lib/componentes/caramelo.dart`](exercicio/lib/componentes/caramelo.dart)

## Pronto quando

- [ ] O caramelo anda, vira para os dois lados e pula
- [ ] Ele pousa nas plataformas e cai quando sai delas
- [ ] Os ossos somem quando ele encosta
- [ ] A animação muda entre sentado, correndo e pulando

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

