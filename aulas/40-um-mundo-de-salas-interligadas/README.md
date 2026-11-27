# Aula 40 · Um mundo de salas interligadas

_O subsolo do caramelo como um conjunto de salas, cada uma num arquivo do Ateliê de Mapas, ligadas por portas, com transição suave e câmera presa à sala atual._

Usa: Aulas 4, 16 e 28

## Teoria

O sexto jogo, **Caramelo nos Túneis**, é um metroidvania: um mundo grande e contínuo, explorado de volta e de novo, em que cada habilidade nova abre partes que antes eram inalcançáveis. O nome junta dois clássicos que definiram o gênero. A base é o caramelo de plataforma das Partes 1 a 4; o que muda é a **estrutura do mundo**.

#### O mundo é um grafo de salas

Em vez de uma fase longa, o mundo é feito de **salas** (uma tela ou um pouco mais), cada uma montada no Ateliê de Mapas e salva num `.tmx` próprio. As salas se ligam por **portas**: objetos com o nome da sala de destino e o nome da porta de chegada. Isso é um grafo, como na Oficina de Grafos: salas são vértices, portas são arestas.

```
entrada ── corredor ── poço ── galeria
               │                  │
            cisterna ─────────── forja
```

#### Carregar só a sala atual

O jogo mantém na memória só a sala em que o caramelo está. Ao passar por uma porta:

- a tela escurece (fade de 0,2 s) e a lógica pausa;

- a sala atual sai do world e a nova é carregada com `montarFase` (Aula 28);

- o caramelo aparece na porta de chegada, e a câmera ganha os limites da nova sala;

- a tela clareia e a lógica volta.

#### Câmera por sala

Cada sala define os próprios limites (Aula 4). Numa sala do tamanho da tela, a câmera fica parada; numa sala comprida, ela segue o caramelo até as bordas. Essa câmera que "trava" em cada sala é uma marca do gênero.

Salas pequenas carregam rápido e são fáceis de dividir pela turma: cada grupo monta algumas salas no Ateliê de Mapas, e a lista de portas junta tudo num mundo só.

## Prática

1. Crie o projeto `caramelo_nos_tuneis` a partir do caramelo de plataforma, ligado ao `core_game`.
2. No Ateliê de Mapas, monte 5 salas (entrada, corredor, poço, cisterna, galeria) com o mesmo tileset. Marque as portas como objetos de chegada com o nome da sala de destino.
3. Crie `lib/mundo/salas.dart` com a lista de salas e portas.
4. FAÇA: complete `entrarNaSala`: fade, troca da sala, caramelo na porta de chegada e limites da câmera.
5. Faça a porta disparar a troca quando o caramelo encostar nela.
6. Atravesse o mundo de ponta a ponta e confira que nenhuma porta leva a lugar errado.

## Arquivos do exercício

- [`lib/mundo/salas.dart`](exercicio/lib/mundo/salas.dart)

**lib/tuneis_game.dart (troca de sala)**

```
String salaAtual = 'entrada';
  TiledComponent? _mapa;
  bool trocando = false;

  Future<void> entrarNaSala(String nome, String portaChegada) async {
    if (trocando) return;
    trocando = true;
    // FAÇA:
    // 1. escurecer (overlay 'fade' ou um RectangleComponent preto no viewport com OpacityEffect)
    // 2. remover _mapa e os objetos da sala anterior do world
    // 3. _mapa = await montarFase(world, arquivo: salas[nome]!.arquivo, parede: ..., objeto: ...)
    //    no objeto 'fim' com props/nome igual a portaChegada, posicione o caramelo
    // 4. camera.setBounds(Rectangle.fromLTWH(0, 0, _mapa!.width, _mapa!.height), considerViewport: true)
    // 5. clarear
    salaAtual = nome;
    trocando = false;
  }
```

## Pronto quando

- [ ] O mundo tem pelo menos 5 salas ligadas por portas
- [ ] A troca de sala tem fade e o caramelo aparece na porta certa
- [ ] A câmera fica presa aos limites de cada sala
- [ ] Atravessar o mundo de ponta a ponta e voltar funciona sem erro

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

