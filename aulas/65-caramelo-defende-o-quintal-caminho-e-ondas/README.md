# Aula 65 · Caramelo Defende o Quintal: caminho e ondas

_Inimigos que seguem um caminho desenhado no Tiled, medindo o quanto já andaram, e ondas descritas como dados com um gerador que solta cada inimigo na hora certa._

Usa: Aulas 4, 28 e 60

## Teoria

O décimo primeiro jogo, **Caramelo Defende o Quintal**, é um tower defense: gatos atravessam o quintal para roubar os ossos enterrados, e o caramelo constrói "torres" (o regador que molha, o latidor que assusta, a catapulta de bolinhas) ao longo do caminho.

#### O caminho como lista de pontos

No Ateliê de Mapas ou no Tiled, o caminho é uma **polilinha** numa camada de objetos: uma lista de pontos da entrada até os ossos. O inimigo não "procura" o caminho; ele avança uma distância por quadro ao longo da linha.

#### Progresso: a medida mais importante

Cada inimigo guarda `progresso`, a distância já percorrida. A posição sai do progresso: percorre os trechos da polilinha somando comprimentos até achar o trecho onde ele está e interpola. O progresso serve para muito mais que desenhar:

- as torres escolhem o alvo "mais adiantado" comparando progressos;

- o inimigo chega aos ossos quando `progresso >= comprimentoTotal`;

- efeitos de empurrar para trás só diminuem o progresso.

#### Ondas como dados

```
{ "onda": 3, "grupos": [
  { "tipo": "gato", "quantidade": 8, "intervalo": 0.8, "atraso": 0 },
  { "tipo": "gato_rapido", "quantidade": 4, "intervalo": 0.5, "atraso": 6 } ] }
```

Um **gerador** lê a onda e, a cada quadro, solta os inimigos cujo horário chegou. A onda acaba quando todos foram soltos e nenhum está vivo; aí aparece o botão "Próxima onda" (chamar mais cedo dá um bônus de moedas).

#### Vidas

O quintal tem 20 ossos. Cada gato que chega leva 1 (o grandão leva 5). Zero ossos: fim de jogo.

Use o passo fixo da Aula 30 desde já: na Aula 69 o jogo terá velocidade 2× e simulação sem tela, e o passo fixo garante o mesmo resultado nos dois casos.

## Prática

1. Crie o projeto `defende_o_quintal` e desenhe o quintal no Ateliê de Mapas com uma polilinha `caminho`.
2. Leia a polilinha com flame_tiled e calcule o comprimento de cada trecho e o total.
3. FAÇA: complete `posicaoEm(progresso)` no caminho.
4. FAÇA: complete o gerador que solta os grupos da onda no tempo certo e detecta o fim da onda.
5. Faça o inimigo avançar pelo progresso, virar o sprite na direção do trecho e tirar ossos ao chegar.
6. Mostre ossos, moedas, número da onda e o botão Próxima onda.

## Arquivos do exercício

- [`lib/caminho.dart`](exercicio/lib/caminho.dart)
- [`lib/gerador.dart`](exercicio/lib/gerador.dart)

## Pronto quando

- [ ] Os gatos seguem a polilinha do mapa com velocidade constante
- [ ] Cada inimigo sabe seu progresso e chegar aos ossos tira vidas
- [ ] As ondas vêm de JSON e cada grupo sai no tempo certo
- [ ] O fim da onda libera o botão Próxima onda

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

