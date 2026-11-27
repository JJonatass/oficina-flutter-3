# Aula 69 · Ondas equilibradas, velocidade 2× e modo infinito

_Uma curva de dificuldade por orçamento de ameaça, simulação de ondas sem tela para testar se dá para vencer, velocidade 2× com passo fixo e um modo infinito gerado com semente._

Usa: Aulas 30, 54, 59 e 68

## Teoria

Escrever 40 ondas à mão é cansativo e difícil de equilibrar. O jogo pode **gerar** as ondas a partir de uma curva e conferir com simulação.

#### Orçamento de ameaça

Cada tipo de inimigo tem um custo de ameaça (gato 1, rápido 1,5, capacete 3, pomba 2, grandão 12). A onda n recebe um orçamento, por exemplo `10 × 1,15^n`, e "compra" inimigos até gastar. Regras simples deixam as ondas variadas:

- tipos liberados aos poucos (capacete a partir da onda 5, pomba da 8);

- a cada 10 ondas, uma onda de chefe com um grandão e escolta;

- no máximo 2 tipos por onda, para cada onda ter uma "cara".

#### Simular sem tela

Com a lógica separada da Flame (inimigos, torres e efeitos em Dart puro, e passo fixo), dá para rodar uma onda inteira em milissegundos. Um teste coloca um conjunto de torres "razoável" para o dinheiro disponível e confere quantos ossos sobram. Se uma onda perde mais de 5 ossos com a defesa razoável, o orçamento dela está alto demais.

#### Velocidade 2× e 3×

Acelerar **não** é multiplicar o `dt`: com passos maiores, projéteis atravessam inimigos sem colidir e o resultado muda. Com passo fixo, acelerar é rodar **mais passos por quadro**: em 2×, dois passos de 1/60 por quadro. O resultado é idêntico ao da velocidade normal.

```
acumulado += dt * velocidadeJogo;
while (acumulado >= passo) { simulacao.passo(passo); acumulado -= passo; }
```

#### Modo infinito

Depois da onda 40, as ondas continuam geradas pela mesma curva, com a semente da partida. O placar é a onda alcançada; com a semente do dia (Aula 23), toda a turma enfrenta as mesmas ondas.

O simulador também serve para escrever testes de regressão: "com esta defesa, a onda 12 deixa 18 ossos". Se uma mudança no código alterar esse número sem querer, o teste avisa.

## Prática

1. Defina o custo de ameaça de cada inimigo e a onda em que cada tipo é liberado.
2. FAÇA: complete o gerador de ondas por orçamento, com no máximo 2 tipos e chefe a cada 10.
3. Separe a simulação (inimigos, torres, efeitos) da Flame e rode com passo fixo.
4. FAÇA: complete a velocidade 2× e 3× rodando mais passos por quadro.
5. Escreva um teste que simula as ondas 1 a 20 com uma defesa razoável e lista os ossos perdidos por onda.
6. Crie o modo infinito com semente da partida e o desafio diário.

## Arquivos do exercício

- [`lib/ondas.dart`](exercicio/lib/ondas.dart)

## Pronto quando

- [ ] As ondas saem de uma curva de orçamento com tipos liberados aos poucos
- [ ] A simulação roda sem tela e lista os ossos perdidos por onda
- [ ] Velocidade 2× e 3× dá o mesmo resultado da normal
- [ ] O modo infinito e o desafio diário usam semente

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

