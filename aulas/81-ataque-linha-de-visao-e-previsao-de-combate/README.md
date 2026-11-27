# Aula 81 · Ataque, linha de visão e previsão de combate

_Alcance de ataque corpo a corpo e à distância, linha de visão pelo algoritmo de Bresenham, cobertura do terreno, contra-ataque e a janela de previsão que mostra o resultado antes de confirmar._

Usa: Aulas 52, 56 e 80

## Teoria

Num jogo tático, o jogador precisa **saber** o que vai acontecer antes de decidir. Por isso o combate é previsível e mostrado antes de confirmar.

#### Alcance de ataque

Distância em grade é a de Manhattan: `|dx| + |dy|`. O caramelo ataca a 1 casa; a salsicha arqueira, de 2 a 3 (não ataca colado). As casas atacáveis aparecem em vermelho, somando as casas alcançáveis do movimento com o alcance da arma.

#### Linha de visão

A arqueira só acerta quem ela **vê**. Traça-se uma reta de casa em casa entre os dois com o **algoritmo de Bresenham** (o mesmo que desenha linhas em pixels): se alguma casa no meio for muro, não há visão. Arbustos não bloqueiam, mas dão cobertura.

#### Fórmula de combate

```
dano = max(1, ataque − (defesa + defesa do terreno))
chance de acerto = 90% − 10% × defesa do terreno do alvo
crítico: 5%, dano × 2
```

Como no RPG (Aula 52), é uma função pura com `Random` injetado. Se o alvo sobreviver e o atacante estiver no alcance dele, há **contra-ataque** (com a mesma fórmula).

#### A janela de previsão

 | Caramelo | Gato soldado | 

Vida | 18 → 14 | 15 → 7 | 

Dano | 8 | 4 | 

Acerto | 80% | 90% | 

Crítico | 5% | 5% | 

Mostrar números honestos é essencial: um jogo tático que "rouba" na sorte escondida perde a confiança do jogador.

Um detalhe famoso: as pessoas sentem 90% como "certeza" e ficam indignadas quando erram. Alguns jogos mostram 90% mas usam uma chance real um pouco maior para chances altas. É um bom debate com a turma sobre honestidade e percepção.

## Prática

1. FAÇA: complete a linha de visão com Bresenham, bloqueada por muros.
2. Mostre as casas atacáveis (movimento + alcance da arma), respeitando alcance mínimo e visão.
3. FAÇA: complete a previsão de combate (dano, acerto, crítico e contra-ataque) sem sortear.
4. Monte a janela de previsão com vida antes e depois para os dois lados.
5. Resolva o combate com Random injetado, com animações de ataque, erro, crítico e contra-ataque.
6. Escreva testes da fórmula com sementes fixas e da linha de visão com muros no meio.

## Arquivos do exercício

- [`lib/combate.dart`](exercicio/lib/combate.dart)

## Pronto quando

- [ ] A linha de visão para nos muros e não nos arbustos
- [ ] As casas atacáveis respeitam alcance mínimo, máximo e visão
- [ ] A janela mostra dano, acerto, crítico e vida antes e depois dos dois lados
- [ ] O combate e o contra-ataque seguem a previsão e os testes passam

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

