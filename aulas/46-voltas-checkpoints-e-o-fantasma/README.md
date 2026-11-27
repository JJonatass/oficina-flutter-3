# Aula 46 · Voltas, checkpoints e o fantasma

_Checkpoints em ordem para impedir atalhos, contagem de voltas, cronômetro com melhor volta, posição na corrida e o fantasma da melhor volta gravado quadro a quadro._

Usa: Aulas 15, 30 e 45, Oficina Flutter 2 · replay e fantasma com passo fixo

## Teoria

Correr em volta da pista não basta: o jogo precisa saber se a volta valeu, quanto tempo levou e quem está na frente.

#### Checkpoints em ordem

Linhas invisíveis atravessam a pista em vários pontos (objetos no Ateliê de Mapas, numerados 0, 1, 2...). O kart só avança de checkpoint se passar pelo **próximo** da lista. Cruzar a linha de chegada só conta volta se todos os checkpoints foram passados. Assim, cortar pela grama até a chegada não vale.

#### Posição na corrida

Para ordenar os karts, cada um ganha um número de **progresso**:

```
progresso = voltas × total_de_checkpoints + último_checkpoint + (1 − distância_ao_próximo / distância_entre_os_dois)
```

Ordenando pelo progresso, sai a posição de cada um (1º, 2º...) a cada quadro, sem nenhuma conta complicada.

#### Cronômetro

Como a lógica roda em passo fixo, o tempo é **quadros ÷ 60**: exato e igual em qualquer aparelho. Mostre o tempo da volta atual, a melhor volta e a diferença ("−0,42") ao cruzar cada checkpoint.

#### O fantasma

Na Oficina 2 você fez replay com passo fixo. Aqui ele vira o **fantasma**: a cada quadro, guarde a posição e o ângulo do kart numa lista. Se a volta for a melhor, essa lista vira o fantasma da próxima volta: um kart semitransparente que repete o percurso, quadro a quadro. Correr contra a própria melhor volta é viciante.

Salve o fantasma da melhor volta de cada pista no aparelho (Aula 15): uma volta de 60 s são 3.600 quadros de 3 números, pouco espaço.

## Prática

1. No Ateliê de Mapas, ponha checkpoints numerados ao longo da pista e marque a linha de chegada.
2. FAÇA: complete `Voltas.passou`: só aceita o próximo checkpoint e conta a volta na chegada.
3. Mostre volta atual (1/3), tempo da volta, melhor volta e diferença em cada checkpoint.
4. FAÇA: grave a volta quadro a quadro e reproduza a melhor como fantasma semitransparente.
5. Salve a melhor volta e o fantasma de cada pista.
6. Calcule o progresso e mostre a posição (com um segundo kart parado, por enquanto).

## Arquivos do exercício

- [`lib/corrida/voltas.dart`](exercicio/lib/corrida/voltas.dart)

## Pronto quando

- [ ] Cortar caminho pela grama não conta volta
- [ ] Voltas, tempo, melhor volta e diferença aparecem na tela
- [ ] O fantasma repete a melhor volta exatamente
- [ ] Melhor volta e fantasma ficam salvos por pista

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

