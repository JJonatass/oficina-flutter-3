# Aula 73 · Fases roteirizadas, formações e power-ups

_A fase como uma linha do tempo de eventos, inimigos que voam em formação por curvas de Bézier, itens que melhoram o tiro e a regra de perder parte deles ao ser atingido._

Usa: Aulas 72 e 49

## Teoria

Diferente do roguelike, uma fase de nave é **roteirizada**: os mesmos inimigos aparecem nos mesmos momentos, e o jogador melhora decorando a fase. A fase é uma lista de eventos com horário.

```
[ { "t": 2.0, "formacao": "v", "inimigo": "gato_disco", "caminho": "curva_esquerda" },
  { "t": 6.5, "formacao": "linha", "inimigo": "gato_disco", "caminho": "reto" },
  { "t": 14.0, "texto": "Cuidado: asteroides!" },
  { "t": 60.0, "chefe": "gato_mae" } ]
```

#### Curvas de Bézier

Inimigos entram em curvas suaves. Uma curva de Bézier cúbica tem 4 pontos: começo, dois de controle e fim. A posição no tempo t (de 0 a 1) é:

```
B(t) = (1-t)³·P0 + 3(1-t)²t·P1 + 3(1-t)t²·P2 + t³·P3
```

Uma **formação** é a mesma curva para vários inimigos, cada um com um atraso e um deslocamento: em "V", o do meio sai primeiro e os laterais um pouco depois e para os lados. O caminho pode ser desenhado no Ateliê de Mapas como pontos de controle.

#### Velocidade constante na curva

Avançar t igualmente não dá velocidade constante: a curva tem trechos esticados. Solução prática: pré-calcular 50 pontos da curva e o comprimento acumulado (como a polilinha da Aula 65) e andar por distância.

#### Power-ups

- **Osso azul:** sobe o nível do tiro (1 a 4: um tiro, dois paralelos, três em leque, cinco com dois mísseis guiados).

- **Estrela:** uma bomba extra (limpa as balas da tela, Aula 74).

- **Coração:** uma vida, raro.

Ser atingido derruba um nível de tiro, que cai como item recuperável por alguns segundos. Isso pune o erro sem tirar tudo do jogador.

A linha do tempo com o tempo da fase também facilita depurar: um atalho de teclado pula para qualquer segundo da fase, e o professor mostra o chefe sem jogar a fase inteira.

## Prática

1. Escreva a fase 1 como JSON de eventos com horário.
2. FAÇA: complete o leitor de fase que dispara os eventos quando o tempo chega.
3. FAÇA: complete a curva de Bézier com pré-cálculo por distância.
4. Monte as formações em V, linha e círculo com atraso e deslocamento por inimigo.
5. Crie os 4 níveis de tiro, os power-ups e a queda de um nível ao ser atingido.
6. Crie o atalho para pular para um segundo da fase.

## Arquivos do exercício

- [`lib/bezier.dart`](exercicio/lib/bezier.dart)

## Pronto quando

- [ ] A fase vem de JSON e os eventos disparam no horário
- [ ] Os inimigos voam por curvas de Bézier com velocidade constante
- [ ] As formações em V, linha e círculo funcionam
- [ ] Os 4 níveis de tiro, os power-ups e a perda de um nível ao ser atingido funcionam

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

