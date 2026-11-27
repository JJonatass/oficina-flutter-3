# Aula 43 · Salvamento, morte e atalhos

_Pontos de salvamento que guardam o mundo inteiro, morte que volta ao último ponto, e atalhos de mão única que tornam a volta pelo mundo rápida._

Usa: Aulas 15, 19, 40 e 42

## Teoria

Num metroidvania, o jogador passa horas no mesmo mundo. O salvamento precisa guardar **tudo** que mudou, e a morte precisa custar algo sem jogar fora uma hora de jogo.

#### O que é salvo

Estado | Exemplo | 

Onde o caramelo está | Sala e ponto de salvamento | 

Habilidades | {pulo_duplo, dash} | 

Vida máxima | 5 corações | 

Itens pegos | {"poco:osso_dourado_1", "forja:coracao_2"} | 

Mudanças no mundo | Rochas quebradas, atalhos abertos, chefes derrotados | 

Exploração | Salas visitadas e marcadores do mapa | 

Cada item e cada mudança tem um **identificador estável** (sala + nome), para o jogo saber, ao carregar uma sala, o que não deve reaparecer. Tudo vira JSON no `shared_preferences`, como o inventário da Aula 19, em espaços de save separados.

#### A morte

Morrer volta ao último ponto de salvamento com a vida cheia. As habilidades e os itens pegos **antes** do salvamento ficam; os pegos depois, não. Isso faz o jogador valorizar o próximo banco sem perder horas.

#### Atalhos de mão única

Uma porta que só abre por um lado (uma alavanca do outro lado, uma grade que cai) é a grande ferramenta para a volta pelo mundo: o jogador dá uma volta longa, abre o atalho e nunca mais precisa fazer o caminho comprido. O atalho aberto vai para as "mudanças no mundo" e fica salvo.

Ponha um ponto de salvamento antes de cada chefe e no máximo a 2 ou 3 minutos de qualquer lugar do mundo. Perder 10 minutos por uma morte faz o jogador desistir.

## Prática

1. Crie o `SaveDoMundo` com tudo da tabela, com `toJson`/`fromJson` e 3 espaços de save.
2. FAÇA: complete `salvar` e `carregar`.
3. Crie o ponto de salvamento: encostar e apertar para cima salva, enche a vida e mostra um aviso.
4. FAÇA: ao carregar uma sala, não crie itens já pegos nem rochas já quebradas.
5. Faça a morte voltar ao último ponto de salvamento, descartando o que foi pego depois.
6. Crie um atalho de mão única com alavanca e confira que ele continua aberto depois de salvar e fechar o jogo.

## Arquivos do exercício

- [`lib/mundo/save.dart`](exercicio/lib/mundo/save.dart)

## Pronto quando

- [ ] Salvar guarda sala, habilidades, vida, itens, mudanças e exploração
- [ ] Itens pegos e rochas quebradas não voltam ao reentrar na sala
- [ ] A morte volta ao último banco e descarta o que foi pego depois
- [ ] Um atalho aberto continua aberto depois de fechar e abrir o jogo

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

