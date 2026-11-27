# Aula 64 · Vizinhos: agenda, amizade e diálogos

_Vizinhos que seguem uma agenda pelo mapa, amizade com presentes de que gostam ou não, diálogos escolhidos por condições, eventos especiais e o save completo do sítio._

Usa: Aulas 15, 18, 60 e 62

## Teoria

Os vizinhos são o que faz o jogador voltar à vila. Três ideias simples dão a sensação de gente de verdade: eles têm **rotina**, **lembram** do caramelo e **falam de coisas do momento**.

#### Agenda

Cada vizinho tem uma agenda por dia da semana e clima: uma lista de horários e destinos. A dona Zefa, numa terça de sol:

Hora | Destino | 

8:00 | sai de casa e vai à praça | 

12:00 | almoça na lanchonete | 

15:00 | cuida do jardim | 

19:00 | volta para casa | 

Em dia de chuva, a agenda é outra (fica em casa até as 14h). Ao chegar a hora (`NovaHora`), o vizinho calcula o caminho com A* (Oficina 2) e anda até lá. Se o jogador estiver em outro mapa, o vizinho é **teleportado** para onde deveria estar: não é preciso simular quem ninguém vê.

#### Amizade

- Pontos de 0 a 2500, mostrados em corações (250 cada).

- Conversar uma vez por dia: +20. Presente: amado +80, gostado +45, neutro +20, detestado −40. No aniversário, ×8.

- Dois presentes por semana, no máximo. Quem não conversa há dias perde 2 pontos por dia.

#### Diálogos com condição

Cada vizinho tem várias falas, cada uma com **condições**: estação, clima, corações mínimos, dia da semana, se já aconteceu um evento. O jogo escolhe a fala mais específica que vale hoje. Assim, no primeiro dia de chuva do verão com 4 corações, o seu Bento comenta exatamente isso.

```
{ "texto": "Choveu! Minhas tomateiras agradecem.", "estacao": "verao", "clima": "chuva", "coracoes": 2 }
```

#### Eventos de coração

Ao atingir 2, 4 e 6 corações, entrar num certo lugar num certo horário dispara uma pequena cena: a câmera se move, os personagens andam e conversam e, às vezes, o jogador escolhe uma resposta que muda pontos. Cena é uma lista de comandos (andar, falar, esperar, escolher), como os comandos do RPG (Aula 52).

#### O save completo

Ao dormir, salva: relógio, ossos, inventário e baús, horta, máquinas com seus horários, amizades e eventos vistos, e o que foi construído no mapa. Os vizinhos não precisam de posição: a agenda e a hora dizem onde estão.

Use o Ateliê de Sprites para os vizinhos: cada um com andar nas 4 direções e um retrato grande para a caixa de diálogo.

## Prática

1. Crie `assets/vizinhos/zefa.json` e `bento.json` com agendas, gostos e falas.
2. FAÇA: complete a escolha do destino pela agenda (dia, clima e hora) e o teleporte para quem está fora do mapa atual.
3. FAÇA: complete a amizade com conversa diária, presentes, limite semanal e aniversário.
4. FAÇA: complete a escolha da fala mais específica que vale hoje.
5. Crie um evento de 2 corações da dona Zefa como lista de comandos.
6. Junte tudo no save ao dormir e teste fechar e abrir o jogo em dias diferentes.

## Arquivos do exercício

- [`lib/vizinhos/vizinho.dart`](exercicio/lib/vizinhos/vizinho.dart)

## Pronto quando

- [ ] Os vizinhos seguem a agenda do dia e do clima, andando com A* ou teleportados fora da tela
- [ ] Conversa diária, presentes, limite semanal e aniversário mudam a amizade certa
- [ ] Cada vizinho escolhe a fala mais específica do dia
- [ ] O evento de 2 corações funciona e o save guarda o sítio inteiro

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

