# Aula 52 · Habilidades, itens e estados

_Habilidades com custo de energia e tipos de alvo, itens consumíveis, e estados que duram turnos: veneno, sono, força e escudo, tudo definido como dados._

Usa: Aulas 19, 50 e 51

## Teoria

Habilidades e itens são o que dá escolhas interessantes a cada turno. Como os golpes da luta (Aula 31), eles são **dados**: uma lista em JSON ou em Dart que o jogo lê. Uma habilidade nova é uma linha, não uma classe.

#### A ficha de uma habilidade

Campo | Exemplo: Latido Trovão | Exemplo: Lambida Cura | 

Custo | 6 PE | 4 PE | 

Alvo | todos os inimigos | um aliado | 

Efeito | dano, poder 0,8, elemento som | cura 30% da vida máxima | 

Estado | 40% de chance de atordoar 1 turno | nenhum | 

#### Tipos de alvo

Um inimigo, todos os inimigos, um aliado, todos os aliados, o próprio lutador. O tipo de alvo decide o que o menu pede ao jogador depois da habilidade: escolher um inimigo, escolher um aliado ou nada.

#### Estados

Estado | Efeito | Duração | 

Veneno | Perde 8% da vida máxima no começo do turno | 4 turnos | 

Sono | Perde a vez; acorda se apanhar | até 3 turnos | 

Força | Ataque × 1,5 | 3 turnos | 

Escudo | Defesa × 1,5 | 3 turnos | 

Atordoado | Perde a próxima vez | 1 turno | 

Cada estado guarda os turnos restantes e tem três momentos: **ao entrar**, **no começo do turno** de quem o tem (veneno tira vida, sono pula a vez) e **ao sair**. Ícones pequenos ao lado da barra de vida mostram os estados ativos.

#### Itens

Itens funcionam como habilidades sem custo de energia, mas gastam uma unidade do inventário (Aula 19): osso (cura 40 PV), petisco (recupera 15 PE), antídoto (tira veneno), apito (acorda todo o grupo).

Use o mesmo sistema de efeitos para habilidades, itens e inimigos: dano, cura, aplicar estado, remover estado. Com quatro tipos de efeito combinados, cabem dezenas de habilidades.

## Prática

1. Crie `lib/batalha/habilidades.dart` com a ficha de habilidade e de estado.
2. Escreva 4 habilidades por herói e 4 itens como dados.
3. FAÇA: complete a ação `UsarHabilidade` com custo, tipo de alvo, efeitos e chance de estado.
4. FAÇA: complete o começo de turno com os estados (veneno, sono, atordoado) e a contagem de duração.
5. Mostre os ícones dos estados ao lado das barras de vida.
6. Monte o submenu de habilidades (com custo e cinza quando falta energia) e o de itens.

## Arquivos do exercício

- [`lib/batalha/habilidades.dart`](exercicio/lib/batalha/habilidades.dart)

## Pronto quando

- [ ] Habilidades gastam energia e pedem o alvo certo pelo tipo
- [ ] Veneno, sono, força, escudo e atordoado funcionam e acabam na hora certa
- [ ] Itens gastam o inventário e usam os mesmos efeitos
- [ ] O submenu mostra custo e deixa cinza o que não dá para usar

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

