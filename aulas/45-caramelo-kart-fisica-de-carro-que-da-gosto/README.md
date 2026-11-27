# Aula 45 · Caramelo Kart: física de carro que dá gosto

_Um kart visto de cima com aceleração, freio, direção que depende da velocidade, derrapagem controlada e piso que muda a aderência, numa pista do Ateliê de Mapas._

Usa: Aulas 11, 28 e 30

## Teoria

O sétimo jogo, **Caramelo Kart**, é uma corrida de kart vista de cima: o caramelo e os vizinhos dão voltas numa pista do bairro. O segredo de um bom jogo de corrida não é a física real, e sim a física **gostosa**: previsível, com derrapagem que o jogador controla.

#### Duas velocidades em vez de uma

O truque clássico é dividir a velocidade do kart em duas partes, olhando para onde o kart aponta:

- **Frontal:** na direção do nariz do kart. O acelerador aumenta, o freio diminui, o atrito do motor vai tirando aos poucos.

- **Lateral:** de lado, como quando o carro escorrega. Ela é **cortada** a cada quadro pela aderência dos pneus: muita aderência, o kart segue o nariz; pouca, ele derrapa.

```
final frente = Vector2(cos(angulo), sin(angulo));
final lado = Vector2(-frente.y, frente.x);
var vFrente = velocidade.dot(frente);
var vLado = velocidade.dot(lado) * aderencia;   // 0,85 normal · 0,96 derrapando
velocidade = frente * vFrente + lado * vLado;
```

#### Direção que depende da velocidade

Parado, o volante não gira o kart; em velocidade baixa, gira pouco; em alta, gira bem. De ré, gira ao contrário. Isso evita o kart "rodando no lugar" e dá sensação de peso.

#### O piso conta

A pista vem do Ateliê de Mapas, e o nome de cada bloco decide o piso: `asfalto` (normal), `grama` e `areia` (velocidade máxima menor e mais atrito), `gelo` (pouca aderência). Os blocos sólidos (muros, pneus) fazem o kart quicar.

#### Derrapagem com propósito

Segurar o botão de derrapar numa curva baixa a aderência e aumenta o giro: o kart entra de lado na curva. É controlável e, na Aula 49, vai carregar o turbo.

A lógica roda em passo fixo, como na luta (Aula 30). Na próxima aula, isso permite gravar a melhor volta quadro a quadro e reproduzir como fantasma.

## Prática

1. Crie o projeto `caramelo_kart` com o `core_game` e o passo fixo da Aula 30.
2. No Ateliê de Sprites, desenhe o kart visto de cima (48×48, olhando para a direita) com o caramelo dentro.
3. No Ateliê de Mapas, monte uma pista em circuito com blocos nomeados asfalto, grama, areia e muro (sólido).
4. FAÇA: complete a física do `Kart`: frontal e lateral, direção pela velocidade, derrapagem.
5. FAÇA: leia o piso embaixo do kart pelo nome do bloco e aplique velocidade máxima e atrito de cada um.
6. Câmera seguindo o kart com um pouco de olhar à frente na direção da velocidade.

## Arquivos do exercício

- [`lib/kart.dart`](exercicio/lib/kart.dart)

## Pronto quando

- [ ] O kart acelera, freia, dá ré e só gira quando está andando
- [ ] Nas curvas ele segue o nariz; derrapando, escorrega de lado sob controle
- [ ] Grama e areia deixam o kart lento; o muro faz quicar
- [ ] A câmera segue o kart olhando um pouco à frente

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

