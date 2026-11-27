# Aula 39 · Dois jogadores e pontuação

_Cooperativo na mesma tela, com câmera para os dois, inimigos dividindo a atenção, golpe de desespero que gasta vida, pontuação e ranking da turma._

Usa: Aulas 15, 23, 34 e 38

## Teoria

Beat 'em up é o gênero cooperativo por excelência: duas pessoas lado a lado no fliperama. Com a base que você já tem, o segundo jogador custa pouco.

#### O segundo jogador

- **Mesmo personagem, outra cor:** o caramelo do P2 é o mesmo sprite com a paleta trocada (um vira-lata preto). No Ateliê, basta exportar uma cópia com as cores trocadas.

- **Controles:** P1 em WASD + J/K/L, P2 nas setas + 1/2/3, ou dois controles de videogame.

- **Câmera:** segue o jogador mais à frente, mas nenhum dos dois pode sair pela esquerda: quem fica para trás é empurrado pela borda.

- **Inimigos:** cada um escolhe o jogador mais perto, e o diretor da Aula 37 dá 2 tickets **por jogador**.

- **Mais inimigos com dois:** as ondas ganham 50% a mais de gatos quando há P2.

#### Golpe de desespero

Soco + pulo juntos: o caramelo gira e derruba todos em volta, mas **gasta um pouco da própria vida**. É a saída de emergência quando o bando cerca. O custo impede que vire o único golpe usado.

#### Pontuação

Ação | Pontos | 

Cada acerto | 10 × tamanho do combo atual (até ×10) | 

Inimigo derrotado | 100 a 500, conforme o tipo | 

Chefe | 5.000 | 

Fase sem perder vida | +2.000 | 

No fim, a tela de resultado mostra os pontos de cada jogador, o maior combo e o tempo. O recorde fica no aparelho (Aula 15), e o ranking da turma pode ir para o Supabase da Oficina 2, com apelido.

Ponha "fogo amigo" como opção desligada por padrão: com ele ligado, o golpe de um jogador também acerta o outro. Turmas competitivas adoram.

## Prática

1. Crie o segundo caramelo com outra paleta no Ateliê de Sprites e exporte.
2. FAÇA: ligue o P2 ao teclado (setas + 1/2/3) e à tela de seleção (1 ou 2 jogadores).
3. FAÇA: câmera pelo jogador mais à frente, com a borda esquerda empurrando quem ficou para trás.
4. Faça os inimigos escolherem o jogador mais perto e as ondas crescerem 50% com dois jogadores.
5. Crie o golpe de desespero (soco + pulo) que gasta vida.
6. Monte a pontuação, a tela de resultado e o recorde salvo; opcional: ranking da turma no Supabase.

## Arquivos do exercício

- [`lib/pontos.dart`](exercicio/lib/pontos.dart)

## Pronto quando

- [ ] Dois jogadores jogam juntos na mesma tela, com a câmera respeitando os dois
- [ ] Os inimigos dividem a atenção e as ondas crescem com dois jogadores
- [ ] O golpe de desespero salva do cerco, mas custa vida
- [ ] A tela de resultado mostra pontos, maior combo e tempo, e o recorde fica salvo

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

