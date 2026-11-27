# Aula 21 · Hordas, tiros e reaproveitamento

_Ondas de inimigos, tiro automático no mais próximo, pool de objetos e colisão por quadtree para manter 60 FPS com centenas de coisas na tela._

Usa: Aulas 12 e 20

## Teoria

Roguelikes de ação têm muitos objetos ao mesmo tempo: dezenas de inimigos e centenas de tiros. Criar e destruir cada um custa memória e tempo, e o coletor de lixo causa engasgos.

#### Pool de objetos

Em vez de destruir o tiro que acertou, você o **guarda** numa lista de livres. Para o próximo tiro, pega um da lista; só cria um novo se a lista estiver vazia.

```
class Pool<T extends Component> {
  Pool(this.criar);
  final T Function() criar;
  final _livres = <T>[];

  T pegar() => _livres.isNotEmpty ? _livres.removeLast() : criar();
  void devolver(T c) { c.removeFromParent(); _livres.add(c); }
}
```

Cuidado: o `onLoad` roda uma vez só. O que precisa ser zerado a cada uso (posição, direção, tempo de vida) vai num método `reiniciar` chamado ao pegar do pool.

#### Colisão por quadtree

A detecção padrão compara objetos que se sobrepõem num eixo. Com centenas espalhados por uma masmorra grande, a **quadtree** divide o espaço em quadrantes e só compara quem está perto: troque `HasCollisionDetection` por `HasQuadTreeCollisionDetection` e chame `initializeCollisionDetection` com o tamanho do mundo.

#### Ondas

Um componente `Ondas` conta o tempo e solta inimigos nas bordas da sala em quantidade crescente: onda n tem 4 + 2n inimigos. A dificuldade vira uma fórmula fácil de ajustar.

Meça antes e depois, como na Aula 12. A meta é 60 FPS com 300 tiros e 80 inimigos num celular simples.

## Prática

1. Crie `lib/combate/tiro.dart`, `pool.dart` e `ondas.dart`.
2. FAÇA: complete o `Tiro` com `reiniciar` e devolução ao pool ao acertar, bater na parede ou passar de 1,2 s.
3. FAÇA: o caramelo atira sozinho a cada 0,35 s no inimigo mais próximo.
4. Inimigos ganham vida (3 acertos) e piscam ao levar tiro.
5. Troque para quadtree e meça o FPS com 80 inimigos, com e sem pool.
6. Anote a tabela antes/depois no README.

## Arquivos do exercício

- [`lib/combate/tiro.dart`](exercicio/lib/combate/tiro.dart)

**lib/masmorra_game.dart (trecho)**

```
class MasmorraGame extends FlameGame
    with HasQuadTreeCollisionDetection, HasKeyboardHandlerComponents, Sensacao {
  late final tiros = Pool<Tiro>(Tiro.new);

  @override
  Future<void> onLoad() async {
    final m = gerarMasmorra(semente);
    // tamanho do mundo: da menor à maior sala
    initializeCollisionDetection(
      mapDimensions: const Rect.fromLTWH(-3000, -3000, 6000, 6000),
      minimumDistance: 16,
    );
    // ...
  }

  void atirar(Vector2 origem, Vector2 dir) {
    final t = tiros.pegar()..reiniciar(origem, dir);
    world.add(t);
  }
}
// Tiro e inimigos ficam em arquivos próprios; tiro.png vem dos sprites da Oficina 2.
```

## Pronto quando

- [ ] O caramelo atira sozinho no inimigo mais próximo
- [ ] Tiros acertados ou velhos voltam ao pool, sem criar objetos novos o tempo todo
- [ ] As ondas crescem e a contagem aparece na tela
- [ ] Você tem números de FPS antes e depois do pool e da quadtree

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

