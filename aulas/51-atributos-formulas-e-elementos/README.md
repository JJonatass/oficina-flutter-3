# Aula 51 · Atributos, fórmulas e elementos

_Vida, energia, ataque, defesa, velocidade e sorte; uma fórmula de dano com variação e crítico, e uma tabela de elementos com fraquezas e resistências._

Usa: Aulas 8 e 50, Estatística · distribuições e média

## Teoria

Num RPG, os números **são** o jogo. Uma fórmula de dano boa é fácil de entender para quem joga e fácil de ajustar para quem cria.

#### Atributos

Atributo | Para quê | 

Vida (PV) | Chega a zero, o lutador cai | 

Energia (PE) | Gasta nas habilidades (Aula 52) | 

Ataque / Defesa | Entram na fórmula de dano | 

Velocidade | Ordem dos turnos | 

Sorte | Chance de crítico e de esquiva | 

#### A fórmula de dano

```
base     = ataque × poder_da_ação − defesa ÷ 2
variação = base × sorteio entre 0,9 e 1,1
crítico  = chance de (5% + sorte ÷ 4)% de dobrar o dano
elemento = × 2 (fraqueza), × 0,5 (resistência), × 1 (normal)
defesa   = × 0,5 se o alvo escolheu Defender
dano     = no mínimo 1
```

A **variação** de ±10% deixa o combate menos robótico sem bagunçar o planejamento. O **mínimo de 1** garante que nenhum golpe seja inútil.

#### Elementos

Cada habilidade tem um elemento; cada lutador tem fraquezas e resistências. Descobrir que o gato de esgoto tem medo de água vira estratégia.

Ataque ↓ / Alvo → | Gato de rua | Gato de esgoto | Pombo | Gata das sombras | 

Normal | ×1 | ×1 | ×1 | ×1 | 

Água | ×1 | ×2 | ×1 | ×1 | 

Latido (som) | ×1 | ×1 | ×2 | ×0,5 | 

Luz | ×1 | ×1 | ×1 | ×2 | 

#### Testar a fórmula

Fórmula com sorteio também se testa: use `Random(semente)` (Aula 20) e confira que, em 10.000 golpes, a média fica perto da base e o crítico aparece na proporção certa. É estatística aplicada a jogo.

Mostre o número de dano subindo do alvo, maior e amarelo no crítico, e escreva "Fraqueza!" no elemento certo. O jogador aprende as regras pelos números.

## Prática

1. Acrescente energia, sorte, fraquezas e resistências ao `Lutador`.
2. FAÇA: complete `calcularDano` com a fórmula da aula.
3. Crie a tabela de elementos e aplique fraqueza e resistência.
4. FAÇA: escreva o teste estatístico: média perto da base e taxa de crítico perto do esperado.
5. Mostre o número de dano subindo do alvo, com o destaque de crítico e de fraqueza.
6. Monte numa planilha os atributos de 3 heróis e 4 inimigos e confira quantos golpes cada um aguenta.

## Arquivos do exercício

- [`lib/batalha/formulas.dart`](exercicio/lib/batalha/formulas.dart)
- [`test/formulas_test.dart`](exercicio/test/formulas_test.dart)

## Pronto quando

- [ ] A fórmula de dano segue a aula, com variação, crítico, elemento e defesa
- [ ] Fraquezas e resistências aparecem nos números
- [ ] O teste estatístico passa com semente fixa
- [ ] A planilha mostra quantos golpes cada lutador aguenta

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

