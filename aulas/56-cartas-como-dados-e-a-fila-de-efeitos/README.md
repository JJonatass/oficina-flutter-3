# Aula 56 · Cartas como dados e a fila de efeitos

_Custo de energia, efeitos combináveis (dano, bloqueio, comprar, aplicar estado) e uma fila que resolve um efeito por vez, com animação, na ordem certa._

Usa: Aulas 31, 52 e 55

## Teoria

Como as habilidades do RPG (Aula 52), cada carta é uma **ficha de dados**: custo, alvo e uma lista de efeitos. Uma carta nova é uma linha; centenas de cartas cabem num arquivo.

Carta | Custo | Efeitos | 

Mordida | 1 | 6 de dano | 

Rolar no Chão | 1 | 5 de bloqueio | 

Latido Assustador | 1 | aplica 2 de Fraco · compra 1 | 

Abocanhada Dupla | 2 | 5 de dano · 5 de dano | 

Uivo da Lua | 2 | ganha 2 de Força · exila | 

#### Energia e bloqueio

- **Energia:** 3 por turno. Cada carta custa energia; sem energia, só sobra encerrar o turno. Escolher o que jogar com 3 de energia é o coração do jogo.

- **Bloqueio:** absorve dano antes da vida e **some no começo do seu próximo turno**. Defender é sempre para o turno do inimigo que vem.

#### A fila de efeitos

Jogar "Abocanhada Dupla" não aplica 10 de dano de uma vez: são dois golpes de 5, cada um com animação e número. E alguns efeitos disparam outros (uma relíquia que dá bloqueio ao comprar uma carta, por exemplo). Por isso os efeitos entram numa **fila**:

- jogar a carta põe os efeitos dela no fim da fila;

- o motor tira o primeiro efeito, aplica, espera a animação e avisa quem reage (relíquias, estados);

- reações entram na fila também, e o motor continua até a fila esvaziar.

Com a fila, a ordem é sempre previsível, e ninguém joga outra carta no meio da resolução.

As palavras-chave dos textos (Fraco, Força, Exila) aparecem em negrito, e ao segurar o dedo nelas surge uma explicação curta. O jogador aprende as regras pela própria carta.

## Prática

1. Crie `lib/regras/carta.dart` com a ficha da carta e os tipos de efeito.
2. Escreva o baralho inicial: 5 Mordidas, 4 Rolar no Chão e 1 Latido Assustador.
3. FAÇA: complete o `Motor` com a fila de efeitos e a espera da animação de cada um.
4. FAÇA: complete o dano com bloqueio e a energia por turno.
5. Gere o texto da carta a partir dos efeitos ("6 de dano", "compra 1") com as palavras-chave em negrito.
6. Mostre a energia (3/3), o bloqueio sobre a vida e um botão Encerrar turno.
7. Arquivos prontos desta aula (no fim da lista abaixo): `lib/regras/combatente.dart`. Eles completam o que a aula usa; leia, mas não precisa reescrever.

## Arquivos do exercício

- [`lib/regras/carta.dart`](exercicio/lib/regras/carta.dart)
- [`lib/regras/motor.dart`](exercicio/lib/regras/motor.dart)
- [`lib/regras/combatente.dart`](exercicio/lib/regras/combatente.dart)

## Pronto quando

- [ ] As cartas iniciais funcionam como dados, sem código especial por carta
- [ ] Os efeitos resolvem um por vez, com animação, na ordem da fila
- [ ] Bloqueio absorve dano e some no começo do próximo turno
- [ ] Energia limita as cartas e o texto da carta é gerado pelos efeitos

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

