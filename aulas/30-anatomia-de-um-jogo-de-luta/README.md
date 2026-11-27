# Aula 30 · Anatomia de um jogo de luta

_Caramelo contra o gato numa arena: passo fixo de 60 quadros por segundo, máquina de estados do lutador e câmera que enquadra os dois._

Usa: Aulas 3, 6 e 11, Oficina Flutter 2 · máquina de estados

## Teoria

O quarto jogo, **Caramelo Fighter**, é uma luta 1 contra 1 no estilo dos clássicos dos anos 90: dois lutadores, uma arena, barra de vida e rounds. Parece simples, mas é o gênero mais exigente em precisão. A diferença entre um golpe que acerta e um que erra é **um quadro**, 1/60 de segundo.

#### Tudo em quadros, não em segundos

Até aqui, o movimento usava `dt`: em um celular lento, o caramelo anda menos por quadro, e tudo bem. Num jogo de luta, não pode: um soco precisa durar **exatamente** os mesmos quadros em qualquer aparelho. A solução é o **passo fixo** (visto na Oficina 2 para replays): o jogo acumula o tempo real e roda a lógica em fatias de 1/60 s.

```
double _acumulado = 0;
static const passo = 1 / 60;

@override
void update(double dt) {
  super.update(dt);               // animações e efeitos continuam no tempo real
  _acumulado += dt;
  while (_acumulado >= passo) {
    _acumulado -= passo;
    quadroDeLuta();                 // lógica dos lutadores: sempre 1 quadro
  }
}
```

#### O lutador é uma máquina de estados

Estado | Entra quando | Sai quando | 

Parado / andando | Nada acontecendo | Qualquer comando | 

Agachado | Segura para baixo | Solta | 

Pulando | Aperta para cima | Toca o chão | 

Atacando | Aperta um golpe | O golpe termina (contado em quadros) | 

Defendendo | Segura para trás quando é atacado | O ataque acaba | 

Atingido | Leva um golpe | Acaba o tempo de atordoamento | 

Caído / vitória | Vida chega a zero / ganhou o round | Próximo round | 

Cada estado guarda há quantos quadros começou (`quadroNoEstado`). É esse número que decide a animação e quando um golpe acerta.

#### Arena e câmera

- Os lutadores **sempre se olham**: se o oponente passou para o outro lado, o lutador vira (só fora de ataques).

- A câmera fica no **ponto médio** dos dois, e eles não podem se afastar mais que a largura da tela.

- Os sprites são grandes, como nos clássicos: **96×96** (2 × 48), desenhados no Ateliê de Sprites.

Animação e lógica ficam separadas: a lógica conta quadros fixos; o sprite só mostra o quadro de animação correspondente ao estado.

## Prática

1. Crie o projeto `caramelo_fighter` ligado ao `core_game`, com resolução virtual 960×540.
2. No Ateliê de Sprites, crie dois personagens de 96×96 (caramelo e gato) com as animações da lista abaixo. Pode começar com versões simples e melhorar depois.
3. FAÇA: complete o passo fixo no `LutaGame`.
4. FAÇA: complete a máquina de estados do `Lutador` para parado, andando, agachado e pulando.
5. Faça os lutadores se olharem e a câmera seguir o ponto médio, com limite de distância entre os dois.
6. Controle o caramelo pelo teclado (A/D andam, W pula, S agacha) e deixe o gato parado por enquanto.

## Arquivos do exercício


**Lista de animações (96×96, olhando para a direita)**

```
parado 4 · andar 6 · agachar 1 · pulo 3 (subindo, no alto, caindo)
soco_fraco 3 · soco_forte 5 · chute 5 · chute_baixo 4 · especial 6
defesa 1 · defesa_baixa 1 · atingido 2 · caindo 4 · vitoria 4
```
- [`lib/luta_game.dart`](exercicio/lib/luta_game.dart)
- [`lib/lutador.dart`](exercicio/lib/lutador.dart)

## Pronto quando

- [ ] A lógica dos lutadores roda em passo fixo de 60 quadros por segundo
- [ ] O caramelo anda, agacha e pula com os mesmos quadros em qualquer aparelho
- [ ] Os dois sempre se olham e viram ao trocar de lado
- [ ] A câmera enquadra os dois e eles não saem da tela

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

