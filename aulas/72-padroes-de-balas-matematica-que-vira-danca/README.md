# Aula 72 · Padrões de balas: matemática que vira dança

_Leque, anel, espiral, mira no jogador e ondas com seno e cosseno; emissores combináveis descritos como dados; e como criar padrões que são difíceis mas legíveis._

Usa: Aulas 3 e 71

## Teoria

Os padrões de bala são o coração do gênero, e são pura trigonometria: uma bala com ângulo θ e velocidade v tem `vx = cos(θ)·v` e `vy = sin(θ)·v`. Variar θ com regras simples gera desenhos lindos.

Padrão | Regra | 

Anel | N balas com θ = i · 2π/N | 

Leque | N balas espalhadas num arco em torno de uma direção | 

Mira | θ = atan2(nave − emissor) | 

Espiral | a cada disparo, θ += um passo fixo | 

Flor | dois anéis girando em sentidos opostos | 

Onda | θ base + amplitude · sin(tempo · frequência) | 

#### Emissores como dados

Um **emissor** é um conjunto de parâmetros: quantas balas por disparo, abertura do arco, ângulo inicial, giro por disparo, intervalo, velocidade, mirar ou não. Combinando emissores, um inimigo ganha um padrão novo sem uma linha de código nova:

```
{ "balas": 5, "abertura": 60, "angulo": 90, "giro": 0, "intervalo": 0.6, "velocidade": 140, "mirar": true }
```

#### Difícil, mas legível

- **Contraste:** balas com contorno claro e núcleo forte, sempre por cima de tudo; o fundo fica escuro e calmo.

- **Aviso:** antes de um padrão forte, o emissor brilha por meio segundo.

- **Caminho:** todo padrão denso precisa ter um caminho possível; o modo foco existe para ele.

- **Velocidades:** balas lentas e densas, ou rápidas e esparsas. Densas e rápidas ao mesmo tempo é injusto.

Monte com a turma um "laboratório de padrões": uma tela com controles deslizantes para cada parâmetro do emissor, mostrando o resultado ao vivo e copiando o JSON. É a melhor forma de entender seno e cosseno que existe.

## Prática

1. Crie `lib/emissor.dart` com os parâmetros do emissor.
2. FAÇA: complete o disparo com abertura, giro acumulado e mira na nave.
3. Monte os padrões da tabela só mudando parâmetros.
4. FAÇA: acrescente a onda (seno) ao ângulo base.
5. Crie o laboratório de padrões com sliders do Flutter e o botão Copiar JSON.
6. Acrescente o brilho de aviso antes dos padrões fortes.

## Arquivos do exercício

- [`lib/emissor.dart`](exercicio/lib/emissor.dart)

## Pronto quando

- [ ] Anel, leque, mira e espiral saem do mesmo emissor mudando parâmetros
- [ ] A onda com seno funciona
- [ ] O laboratório de padrões mostra o resultado ao vivo e copia o JSON
- [ ] Os padrões fortes avisam antes e sempre têm caminho

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

