# Aula 82 · Turnos, ações e desfazer o movimento

_Fase do jogador e fase do inimigo, cada unidade com mover e agir uma vez, desfazer o movimento antes de agir, ações como comandos e condições de vitória e derrota por mapa._

Usa: Aulas 33, 52 e 81

## Teoria

No estilo Advance Wars, os turnos são por **fase**: o jogador move todas as unidades dele, na ordem que quiser; depois o exército inimigo move todas as dele.

#### O ciclo de uma unidade

Estado | Pode | 

Pronta | ser selecionada e mover | 

Moveu | atacar, usar item, esperar, ou **desfazer** o movimento | 

Agiu | nada até o próximo turno (fica acinzentada) | 

Desfazer o movimento antes de agir é generoso e importante: o jogador testa uma posição, vê a previsão de combate e volta se não gostar. Depois de agir, não há volta, porque o combate envolveu sorte.

#### Ações como comandos

Cada ação é um **comando** (padrão da Aula 52): `Mover(unidade, caminho)`, `Atacar(unidade, alvo, semente)`, `Esperar(unidade)`, `EncerrarFase()`. Guardando a lista de comandos da partida:

- desfazer o último movimento é desfazer o último comando, se for um `Mover`;

- o **replay** da batalha é rodar os comandos de novo (com as sementes, o resultado é idêntico);

- o save no meio da batalha é a lista de comandos.

#### Vitória e derrota por mapa

Cada mapa declara seus objetivos: derrotar todos, derrotar o general dos gatos, chegar a uma casa, ou sobreviver N turnos. Derrota: o caramelo cai (ele é o líder) ou o prazo acaba. Conferidos depois de cada comando.

#### Ajuda para quem joga

- "Próxima unidade pronta" com uma tecla; encerrar a fase pede confirmação se ainda há unidades prontas.

- Segurar sobre um inimigo mostra o alcance de ataque dele (movimento + arma) em vermelho: o jogador vê onde é perigoso parar.

A fase inimiga precisa ser rápida de assistir: câmera pulando para cada unidade, animações curtas e um botão para acelerar.

## Prática

1. Crie a máquina de estados das fases (jogador, inimigo) e o ciclo de cada unidade (pronta, moveu, agiu).
2. FAÇA: complete os comandos Mover, Atacar, Esperar com executar e, no Mover, desfazer.
3. FAÇA: complete o histórico com desfazer do último movimento antes de agir.
4. Declare os objetivos de cada mapa e confira vitória e derrota após cada comando.
5. Mostre o alcance de perigo de um inimigo ao segurar o dedo sobre ele.
6. Grave os comandos de uma batalha e reproduza como replay.
7. Arquivos prontos desta aula (no fim da lista abaixo): `lib/batalha.dart`. Eles completam o que a aula usa; leia, mas não precisa reescrever.

## Arquivos do exercício

- [`lib/comandos.dart`](exercicio/lib/comandos.dart)
- [`lib/batalha.dart`](exercicio/lib/batalha.dart)

## Pronto quando

- [ ] Fase do jogador e fase do inimigo se alternam
- [ ] Cada unidade move e age uma vez, e o movimento pode ser desfeito antes de agir
- [ ] Vitória e derrota seguem os objetivos do mapa
- [ ] O alcance de perigo aparece e o replay repete a batalha igualzinha

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

