# Aula 10 · Áudio de verdade

_Efeitos e música com flame_audio: pré-carregamento, volumes, botão de mudo e a regra dos navegadores sobre som._

Usa: Aula 7

## Teoria

Som é metade da sensação de um jogo. O pacote `flame_audio` cuida de dois tipos:

- **Efeitos curtos** (pulo, osso, dano): `FlameAudio.play('pulo.wav')`. Para sons repetidos muito rápido, como passos, `FlameAudio.createPool` reaproveita tocadores.

- **Música de fundo**: `FlameAudio.bgm` toca em loop e, com `bgm.initialize()`, pausa sozinha quando o app vai para segundo plano.

#### Pré-carregar

O primeiro `play` de um arquivo que não foi carregado atrasa: o primeiro pulo sai sem som ou com atraso. Carregue tudo antes de jogar com `FlameAudio.audioCache.loadAll([...])`. Os arquivos ficam em `assets/audio/`.

#### A regra do navegador

Navegadores **bloqueiam som até o jogador interagir** com a página. Por isso a música começa no toque do botão Jogar, nunca no `main`.

#### De onde vêm os sons

- **Gerar:** sites como o jsfxr criam efeitos de 8 bits e exportam `.wav`.

- **Bibliotecas livres:** Kenney e OpenGameArt têm pacotes com licença para uso em jogos. Sempre confira a licença e dê crédito quando pedido.

Centralize o áudio numa classe `Som`. Assim o botão de mudo, os volumes e uma troca de pacote mudam num lugar só.

## Prática

1. Instale: `flutter pub add flame_audio`.
2. Gere ou baixe `pulo.wav`, `osso.wav`, `dano.wav` e uma música `tema.mp3`. Coloque em `assets/audio/` e declare a pasta no `pubspec.yaml`.
3. Crie `lib/som.dart`.
4. FAÇA: complete `Som` e chame `Som.carregar()` e `FlameAudio.bgm.initialize()` no `main`.
5. Toque os efeitos no pulo, ao pegar osso e ao levar dano. A música começa no botão Jogar e para ao voltar ao menu.
6. Adicione um botão de mudo no Hud.

## Arquivos do exercício

- [`lib/som.dart`](exercicio/lib/som.dart)

## Pronto quando

- [ ] Pulo, osso e dano têm som, sem atraso no primeiro toque
- [ ] A música começa ao jogar e para no menu
- [ ] O botão de mudo desliga música e efeitos
- [ ] Os créditos dos sons estão anotados no README

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

