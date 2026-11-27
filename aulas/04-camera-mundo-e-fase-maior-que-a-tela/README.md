# Aula 4 · Câmera, mundo e fase maior que a tela

_Resolução fixa, câmera que segue o caramelo, limites da fase, fundo fixo e placar preso na tela._

Usa: Aula 3

## Teoria

Desde a Aula 1 o jogo usa `CameraComponent.withFixedResolution(width: 320, height: 180)`. Isso quer dizer: o jogo sempre "pensa" em 320×180 pixels, e a Flame escala esse quadro para caber na janela, com faixas nas bordas se a proporção for outra. Para pixel art, é o que mantém os sprites de 16×16 nítidos e do mesmo tamanho em qualquer tela.

#### As partes da câmera

- **viewfinder:** o "olho" da câmera dentro do world. Tem `position`, `zoom` e `anchor`.

- **viewport:** a janela na tela. Componentes adicionados nele não se movem com o world (placar, botões).

- **backdrop:** uma camada atrás do world, também presa na tela (céu, montanhas distantes).

#### Seguir e limitar

```
camera.viewfinder.anchor = Anchor.center;
camera.follow(caramelo, maxSpeed: 200);           // persegue com velocidade máxima
camera.setBounds(Rectangle.fromLTRB(160, 90, larguraFase - 160, 90));
```

Os limites são para a **posição do viewfinder**, não para a borda da tela. Com âncora no centro e tela de 320×180, o viewfinder vai de x = 160 até largura − 160, e o y fica travado em 90 se a fase tem 180 de altura.

Evite `zoom` quebrado com pixel art (1,5 ou 2,3): pixels ficam com larguras diferentes. Prefira zoom inteiro ou a resolução fixa.

## Prática

1. Crie uma fase de 960 px de largura: chão em três pedaços com buracos e 6 plataformas no ar.
2. Mude a âncora do viewfinder para o centro e faça a câmera seguir o caramelo.
3. FAÇA: limite a câmera para não mostrar fora da fase.
4. FAÇA: coloque o céu (`ceu.png`) no `camera.backdrop`, esticado para 320×180.
5. FAÇA: se o caramelo cair abaixo de y = 220, volte-o para o início.
6. Mova o título para `camera.viewport` e confira que ele fica parado.

## Arquivos do exercício


**lib/caramelo_game.dart (onLoad)**

```
static const larguraFase = 960.0;

  @override
  Future<void> onLoad() async {
    await world.addAll([
      Plataforma(position: Vector2(0, 160), size: Vector2(300, 20)),
      Plataforma(position: Vector2(340, 160), size: Vector2(260, 20)),
      Plataforma(position: Vector2(650, 160), size: Vector2(310, 20)),
      // ... plataformas no ar e ossos
    ]);
    caramelo = Caramelo(position: Vector2(40, 160));
    await world.add(caramelo);

    camera.viewfinder.anchor = Anchor.center;
    camera.follow(caramelo, maxSpeed: 220);
    // FAÇA: camera.setBounds(...)
    // FAÇA: céu no camera.backdrop
    camera.viewport.add(TextComponent(text: 'Caramelo Corre', position: Vector2(8, 6)));
  }
```

## Pronto quando

- [ ] A câmera segue o caramelo e para nas bordas da fase
- [ ] O céu fica parado atrás e o título não se move
- [ ] Cair no buraco devolve o caramelo ao início
- [ ] A janela pode mudar de tamanho sem deformar os pixels

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

