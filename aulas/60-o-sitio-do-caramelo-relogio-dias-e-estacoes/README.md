# Aula 60 · O Sítio do Caramelo: relógio, dias e estações

_O tempo como o coração do jogo: um relógio que anda, dias com começo e fim, energia, estações de 28 dias, dormir para salvar e eventos que avisam quem precisa saber._

Usa: Aulas 6, 15 e 16

## Teoria

O décimo jogo, **O Sítio do Caramelo**, é uma fazendinha no estilo Stardew Valley: o caramelo herda um sítio abandonado, planta, cria, vende na feira e faz amizade com os vizinhos. Não há vilão; o desafio é o **tempo**. Tudo gira em torno do relógio: plantas crescem por dia, lojas abrem em certos horários, vizinhos andam por agenda.

#### O relógio do jogo

Unidade | Valor | 

Passo do relógio | 10 minutos do jogo a cada 7 segundos reais | 

Dia | das 6h às 2h (cerca de 14 minutos reais) | 

Estação | 28 dias: primavera, verão, outono, inverno | 

Ano | 4 estações | 

O relógio anda em passos de 10 minutos, não contínuo: é mais fácil de ler na tela e de usar nas regras ("a loja abre às 9h00"). O relógio **para** em menus, diálogos e na pausa.

#### Energia e o fim do dia

- Usar ferramentas gasta **energia** (enxada 2, regador 2, machado 4). Sem energia, o caramelo fica lento.

- **Dormir** encerra o dia: as plantas crescem, a caixa de envio é vendida, a energia volta e o jogo **salva**.

- Às 2h o caramelo desmaia onde estiver, acorda em casa e perde parte dos ossos dourados. Isso ensina a voltar cedo.

#### Quem precisa saber que o dia virou?

Plantas, máquinas, loja, vizinhos, clima: muita coisa reage à virada. Em vez do relógio chamar cada um, ele publica **eventos** (Aula 6 com flame_bloc, ou um `Stream`): `NovaHora`, `NovoDia`, `NovaEstacao`. Cada sistema escuta só o que lhe interessa. Um sistema novo (pescaria, por exemplo) só precisa escutar, sem mexer no relógio.

#### Clima

No começo de cada dia, sorteia-se o clima com a semente do save: sol, chuva (rega tudo sozinha), tempestade ou neve no inverno. A TV da casa mostra a previsão do dia seguinte, para o jogador planejar.

A luz da Aula 24 dá vida ao relógio: a cor do ambiente muda do amanhecer laranja ao meio-dia claro e à noite azul, e as tochas acendem sozinhas às 18h.

## Prática

1. Crie o projeto `sitio_do_caramelo` com a base da Parte 2 (flame_bloc e telas Flutter).
2. Crie `lib/tempo/relogio.dart` com hora, dia, estação e ano.
3. FAÇA: complete o avanço em passos de 10 minutos e os eventos de nova hora, novo dia e nova estação.
4. FAÇA: complete o dormir: avança para o próximo dia às 6h, recupera energia e salva.
5. Mostre o relógio no canto ("Ter 12 · Primavera · 9:40") e pare o tempo nos menus.
6. Use a hora para mudar a luz do ambiente e acender as tochas às 18h.

## Arquivos do exercício

- [`lib/tempo/relogio.dart`](exercicio/lib/tempo/relogio.dart)

## Pronto quando

- [ ] O relógio anda em passos de 10 minutos e para em menus
- [ ] Dormir vira o dia, recupera a energia e salva
- [ ] Às 2h o caramelo desmaia e acorda em casa no dia seguinte
- [ ] Plantas, loja e luz reagem aos eventos sem o relógio conhecê-los

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

