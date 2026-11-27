# Aula 11 · Game feel no código

_Tempo de coiote, pulo antecipado, poeira ao pousar, esticar e achatar, tremor de tela e parada de impacto._

Usa: Aulas 3, 5 e 9, Oficina Flutter 2 · leitura de game feel

## Teoria

Na Oficina 2 você leu sobre game feel. Aqui ele vira código. São seis truques pequenos, e juntos mudam a sensação do jogo inteiro.

Truque | O que faz | Valor típico | 

Tempo de coiote | Ainda deixa pular logo depois de sair da beirada | 0,08 a 0,12 s | 

Pulo antecipado (buffer) | Guarda o pedido de pulo feito um pouco antes de tocar o chão | 0,1 a 0,15 s | 

Pulo variável | Soltar a tecla cedo corta a subida: pulo curto ou longo | velocidade × 0,5 | 

Esticar e achatar | Achata o sprite no pouso por um instante | escala 1,25 × 0,8 por 0,06 s | 

Partículas | Poeira no pouso, brilho ao pegar osso | 6 a 10 partículas, 0,3 s | 

Tremor + parada | No dano, a tela treme e o jogo congela por um instante | 3 px; 0,06 s | 

#### Efeitos da Flame

Efeitos são componentes filhos que mudam uma propriedade ao longo do tempo e se removem sozinhos. O `EffectController` diz a duração, se volta (`alternate`) e quantas vezes repete.

```
add(ScaleEffect.by(Vector2(1.25, 0.8),
    EffectController(duration: 0.06, alternate: true)));
```

#### Partículas

`Particle.generate` cria várias partículas de uma vez; `AcceleratedParticle` dá velocidade e gravidade; `CircleParticle` desenha. Tudo vai dentro de um `ParticleSystemComponent`, que some quando as partículas acabam.

Faça um vídeo curto do jogo antes e outro depois desta aula. A diferença convence mais que qualquer explicação.

## Prática

1. Grave 15 segundos de jogo (antes).
2. FAÇA: troque o pulo do caramelo por tempo de coiote + buffer + pulo variável.
3. FAÇA: ao pousar, chame `poeira()` e o efeito de achatar.
4. No jogo, crie `tremer()` e `congelar()` e chame os dois no dano.
5. Ao pegar osso, solte partículas douradas no lugar do osso.
6. Grave de novo (depois) e compare.

## Arquivos do exercício


**lib/componentes/caramelo.dart (novos campos e update)**

```
static const tempoCoyote = 0.1;
  static const tempoBuffer = 0.12;

  double _desdeChao = 1;     // segundos desde a última vez no chão
  double _desdePedido = 1;   // segundos desde que pediu o pulo
  bool segurandoPulo = false;
  bool _estavaNoChao = false;

  // no onKeyEvent: KeyDownEvent de pulo -> _desdePedido = 0; segurandoPulo = true
  //                KeyUpEvent de pulo   -> segurandoPulo = false

  @override
  void update(double dt) {
    super.update(dt);
    if (noChao && !_estavaNoChao) aoPousar();
    _estavaNoChao = noChao;

    _desdeChao = noChao ? 0 : _desdeChao + dt;
    _desdePedido += dt;

    // FAÇA: pule se o pedido é recente E esteve no chão há pouco
    // FAÇA: se soltou o pulo enquanto sobe, corte a velocidade pela metade

    // ... gravidade, estado, movimento (igual antes)
  }

  void aoPousar() {
    // FAÇA: poeira() + ScaleEffect de achatar
  }
```

## Pronto quando

- [ ] Dá para pular logo depois de sair da beirada
- [ ] Apertar o pulo um pouco antes de pousar ainda pula
- [ ] Toque curto faz pulo baixo; segurar faz pulo alto
- [ ] Pouso tem poeira e achatamento; dano tem tremor e parada

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

