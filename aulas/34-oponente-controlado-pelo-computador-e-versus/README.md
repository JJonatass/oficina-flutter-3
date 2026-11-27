# Aula 34 · Oponente controlado pelo computador e versus

_Uma IA que enxerga com atraso, escolhe ações por distância e situação e tem três níveis de dificuldade, além do modo de dois jogadores._

Usa: Aulas 18, 32 e 33

## Teoria

Uma IA de luta que reage no mesmo quadro é imbatível e chata: defende tudo, pune tudo. A IA boa é a que joga **como gente**: demora para reagir, erra às vezes e tem estilo.

#### A IA aperta botões

A regra mais importante: a IA **não move o lutador direto**. Ela preenche o mesmo `Controle` da Aula 32, como se fosse um jogador. Assim a IA obedece às mesmas regras de quadros, e o mesmo lutador funciona para pessoa, computador ou um segundo jogador.

#### Enxergar com atraso

A IA guarda o que viu numa fila e só "percebe" o estado do oponente de N quadros atrás. Com 24 quadros de atraso, ela é lenta; com 8, é rápida como um jogador experiente. Esse número sozinho já faz boa parte da dificuldade.

#### Decidir por situação

Situação percebida | Opções (com peso) | 

Longe | andar para a frente 50 · Latido Sônico 25 · esperar 25 | 

Perto | soco fraco 30 · chute baixo 25 · soco forte 15 · recuar 15 · andar para a frente 15 | 

Oponente atacando | defender (chance do nível) · senão, continua o que fazia | 

Oponente errou e está se recuperando | punir com soco forte (chance do nível) | 

Latido vindo | pular por cima 40 · defender 60 | 

É o sorteio com peso da Aula 22. Cada lutador pode ter pesos diferentes: um gato agressivo e um caramelo que prefere distância.

#### Níveis de dificuldade

Nível | Atraso | Chance de defender | Chance de punir | 

Fácil | 24 quadros | 20% | 10% | 

Médio | 16 quadros | 50% | 40% | 

Difícil | 8 quadros | 80% | 75% | 

#### Versus local

Com o `Controle`, dois jogadores no mesmo teclado é só trocar a fonte: P1 em WASD + J/K/L, P2 nas setas + 1/2/3 do teclado numérico. Controles de videogame também funcionam pelo pacote `gamepads`.

Teste a IA contra ela mesma: duas IAs no difícil devem ter lutas parelhas; se uma vence sempre, os pesos ou os golpes estão desequilibrados.

## Prática

1. Crie `lib/ia/ia_luta.dart` e `niveis.dart`.
2. FAÇA: complete a fila de percepção com o atraso do nível.
3. FAÇA: complete `decidir` com as situações da tabela, usando o sorteio com peso.
4. Faça a IA manter uma ação por alguns quadros (andar por 20 quadros, por exemplo) antes de decidir de novo: decisão a cada quadro parece robô.
5. Crie a tela de seleção: 1 jogador (com o nível) ou 2 jogadores, e o lutador de cada um.
6. Rode 10 lutas IA contra IA no difícil, anote o placar e ajuste os pesos até ficar parelho.

## Arquivos do exercício

- [`lib/ia/ia_luta.dart`](exercicio/lib/ia/ia_luta.dart)
- [`lib/ia/niveis.dart`](exercicio/lib/ia/niveis.dart)

## Pronto quando

- [ ] A IA aperta os mesmos comandos que um jogador, sem mover o lutador direto
- [ ] Os três níveis são perceptivelmente diferentes
- [ ] A IA defende, pune erros, pula latidos e solta o especial
- [ ] O modo 2 jogadores funciona no mesmo teclado
- [ ] 10 lutas IA contra IA no difícil ficaram parelhas

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

