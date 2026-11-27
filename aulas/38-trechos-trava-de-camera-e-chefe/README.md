# Aula 38 · Trechos, trava de câmera e chefe

_A rua dividida em trechos que travam a câmera até o bando cair, caixas e latas com itens, e um chefe com golpes avisados e fases de vida._

Usa: Aulas 28, 33 e 37

## Teoria

O ritmo de um beat ’em up vem de uma alternância simples: **andar, parar e brigar, andar de novo**. Quem controla isso é a câmera.

#### Trava de câmera

A fase é dividida em **trechos**, marcados no Ateliê de Mapas com objetos (ou numa lista no código). Quando o caramelo chega ao fim de um trecho:

- a câmera para de avançar e o caramelo não passa da borda da tela;

- as ondas do trecho entram pelos dois lados;

- com a última onda derrotada, aparece a seta **SIGA →** e a câmera volta a seguir.

A câmera só anda para a frente, nunca volta: o jogador não pode recuar para fugir da briga.

#### Objetos quebráveis

Latas de lixo e caixas apanham como inimigos (área de dano, vida pequena) e soltam um item: osso cura um pouco, osso dourado cura muito, moeda dá pontos. Eles também servem para dar respiro ao jogador entre ondas.

#### O chefe

- **Golpe avisado:** antes de cada ataque forte, o chefe pisca ou se agacha por uns 25 quadros. O jogador precisa ter chance de ver e reagir.

- **Padrões:** investida que atravessa a tela, pisão que atinge uma área em volta, arranhão em sequência. Ele alterna os padrões em ordem com um pouco de sorteio.

- **Fases de vida:** com metade da vida, fica mais rápido e chama dois gatos de reforço. Muda a barra de vida de cor para o jogador perceber.

- **Resistência a combo:** depois de 4 golpes seguidos, ele se solta com um empurrão em volta. Sem isso, o chefe morre preso numa cadeia infinita.

O chefe tem barra de vida própria, grande, no topo da tela, com o nome. É um detalhe pequeno que muda a sensação da luta.

## Prática

1. Marque 4 trechos na rua do Ateliê de Mapas com objetos de chegada (ou uma lista de x no código), cada um com 2 ou 3 ondas.
2. FAÇA: complete o `Trechos`: trava, ondas, SIGA → e câmera que só avança.
3. Espalhe latas e caixas quebráveis com itens.
4. FAÇA: complete o chefe com aviso antes do golpe, os três padrões e a fase de metade da vida.
5. Faça o chefe se soltar depois de 4 golpes seguidos.
6. Jogue a fase inteira e marque o tempo: entre 4 e 7 minutos é um bom tamanho.
7. Arquivos prontos desta aula (no fim da lista abaixo): `lib/briga_game.dart`. Eles completam o que a aula usa; leia, mas não precisa reescrever.

## Arquivos do exercício

- [`lib/fase/trechos.dart`](exercicio/lib/fase/trechos.dart)
- [`lib/briga_game.dart`](exercicio/lib/briga_game.dart)

## Pronto quando

- [ ] A câmera trava em cada trecho, solta as ondas e libera com SIGA →
- [ ] A câmera nunca anda para trás
- [ ] Latas e caixas quebram e soltam itens
- [ ] O chefe avisa antes dos golpes, muda na metade da vida e se solta de combos longos

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

