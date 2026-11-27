# Aula 57 · Inimigos com intenções

_O inimigo mostra o que vai fazer no próximo turno, segue padrões próprios, usa estados como Fraco e Vulnerável, e o combate fecha com vitória ou derrota._

Usa: Aulas 38, 53 e 56

## Teoria

No jogo de cartas, o inimigo **avisa** o que vai fazer: um ícone sobre a cabeça dele mostra "vai atacar com 12", "vai se defender" ou "vai ficar mais forte". Isso transforma cada turno num problema de lógica: dá para matar antes? preciso bloquear 12? posso ignorar e atacar?

#### Intenções

Intenção | Ícone | Exemplo | 

Ataque | garra com número | 12 (ou 4 × 3) | 

Defesa | escudo | ganha 10 de bloqueio | 

Fortalecer | seta para cima | ganha 2 de Força | 

Atrapalhar | espiral | aplica Fraco ou põe cartas ruins no seu baralho | 

O número do ataque mostrado já inclui a Força do inimigo e o seu estado Vulnerável: o que o jogador vê é o que vai levar.

#### Padrões de cada inimigo

- **Gato de rua:** alterna arranhão (7) e arranhão duplo (4 × 2).

- **Gato grandão:** defende, depois dá uma patada de 16; nunca usa a mesma intenção três vezes seguidas.

- **Pomba fofoqueira:** aplica Fraco no primeiro turno, depois bica (5) com chance de repetir.

- **Chefe, o Rei dos Gatos:** a cada 3 turnos fica mais forte; abaixo de metade da vida, chama dois gatos de rua.

Um padrão pode ser uma lista em ciclo ou regras com sorteio (Aula 53). O importante é ser **legível**: o jogador aprende o padrão e se prepara.

#### Estados com contagem

**Fraco** (causa 25% menos dano) e **Vulnerável** (recebe 50% mais) têm um número de turnos que diminui no fim do turno de quem os tem. **Força** soma ao dano de cada golpe e não acaba.

#### Fim do combate

Vitória: todos os inimigos com vida 0, e o jogo segue para a recompensa (Aula 58). Derrota: o caramelo cai, a partida acaba e vem a tela de resumo, como no roguelike da Parte 6.

O turno do inimigo também passa pela fila de efeitos da Aula 56: as mesmas regras de dano, bloqueio e estados valem para os dois lados.

## Prática

1. Crie `lib/regras/inimigo.dart` com intenção, padrão e estados.
2. FAÇA: complete o padrão em ciclo e o padrão com regra de "não repetir três vezes".
3. FAÇA: mostre a intenção sobre o inimigo com o número já ajustado por Força e Vulnerável.
4. Faça o turno do inimigo executar a intenção pela fila de efeitos e escolher a próxima.
5. Conte e mostre os turnos restantes de Fraco e Vulnerável nos ícones de estado.
6. Feche o combate com vitória e derrota, e monte um combate com 2 inimigos ao mesmo tempo.

## Arquivos do exercício

- [`lib/regras/inimigo.dart`](exercicio/lib/regras/inimigo.dart)

## Pronto quando

- [ ] Cada inimigo mostra a intenção do próximo turno com o número correto
- [ ] Os padrões são legíveis e o grandão nunca repete três vezes
- [ ] Fraco e Vulnerável contam turnos e mudam o dano dos dois lados
- [ ] Combates com dois inimigos terminam em vitória ou derrota corretamente

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

