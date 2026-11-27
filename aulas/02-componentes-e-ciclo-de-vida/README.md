# Aula 2 · Componentes e ciclo de vida

_Como a Flame monta, atualiza e remove componentes, e como criar seus próprios componentes em arquivos separados._

Usa: Aula 1, Oficina Flutter 2 · componentes e laço do jogo

## Teoria

Tudo na Flame é um **componente** numa árvore: o jogo tem o `world` e a `camera`; o world tem plataformas, ossos e o caramelo; o caramelo pode ter um hitbox como filho. Cada componente passa pelo mesmo **ciclo de vida**.

Método | Quando roda | Use para | 

`onLoad()` | Uma vez, antes de entrar na árvore (pode ser `async`) | Carregar imagens, criar filhos | 

`onMount()` | Toda vez que entra na árvore | Ler o pai, registrar coisas | 

`onGameResize(size)` | Ao montar e quando a janela muda | Ajustar posições à tela | 

`update(dt)` | A cada quadro | Movimento e regras | 

`render(canvas)` | A cada quadro, depois do update | Desenho próprio | 

`onRemove()` | Ao sair da árvore | Limpar timers e listeners | 

#### Três regras práticas

- **Ordem de desenho:** filhos são desenhados por `priority` (maior fica na frente). Use para pôr o caramelo à frente do cenário.

- **Acesso ao jogo:** o mixin `HasGameReference<CarameloGame>` dá a propriedade `game` já com o tipo certo.

- **Mundo × tela:** o que vai em `world` se move com a câmera. Placar e botões vão em `camera.viewport`, que fica parado na tela.

```
class Osso extends SpriteAnimationComponent with HasGameReference<CarameloGame> {
  Osso({required super.position}) : super(size: Vector2.all(16));

  double _tempo = 0;
  late final double _yBase = position.y;

  @override
  Future<void> onLoad() async {
    animation = await game.loadSpriteAnimation(
      'osso.png',
      SpriteAnimationData.sequenced(amount: 6, stepTime: 0.1, textureSize: Vector2.all(16)),
    );
  }

  @override
  void update(double dt) {
    super.update(dt);               // sempre chame o super: ele avança a animação
    _tempo += dt;
    position.y = _yBase + sin(_tempo * 4) * 2;   // flutua
  }
}
```

Esqueceu o `super.update(dt)`? A animação para e os filhos param de atualizar. É o erro mais comum ao sair do simulador.

## Prática

1. Crie a pasta `lib/componentes/` com os arquivos `plataforma.dart` e `osso.dart`.
2. FAÇA: complete a classe `Plataforma` para desenhar um retângulo verde com um hitbox passivo.
3. FAÇA: complete o `Osso` para animar e flutuar.
4. No `onLoad` do jogo, troque o retângulo do chão por plataformas e adicione 3 ossos.
5. Coloque um `print` em cada método do ciclo de vida do Osso, rode e confira a ordem no console.

## Arquivos do exercício

- [`lib/componentes/plataforma.dart`](exercicio/lib/componentes/plataforma.dart)
- [`lib/componentes/osso.dart`](exercicio/lib/componentes/osso.dart)

## Pronto quando

- [ ] Três ossos animados flutuam sobre as plataformas
- [ ] O console mostra onLoad → onMount → onGameResize antes do primeiro update
- [ ] Cada componente está no seu próprio arquivo

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

