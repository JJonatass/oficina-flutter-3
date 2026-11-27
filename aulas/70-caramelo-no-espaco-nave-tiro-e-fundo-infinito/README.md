# Aula 70 · Caramelo no Espaço: nave, tiro e fundo infinito

_Uma nave com movimento preciso e modo foco, tiro com cadência, fundo em camadas com rolagem infinita e uma hitbox pequena que é a regra mais importante do gênero._

Usa: Aulas 3, 24 e 30

## Teoria

O décimo segundo jogo, **Caramelo no Espaço**, é um jogo de nave com rolagem vertical (shmup): o caramelo pilota um foguete feito de caixa de papelão contra a frota dos gatos alienígenas. O gênero é famoso pelas telas cheias de balas, e por ser justo mesmo assim.

#### Movimento sem inércia

Ao contrário do kart, a nave para na hora: precisão vale mais que física. Velocidade fixa nas 8 direções (diagonal normalizada), presa dentro da tela. Segurar o botão de foco (Shift, ou um segundo dedo no celular) deixa a nave **mais lenta** para desviar de balas apertadas.

#### A hitbox minúscula

A nave tem 48×48 pixels, mas só um **círculo de 3 pixels** no centro leva dano. Isso parece trapaça, mas é o que torna possível desviar de padrões densos. No modo foco, o círculo aparece desenhado, para o jogador saber exatamente o que precisa proteger.

#### Tiro com cadência

Segurar o tiro dispara a cada 0,08 s. No celular, o tiro é automático e o dedo só move a nave (relativo: o dedo arrasta, a nave segue o deslocamento, sem ficar embaixo do dedo).

#### O fundo que nunca acaba

A nave não sobe; é o fundo que desce. Três camadas de estrelas e nuvens descem em velocidades diferentes (paralaxe), e cada camada é desenhada duas vezes, uma em cima da outra: quando a de baixo sai da tela, ela volta para cima.

```
y = (y + velocidade * dt) % alturaImagem;
canvas.drawImage(img, Offset(0, y));
canvas.drawImage(img, Offset(0, y - alturaImagem));
```

A Flame tem `ParallaxComponent`, que faz isso pronto. Faça uma vez à mão para entender e depois use o componente.

## Prática

1. Crie o projeto `caramelo_no_espaco` com câmera de resolução fixa em retrato (Aula 4) e passo fixo (Aula 30).
2. FAÇA: complete o movimento em 8 direções com foco e limite da tela.
3. FAÇA: complete o tiro com cadência e o arraste relativo no celular.
4. Desenhe o círculo da hitbox no modo foco.
5. Monte o fundo de 3 camadas com rolagem infinita e depois troque por `ParallaxComponent`.
6. Use a luz da Aula 24 para o brilho dos motores e dos tiros.

## Arquivos do exercício

- [`lib/nave.dart`](exercicio/lib/nave.dart)

## Pronto quando

- [ ] A nave anda nas 8 direções sem ficar mais rápida na diagonal e respeita a tela
- [ ] O foco deixa a nave lenta e mostra a hitbox de 3 pixels
- [ ] O tiro tem cadência e o celular usa arraste relativo com tiro automático
- [ ] O fundo de 3 camadas rola sem emendas

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

