from aulas_p1p2 import aula

# ---------------------------------------------------------------- PARTE 5 · TOP-DOWN
aula(
id=16, parte=5, titulo="Um núcleo para três jogos",
resumo="Extrair do Caramelo Corre um pacote core_game com som, recordes, shader, comportamentos e game feel, para reaproveitar no top-down e no roguelike.",
usa=["Aulas 5, 9, 10, 11 e 15"],
teoria=r"""
<p>Os próximos dois jogos (uma aventura top-down e um roguelike) precisam de muita coisa que o Caramelo Corre já tem: a classe <code>Som</code>, os <code>Recordes</code>, o shader de tela, a patrulha, o tremor e a parada de impacto. Copiar e colar cria três versões que vão divergir. O caminho profissional é um <b>pacote local</b>.</p>
<h4>A pasta da oficina</h4>
<pre data-lang="text">oficina3/
├─ core_game/          ← pacote: flutter create --template=package core_game
│  ├─ lib/core_game.dart          (só exports)
│  ├─ lib/src/som.dart, recordes.dart, efeito_tela.dart, sensacao.dart
│  ├─ lib/src/comportamentos/patrulha.dart, onda.dart
│  └─ shaders/tela.frag
├─ caramelo_corre/     ← plataforma (Partes 1 a 4)
├─ caramelo_bairro/    ← top-down (Parte 5)
└─ caramelo_masmorra/  ← roguelike (Parte 6)</pre>
<p>Cada jogo usa o núcleo por caminho, sem publicar nada no pub.dev:</p>
<pre data-lang="yaml">dependencies:
  core_game:
    path: ../core_game</pre>
<h4>O que entra no núcleo</h4>
<ul>
<li>Só o que é <b>igual nos três jogos</b>. O caramelo de plataforma e o top-down se movem diferente: ficam em cada jogo.</li>
<li>Coisas que variam por jogo viram <b>parâmetro</b>: <code>Recordes('corre')</code> e <code>Recordes('bairro')</code> salvam com chaves diferentes.</li>
<li>O game feel do jogo (<code>tremer</code> e <code>congelar</code>) vira um <b>mixin</b> sobre <code>FlameGame</code>: cada jogo ganha os dois métodos com um <code>with Sensacao</code>.</li>
</ul>
<p class="nota">Assets de pacote são acessados com o prefixo <code>packages/core_game/</code>. O shader passa a ser carregado de <code>packages/core_game/shaders/tela.frag</code>.</p>
""",
passos=[
"Crie a pasta <code>oficina3/</code>, mova o <code>caramelo_corre</code> para dentro e crie o pacote com <code>flutter create --template=package core_game</code>.",
"No pacote, rode <code>flutter pub add flame flame_audio flame_behaviors shared_preferences</code>.",
"Mova <code>som.dart</code>, <code>efeito_tela.dart</code>, os comportamentos e o shader para o núcleo.",
"FAÇA: transforme <code>Recordes</code> numa classe com o nome do jogo como prefixo das chaves.",
"FAÇA: crie o mixin <code>Sensacao</code> com <code>tremer</code> e <code>congelar</code>.",
"Ligue o <code>caramelo_corre</code> ao núcleo, apague as cópias locais e confira que o jogo e o <code>flutter test</code> continuam funcionando.",
],
arquivos=[("core_game/lib/core_game.dart", r"""export 'src/comportamentos/onda.dart';
export 'src/comportamentos/patrulha.dart';
export 'src/efeito_tela.dart';
export 'src/recordes.dart';
export 'src/sensacao.dart';
export 'src/som.dart';
"""), ("core_game/lib/src/sensacao.dart", r"""import 'package:flame/components.dart';
import 'package:flame/effects.dart';
import 'package:flame/game.dart';

mixin Sensacao on FlameGame {
  double _congelado = 0;

  // FAÇA: congelar(segundos) e tremer({forca}) como na Aula 11

  @override
  void update(double dt) {
    // FAÇA: enquanto congelado, só desconte o tempo e não chame super.update
    super.update(dt);
  }
}
"""), ("core_game/lib/src/recordes.dart", r"""import 'package:shared_preferences/shared_preferences.dart';

class Recordes {
  const Recordes(this.jogo);
  final String jogo;          // 'corre', 'bairro', 'masmorra'

  String _chave(String nome) => '$jogo.$nome';

  // FAÇA: Future<int> ler(String nome)
  // FAÇA: Future<bool> salvarSeMelhor(String nome, int valor)
}
""")],
gabarito=[("core_game/lib/src/sensacao.dart", r"""mixin Sensacao on FlameGame {
  double _congelado = 0;

  void congelar(double segundos) => _congelado = segundos;

  void tremer({double forca = 3}) {
    camera.viewport.add(MoveEffect.by(
      Vector2(forca, 0),
      EffectController(duration: 0.04, alternate: true, repeatCount: 3),
    ));
  }

  @override
  void update(double dt) {
    if (_congelado > 0) {
      _congelado -= dt;
      return;
    }
    super.update(dt);
  }
}"""), ("core_game/lib/src/recordes.dart", r"""  Future<int> ler(String nome) async =>
      (await SharedPreferences.getInstance()).getInt(_chave(nome)) ?? 0;

  Future<bool> salvarSeMelhor(String nome, int valor) async {
    final prefs = await SharedPreferences.getInstance();
    if (valor <= (prefs.getInt(_chave(nome)) ?? 0)) return false;
    await prefs.setInt(_chave(nome), valor);
    return true;
  }"""), ("caramelo_corre (uso)", r"""# pubspec.yaml
dependencies:
  core_game:
    path: ../core_game

// lib/caramelo_game.dart
import 'package:core_game/core_game.dart';

class CarameloGame extends FlameGame
    with HasCollisionDetection, HasKeyboardHandlerComponents, Sensacao { ... }

// no PainelFim
const recordes = Recordes('corre');
recordes.salvarSeMelhor('ossos', ossos);

// core_game/lib/src/efeito_tela.dart
final programa = await FragmentProgram.fromAsset('packages/core_game/shaders/tela.frag');""")],
pronto=["O pacote core_game existe e o Caramelo Corre depende dele por caminho", "Não sobrou cópia de Som, Recordes, shader ou comportamentos no jogo", "flutter test continua passando", "O mixin Sensacao dá tremer e congelar ao jogo"],
quiz=[
("Como um jogo usa o pacote local core_game?", ["Publicando no pub.dev", "core_game: path: ../core_game no pubspec", "Copiando a pasta para lib/"], 1,
 "A dependência por caminho usa o pacote direto do disco."),
("O movimento do caramelo de plataforma deve ir para o núcleo?", ["Sim, tudo vai para o núcleo", "Não, ele é diferente no top-down e no roguelike", "Só a gravidade"], 1,
 "No núcleo fica só o que é igual nos três jogos."),
("Como carregar um asset que está dentro do pacote core_game?", ["'shaders/tela.frag'", "'packages/core_game/shaders/tela.frag'", "'../core_game/shaders/tela.frag'"], 1,
 "Assets de pacote ganham o prefixo packages/nome_do_pacote/."),
]
)

aula(
id=17, parte=5, titulo="Mundo top-down com Tiled",
resumo="O bairro do caramelo desenhado no Tiled e carregado com flame_tiled: paredes, objetos, profundidade por Y e joystick na tela.",
usa=["Aula 16", "Oficina Flutter 2 · mapas do Tiled"],
teoria=r"""
<p>O segundo jogo, <b>Caramelo no Bairro</b>, é uma aventura vista de cima: ruas, casas, uma praça, vizinhos para conversar e gatos que perseguem. Sem gravidade, o caramelo anda em 8 direções.</p>
<h4>Do Tiled para a Flame</h4>
<p>Na Oficina 2 você montou mapas no simulador. Aqui o pacote <code>flame_tiled</code> lê o <code>.tmx</code> do editor Tiled de verdade. Por padrão, ele procura os mapas em <code>assets/tiles/</code>.</p>
<pre data-lang="dart">final mapa = await TiledComponent.load('bairro.tmx', Vector2.all(16));
world.add(mapa);

final objetos = mapa.tileMap.getLayer&lt;ObjectGroup&gt;('objetos')!;
for (final o in objetos.objects) {
  if (o.name == 'caramelo') { ... }      // posição inicial
}</pre>
<p>Organize o mapa em camadas com papel claro: <b>chão</b> e <b>casas</b> (blocos desenhados), <b>paredes</b> (retângulos de colisão) e <b>objetos</b> (pontos com nome: caramelo, vizinhos, gatos, itens).</p>
<h4>Profundidade por Y</h4>
<p>Visto de cima, quem está mais embaixo na tela deve ser desenhado na frente. A regra é uma linha: <code>priority = position.y.toInt()</code> no <code>update</code> de cada personagem. Assim o caramelo passa atrás de um vizinho quando está acima dele.</p>
<h4>Movimento em 8 direções</h4>
<p>Somando as teclas, a diagonal vira o vetor (1, 1), de comprimento 1,41: o caramelo andaria 41% mais rápido na diagonal. Normalize o vetor antes de multiplicar pela velocidade. No celular, um <code>JoystickComponent</code> no viewport dá a mesma direção pelo <code>relativeDelta</code>.</p>
<p class="nota">Paredes no top-down são resolvidas empurrando o caramelo para fora pelo lado de menor sobreposição. É a mesma ideia do pouso da Aula 3, nos dois eixos.</p>
""",
passos=[
"Crie <code>caramelo_bairro</code> com <code>flutter create</code>, adicione <code>flame</code>, <code>flame_tiled</code> e o <code>core_game</code>.",
"No Tiled, monte um bairro de 40×30 blocos de 16 px com <code>tiles.png</code>: camadas chão, casas, paredes (objetos retangulares) e objetos (pontos com nome).",
"Salve em <code>assets/tiles/</code> (o .tmx e o tileset) e declare a pasta no pubspec.",
"FAÇA: carregue o mapa, crie uma <code>Parede</code> para cada retângulo da camada paredes e o caramelo no ponto caramelo.",
"FAÇA: complete o movimento em 8 direções, a resolução de paredes e a profundidade por Y.",
"Adicione o joystick no viewport e limite a câmera ao tamanho do mapa.",
],
arquivos=[("caramelo_bairro/lib/bairro_game.dart", r"""import 'package:core_game/core_game.dart';
import 'package:flame/collisions.dart';
import 'package:flame/components.dart';
import 'package:flame/game.dart';
import 'package:flame/input.dart';
import 'package:flame/experimental.dart';
import 'package:flame/geometry.dart';
import 'package:flame_tiled/flame_tiled.dart';
import 'package:material_ui/material_ui.dart';

import 'caramelo_top.dart';

class Parede extends PositionComponent {
  Parede({required super.position, required super.size});
  @override
  Future<void> onLoad() async => add(RectangleHitbox(collisionType: CollisionType.passive));
}

class BairroGame extends FlameGame
    with HasCollisionDetection, HasKeyboardHandlerComponents, Sensacao {
  BairroGame() : super(camera: CameraComponent.withFixedResolution(width: 320, height: 180));

  late CarameloTop caramelo;
  late JoystickComponent joystick;

  @override
  Future<void> onLoad() async {
    final mapa = await TiledComponent.load('bairro.tmx', Vector2.all(16));
    await world.add(mapa);

    // FAÇA: para cada objeto da camada 'paredes', adicione uma Parede
    // FAÇA: crie o caramelo no objeto de nome 'caramelo'

    joystick = JoystickComponent(
      knob: CircleComponent(radius: 12, paint: Paint()..color = Colors.white70),
      background: CircleComponent(radius: 30, paint: Paint()..color = Colors.white24),
      margin: const EdgeInsets.only(left: 24, bottom: 24),
    );
    camera.viewport.add(joystick);

    camera.follow(caramelo);
    camera.setBounds(Rectangle.fromLTWH(0, 0, mapa.width, mapa.height), considerViewport: true);
  }
}
"""), ("caramelo_bairro/lib/caramelo_top.dart", r"""import 'dart:math';

import 'package:flame/collisions.dart';
import 'package:flame/components.dart';
import 'package:flutter/services.dart';

import 'bairro_game.dart';

class CarameloTop extends SpriteAnimationComponent
    with HasGameReference<BairroGame>, KeyboardHandler, CollisionCallbacks {
  CarameloTop({required super.position})
      : super(size: Vector2.all(16), anchor: Anchor.center);

  static const velocidade = 70.0;
  final _teclas = Vector2.zero();
  final _direcao = Vector2.zero();

  @override
  Future<void> onLoad() async {
    animation = await game.loadSpriteAnimation('heroi.png',
        SpriteAnimationData.sequenced(amount: 4, stepTime: 0.12, textureSize: Vector2.all(16)));
    add(RectangleHitbox(position: Vector2(3, 8), size: Vector2(10, 8))); // só os pés
  }

  @override
  bool onKeyEvent(KeyEvent event, Set<LogicalKeyboardKey> k) {
    bool tem(LogicalKeyboardKey a, LogicalKeyboardKey b) => k.contains(a) || k.contains(b);
    _teclas.setValues(
      (tem(LogicalKeyboardKey.arrowRight, LogicalKeyboardKey.keyD) ? 1 : 0) -
          (tem(LogicalKeyboardKey.arrowLeft, LogicalKeyboardKey.keyA) ? 1 : 0).toDouble(),
      (tem(LogicalKeyboardKey.arrowDown, LogicalKeyboardKey.keyS) ? 1 : 0) -
          (tem(LogicalKeyboardKey.arrowUp, LogicalKeyboardKey.keyW) ? 1 : 0).toDouble(),
    );
    return true;
  }

  @override
  void update(double dt) {
    super.update(dt);
    // FAÇA: _direcao = joystick (se mexido) ou teclas, normalizada
    // FAÇA: ande, vire o sprite para o lado certo e anime só quando anda
    // FAÇA: priority = position.y.toInt()
  }

  @override
  void onCollision(Set<Vector2> pontos, PositionComponent other) {
    super.onCollision(pontos, other);
    // FAÇA: se other é Parede, empurre para fora pelo eixo de menor sobreposição
  }
}
""")],
gabarito=[("bairro_game.dart (onLoad)", r"""    final paredes = mapa.tileMap.getLayer<ObjectGroup>('paredes')!;
    for (final o in paredes.objects) {
      await world.add(Parede(position: Vector2(o.x, o.y), size: Vector2(o.width, o.height)));
    }

    final objetos = mapa.tileMap.getLayer<ObjectGroup>('objetos')!;
    final inicio = objetos.objects.firstWhere((o) => o.name == 'caramelo');
    caramelo = CarameloTop(position: Vector2(inicio.x, inicio.y));
    await world.add(caramelo);"""), ("caramelo_top.dart (update e onCollision)", r"""  @override
  void update(double dt) {
    super.update(dt);
    if (!game.joystick.delta.isZero()) {
      _direcao.setFrom(game.joystick.relativeDelta);
    } else {
      _direcao.setFrom(_teclas);
    }
    if (_direcao.length2 > 1) _direcao.normalize();

    position.addScaled(_direcao, velocidade * dt);
    if ((_direcao.x < 0 && scale.x > 0) || (_direcao.x > 0 && scale.x < 0)) flipHorizontally();
    playing = !_direcao.isZero();
    priority = position.y.toInt();
  }

  @override
  void onCollision(Set<Vector2> pontos, PositionComponent other) {
    super.onCollision(pontos, other);
    if (other is! Parede) return;
    final a = children.whereType<RectangleHitbox>().first.toAbsoluteRect();
    final b = other.toRect();
    final dx = min(a.right - b.left, b.right - a.left);
    final dy = min(a.bottom - b.top, b.bottom - a.top);
    if (dx < dy) {
      position.x += a.center.dx < b.center.dx ? -dx : dx;
    } else {
      position.y += a.center.dy < b.center.dy ? -dy : dy;
    }
  }""")],
pronto=["O bairro do Tiled aparece e a câmera fica dentro do mapa", "O caramelo anda em 8 direções com a mesma velocidade na diagonal", "Ele não atravessa paredes e desliza ao encostar de lado", "Passa atrás e na frente dos vizinhos conforme a altura", "Dá para jogar com o joystick no celular"],
quiz=[
("Sem normalizar, quanto mais rápido o caramelo anda na diagonal?", ["Igual", "Cerca de 41%", "O dobro"], 1,
 "O vetor (1, 1) tem comprimento √2 ≈ 1,41."),
("Qual regra faz quem está mais embaixo aparecer na frente?", ["priority = position.y", "priority = position.x", "anchor = center"], 0,
 "Ordenar pelo Y dá a ilusão de profundidade no top-down."),
("Onde o flame_tiled procura os mapas por padrão?", ["assets/images/", "assets/tiles/", "lib/maps/"], 1,
 "Mapas e tilesets ficam em assets/tiles/, declarados no pubspec."),
]
)

aula(
id=18, parte=5, titulo="Gatos que perseguem com A*",
resumo="O mapa vira uma grade, o A* acha o caminho e um comportamento com estados faz o gato patrulhar, perceber e perseguir.",
usa=["Aulas 5, 8 e 17", "Oficina Flutter 2 · busca de caminho"],
teoria=r"""
<p>Na Oficina 2 você viu BFS e A* funcionando no simulador. Aqui eles entram no jogo real como um <b>comportamento</b> reaproveitável.</p>
<h4>Do mapa para a grade</h4>
<p>Cada bloco de 16 px vira uma célula. Uma célula é parede se algum retângulo da camada paredes a cobre. O resultado é uma matriz <code>parede[y][x]</code>, montada uma vez no carregamento.</p>
<h4>A* em uma frase</h4>
<p>Explore primeiro a célula com menor <b>custo até aqui + estimativa até o alvo</b>. A estimativa (heurística) é a distância de Manhattan: |dx| + |dy|. Uma fila de prioridade (<code>HeapPriorityQueue</code> do pacote <code>collection</code>) sempre entrega a melhor candidata.</p>
<h4>Estados do gato</h4>
<table class="tab"><thead><tr><th>Estado</th><th>Faz</th><th>Muda quando</th></tr></thead><tbody>
<tr><td>Patrulha</td><td>Anda de um lado para o outro</td><td>Caramelo a menos de 80 px → alerta</td></tr>
<tr><td>Alerta</td><td>Para 0,4 s e mostra um "!"</td><td>Tempo acabou → persegue</td></tr>
<tr><td>Persegue</td><td>Segue o caminho do A*, recalculado a cada 0,5 s</td><td>Caramelo a mais de 140 px → volta</td></tr>
<tr><td>Volta</td><td>Caminha de volta ao ponto de origem</td><td>Chegou → patrulha</td></tr>
</tbody></table>
<p class="nota">Recalcular o caminho a cada quadro é desperdício: 60 buscas por segundo por gato. A cada meio segundo basta, e o gato ainda parece esperto.</p>
""",
passos=[
"Instale: <code>flutter pub add collection</code>.",
"Crie <code>lib/ia/grade.dart</code> com a função <code>aEstrela</code> e um teste em <code>test/a_estrela_test.dart</code>.",
"FAÇA: complete o A* (vizinhos nas 4 direções, custo 1 por passo).",
"Monte a grade a partir das paredes no <code>onLoad</code> do jogo.",
"FAÇA: complete o <code>PerseguirBehavior</code> com os estados da tabela.",
"Coloque 3 gatos pelo mapa (objetos de nome gato) e faça o contato custar uma vida, reaproveitando a ideia do <code>MachucaCarameloBehavior</code>.",
],
arquivos=[("lib/ia/grade.dart", r"""import 'package:collection/collection.dart';

typedef Celula = (int, int); // (x, y)

/// Caminho de [inicio] até [fim], incluindo os dois. Vazio se não houver.
List<Celula> aEstrela(List<List<bool>> parede, Celula inicio, Celula fim) {
  int h(Celula c) => (c.$1 - fim.$1).abs() + (c.$2 - fim.$2).abs();
  final custo = <Celula, int>{inicio: 0};
  final veioDe = <Celula, Celula>{};
  final aberta = HeapPriorityQueue<(int, Celula)>((a, b) => a.$1.compareTo(b.$1))
    ..add((h(inicio), inicio));

  while (aberta.isNotEmpty) {
    final (_, atual) = aberta.removeFirst();
    if (atual == fim) {
      // FAÇA: reconstrua o caminho voltando por veioDe
    }
    for (final (dx, dy) in const [(1, 0), (-1, 0), (0, 1), (0, -1)]) {
      // FAÇA: ignore fora da grade e paredes; se o novo custo for menor, atualize e enfileire
    }
  }
  return [];
}
"""), ("test/a_estrela_test.dart", r"""import 'package:caramelo_bairro/ia/grade.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('contorna a parede', () {
    // . . . .
    // . # # .
    // . . . .
    final p = [
      [false, false, false, false],
      [false, true, true, false],
      [false, false, false, false],
    ];
    final c = aEstrela(p, (0, 1), (3, 1));
    expect(c.first, (0, 1));
    expect(c.last, (3, 1));
    expect(c.length, 6);          // 5 passos: sobe ou desce, anda 3, volta
    expect(c.any((x) => p[x.$2][x.$1]), isFalse);
  });
}
"""), ("lib/ia/perseguir.dart", r"""import 'package:flame/components.dart';
import 'package:flame_behaviors/flame_behaviors.dart';

import '../bairro_game.dart';
import 'grade.dart';

enum EstadoGato { patrulha, alerta, persegue, volta }

class PerseguirBehavior extends Behavior<PositionedEntity>
    with HasGameReference<BairroGame> {
  PerseguirBehavior({this.velocidade = 45});
  final double velocidade;

  EstadoGato estado = EstadoGato.patrulha;
  Vector2? _origem;
  List<Celula> _caminho = [];
  double _relogio = 0;

  Celula _celula(Vector2 p) => ((p.x / 16).floor(), (p.y / 16).floor());
  Vector2 _centro(Celula c) => Vector2(c.$1 * 16 + 8, c.$2 * 16 + 8);

  @override
  void update(double dt) {
    _origem ??= parent.position.clone();
    final dist = parent.position.distanceTo(game.caramelo.position);
    _relogio += dt;
    switch (estado) {
      case EstadoGato.patrulha:
        // FAÇA: se dist < 80 -> alerta (zere o relógio)
        break;
      case EstadoGato.alerta:
        // FAÇA: depois de 0,4 s -> persegue
        break;
      case EstadoGato.persegue:
        // FAÇA: a cada 0,5 s recalcule _caminho até o caramelo; ande; se dist > 140 -> volta
        break;
      case EstadoGato.volta:
        // FAÇA: caminho até _origem; ao chegar -> patrulha
        break;
    }
  }

  void _andar(double dt) {
    if (_caminho.length < 2) return;
    final alvo = _centro(_caminho[1]);
    final passo = alvo - parent.position;
    if (passo.length < 1) {
      _caminho.removeAt(0);
      return;
    }
    parent.position.addScaled(passo.normalized(), velocidade * dt);
  }
}
""")],
gabarito=[("lib/ia/grade.dart (trechos)", r"""    if (atual == fim) {
      final caminho = [atual];
      var c = atual;
      while (veioDe.containsKey(c)) {
        c = veioDe[c]!;
        caminho.add(c);
      }
      return caminho.reversed.toList();
    }
    for (final (dx, dy) in const [(1, 0), (-1, 0), (0, 1), (0, -1)]) {
      final viz = (atual.$1 + dx, atual.$2 + dy);
      if (viz.$2 < 0 || viz.$2 >= parede.length) continue;
      if (viz.$1 < 0 || viz.$1 >= parede[0].length) continue;
      if (parede[viz.$2][viz.$1]) continue;
      final novo = custo[atual]! + 1;
      if (novo < (custo[viz] ?? 1 << 30)) {
        custo[viz] = novo;
        veioDe[viz] = atual;
        aberta.add((novo + h(viz), viz));
      }
    }"""), ("lib/ia/perseguir.dart (estados)", r"""      case EstadoGato.patrulha:
        if (dist < 80) { estado = EstadoGato.alerta; _relogio = 0; }
        break;
      case EstadoGato.alerta:
        if (_relogio > 0.4) { estado = EstadoGato.persegue; _relogio = 1; }
        break;
      case EstadoGato.persegue:
        if (_relogio > 0.5) {
          _relogio = 0;
          _caminho = aEstrela(game.grade, _celula(parent.position), _celula(game.caramelo.position));
        }
        _andar(dt);
        if (dist > 140) { estado = EstadoGato.volta; _caminho = []; _relogio = 1; }
        break;
      case EstadoGato.volta:
        if (_caminho.isEmpty || _relogio > 1) {
          _relogio = 0;
          _caminho = aEstrela(game.grade, _celula(parent.position), _celula(_origem!));
        }
        _andar(dt);
        if (parent.position.distanceTo(_origem!) < 4) estado = EstadoGato.patrulha;
        break;
// A PatrulhaBehavior do núcleo só deve andar quando estado == patrulha:
// no Gato, troque a ordem ou crie a patrulha dentro deste comportamento."""), ("bairro_game.dart (grade)", r"""  late List<List<bool>> grade;

  void montarGrade(TiledComponent mapa, List<Parede> paredes) {
    final w = mapa.tileMap.map.width, h = mapa.tileMap.map.height;
    grade = List.generate(h, (_) => List.filled(w, false));
    for (final p in paredes) {
      for (var y = (p.y / 16).floor(); y < ((p.y + p.height) / 16).ceil(); y++) {
        for (var x = (p.x / 16).floor(); x < ((p.x + p.width) / 16).ceil(); x++) {
          if (y >= 0 && y < h && x >= 0 && x < w) grade[y][x] = true;
        }
      }
    }
  }""")],
pronto=["O teste do A* passa e o caminho nunca cruza parede", "O gato patrulha, para com um aviso e depois persegue", "Ele contorna casas em vez de travar na parede", "Fugindo para longe, o gato desiste e volta para casa"],
quiz=[
("No A*, qual célula é explorada primeiro?", ["A mais antiga da fila", "A de menor custo até aqui + estimativa até o alvo", "A mais perto do início"], 1,
 "É essa soma, f = g + h, que guia o A* direto ao alvo."),
("Por que recalcular o caminho só a cada 0,5 s?", ["O A* não funciona a cada quadro", "Economiza dezenas de buscas por segundo e ainda parece esperto", "Para o gato ficar lento"], 1,
 "O caramelo não muda tanto de lugar em meio segundo."),
("Qual heurística serve para movimento em 4 direções numa grade?", ["Distância de Manhattan", "Distância ao quadrado", "Sempre zero"], 0,
 "|dx| + |dy| nunca superestima o custo real em 4 direções."),
]
)

aula(
id=19, parte=5, titulo="Diálogos, inventário e missão",
resumo="Conversas com escolhas escritas em Yarn e executadas pelo pacote jenny, inventário no cubit salvo em JSON e uma missão completa.",
usa=["Aulas 6, 7, 15 e 17", "Oficina Flutter 2 · diálogos e inventário"],
teoria=r"""
<p>Diálogo escrito dentro do código Dart fica difícil de revisar e traduzir. Jogos profissionais separam o <b>texto</b> da <b>lógica</b>. O formato Yarn é usado em muitos jogos independentes, e o pacote <code>jenny</code>, da equipe da Flame, executa arquivos Yarn.</p>
<pre data-lang="text">title: DonaMaria
---
Dona Maria: Caramelo! Você viu minha chave?
-> Vou procurar!
    Dona Maria: Acho que caiu perto da praça.
    &lt;&lt;set $missao = 1&gt;&gt;
-> Agora não.
    Dona Maria: Tudo bem, volte depois.
===</pre>
<h4>Como o jenny funciona</h4>
<ul>
<li><code>YarnProject</code> lê o texto Yarn.</li>
<li><code>DialogueRunner</code> executa um nó (<code>startDialogue('DonaMaria')</code>).</li>
<li>Uma <code>DialogueView</code> sua recebe cada fala (<code>onLineStart</code>) e cada escolha (<code>onChoiceStart</code>) e decide como mostrar. Aqui ela liga um overlay Flutter e espera o toque do jogador.</li>
</ul>
<h4>Inventário e missão no estado</h4>
<p>O inventário e o andamento da missão ficam no cubit do bairro, como as vidas na Aula 6. Para salvar, o estado vira um mapa JSON (<code>toJson</code>/<code>fromJson</code>) guardado como texto no <code>shared_preferences</code>.</p>
<p class="nota">A API do <code>jenny</code> evolui entre versões. Use o exemplo do pub.dev da versão instalada para conferir os nomes de métodos de <code>DialogueView</code> e de variáveis.</p>
""",
passos=[
"Instale: <code>flutter pub add jenny shared_preferences flutter_bloc flame_bloc</code>.",
"Escreva <code>assets/dialogos/bairro.yarn</code> com 2 vizinhos (Dona Maria e o seu Zé) e declare a pasta.",
"FAÇA: complete a <code>VisaoDialogo</code> (fala e escolhas num overlay).",
"Crie o <code>BairroCubit</code> com itens, missão e <code>toJson</code>/<code>fromJson</code>, salvando a cada mudança.",
"Encostar num vizinho e apertar espaço (ou o botão Falar) inicia o diálogo dele.",
"FAÇA: missão completa: Dona Maria pede a chave → a chave aparece na praça → devolver a chave dá um osso dourado.",
],
arquivos=[("lib/dialogo/visao_dialogo.dart", r"""import 'dart:async';

import 'package:flutter/foundation.dart';
import 'package:jenny/jenny.dart';

/// Ponte entre o jenny e o overlay Flutter 'dialogo'.
class VisaoDialogo extends DialogueView {
  VisaoDialogo({required this.abrir, required this.fechar});
  final VoidCallback abrir, fechar;

  final fala = ValueNotifier<String>('');
  final quem = ValueNotifier<String>('');
  final opcoes = ValueNotifier<List<String>>([]);
  Completer<int>? _resposta;

  /// O overlay chama: -1 = continuar, 0..n = escolha.
  void responder(int i) => _resposta?.complete(i);

  @override
  FutureOr<void> onDialogueStart() {
    abrir();
  }

  @override
  FutureOr<void> onDialogueFinish() {
    fechar();
  }

  @override
  FutureOr<bool> onLineStart(DialogueLine line) async {
    // FAÇA: preencha quem/fala, limpe opcoes e espere responder(-1)
    return true;
  }

  @override
  FutureOr<int?> onChoiceStart(DialogueChoice choice) async {
    // FAÇA: preencha opcoes com o texto das disponíveis e devolva o índice escolhido
    return 0;
  }
}
"""), ("lib/estado/bairro_cubit.dart", r"""import 'dart:convert';

import 'package:flutter_bloc/flutter_bloc.dart';
import 'package:shared_preferences/shared_preferences.dart';

class BairroEstado {
  const BairroEstado({this.itens = const [], this.missao = 0});
  final List<String> itens;   // 'chave', 'osso_dourado'
  final int missao;           // 0 nada, 1 aceitou, 2 achou a chave, 3 concluída

  Map<String, dynamic> toJson() => {'itens': itens, 'missao': missao};
  factory BairroEstado.fromJson(Map<String, dynamic> j) => BairroEstado(
        itens: List<String>.from(j['itens'] ?? const []),
        missao: j['missao'] ?? 0,
      );
}

class BairroCubit extends Cubit<BairroEstado> {
  BairroCubit() : super(const BairroEstado());

  // FAÇA: carregar(), _salvar(), pegar(item), entregar(item), avancarMissao(n)
}
""")],
gabarito=[("visao_dialogo.dart (métodos)", r"""  @override
  FutureOr<bool> onLineStart(DialogueLine line) async {
    quem.value = line.character?.name ?? '';
    fala.value = line.text;
    opcoes.value = [];
    _resposta = Completer<int>();
    await _resposta!.future;
    return true;
  }

  @override
  FutureOr<int?> onChoiceStart(DialogueChoice choice) async {
    final disponiveis = [
      for (var i = 0; i < choice.options.length; i++)
        if (choice.options[i].isAvailable) i
    ];
    opcoes.value = [for (final i in disponiveis) choice.options[i].text];
    _resposta = Completer<int>();
    final escolhida = await _resposta!.future;
    return disponiveis[escolhida];
  }"""), ("bairro_cubit.dart", r"""  static const _chave = 'bairro.estado';

  Future<void> carregar() async {
    final p = await SharedPreferences.getInstance();
    final t = p.getString(_chave);
    if (t != null) emit(BairroEstado.fromJson(jsonDecode(t)));
  }

  Future<void> _salvar() async {
    final p = await SharedPreferences.getInstance();
    await p.setString(_chave, jsonEncode(state.toJson()));
  }

  void pegar(String item) {
    emit(BairroEstado(itens: [...state.itens, item], missao: state.missao));
    _salvar();
  }

  void entregar(String item) {
    emit(BairroEstado(itens: [...state.itens]..remove(item), missao: state.missao));
    _salvar();
  }

  void avancarMissao(int n) {
    if (n <= state.missao) return;
    emit(BairroEstado(itens: state.itens, missao: n));
    _salvar();
  }"""), ("Iniciar um diálogo (no jogo)", r"""late final YarnProject yarn;
late final VisaoDialogo visao;

// onLoad
yarn = YarnProject()..parse(await rootBundle.loadString('assets/dialogos/bairro.yarn'));
visao = VisaoDialogo(
  abrir: () { pauseEngine(); overlays.add('dialogo'); },
  fechar: () { overlays.remove('dialogo'); resumeEngine(); },
);

Future<void> conversar(String no) async {
  // passe o andamento da missão para o Yarn antes de começar
  yarn.variables.setVariable(r'$missao', cubit.state.missao);
  await DialogueRunner(yarnProject: yarn, dialogueViews: [visao]).startDialogue(no);
  final m = yarn.variables.getNumericValue(r'$missao').toInt();
  cubit.avancarMissao(m);          // o Yarn pode ter mudado a missão
}
// Confira os nomes de setVariable/getNumericValue na versão do jenny instalada.""")],
pronto=["Os diálogos vêm do arquivo .yarn, não do código Dart", "Escolhas mudam o que o vizinho responde", "A missão da chave funciona do pedido à recompensa", "Fechar e abrir o jogo mantém inventário e missão"],
quiz=[
("Por que escrever os diálogos em Yarn e não em Dart?", ["Fica mais rápido", "Separa o texto da lógica: dá para revisar e traduzir sem mexer no código", "O Dart não aceita acentos"], 1,
 "Roteiristas e tradutores trabalham no arquivo de texto sem tocar no jogo."),
("Na VisaoDialogo, como o jogo espera o jogador tocar para continuar?", ["Com um Timer de 2 s", "Com um Completer que o overlay completa", "Com sleep()"], 1,
 "O onLineStart espera o Future do Completer, que o overlay completa no toque."),
("Como o inventário sobrevive a fechar o app?", ["Fica no componente do caramelo", "O estado vira JSON e é salvo no shared_preferences", "O Flutter guarda sozinho"], 1,
 "toJson transforma o estado em texto, e fromJson o reconstrói ao abrir."),
]
)

# ---------------------------------------------------------------- PARTE 6 · ROGUELIKE
aula(
id=20, parte=6, titulo="Masmorra gerada com semente",
resumo="Salas montadas por um algoritmo a cada partida, sempre com caminho até o chefe, e reproduzíveis a partir de uma semente.",
usa=["Aulas 16, 17 e 18", "Oficina Flutter 2 · geração procedural"],
teoria=r"""
<p>O terceiro jogo, <b>Caramelo na Masmorra</b>, é um roguelike curto: cada partida tem salas diferentes, a morte recomeça tudo e o jogador fica mais forte a cada tentativa. A visão é top-down, então o movimento e as paredes vêm direto da Parte 5.</p>
<h4>Aleatório, mas reproduzível</h4>
<p><code>Random(semente)</code> gera sempre a mesma sequência para a mesma semente. Isso permite: repetir uma masmorra para achar um bug, testar a geração e criar um <b>desafio diário</b> em que todos jogam a mesma masmorra (Aula 23).</p>
<h4>Algoritmo: passeio aleatório numa grade de salas</h4>
<ol>
<li>Comece na sala (0, 0) de uma grade imaginária.</li>
<li>Escolha um vizinho aleatório (cima, baixo, esquerda, direita) e ande até ele. Se for novo, vira sala.</li>
<li>Repita até ter N salas. Salas vizinhas na grade ganham porta entre si.</li>
<li>A sala <b>mais distante</b> do início, medida por BFS, vira a sala do chefe.</li>
</ol>
<p>Cada sala é desenhada a partir de um <b>molde</b> de texto: <code>#</code> parede, <code>.</code> chão, <code>g</code> inimigo. Os moldes são feitos à mão; o algoritmo só os sorteia e conecta. É assim que muitos roguelikes misturam controle e variedade.</p>
<p class="nota">Separe a geração (uma função pura que devolve dados) da montagem (que cria componentes). A geração fica testável sem abrir o jogo.</p>
""",
passos=[
"Crie <code>caramelo_masmorra</code> ligado ao <code>core_game</code> e copie o caramelo top-down e a <code>Parede</code> da Parte 5.",
"Crie <code>lib/geracao/masmorra.dart</code>.",
"FAÇA: complete o passeio aleatório e a escolha da sala do chefe por BFS.",
"Escreva o teste: mesma semente, mesma masmorra; sementes diferentes, masmorras diferentes; o chefe nunca é a sala inicial.",
"Monte as salas no world (11×9 blocos cada) a partir dos moldes, com portas onde há vizinho.",
"Mostre a semente no canto da tela.",
],
arquivos=[("lib/geracao/masmorra.dart", r"""import 'dart:collection';
import 'dart:math';

typedef Pos = (int, int);

class Masmorra {
  Masmorra(this.salas, this.chefe, this.moldes);
  final Set<Pos> salas;
  final Pos chefe;
  final Map<Pos, int> moldes;  // qual molde cada sala usa

  bool temPorta(Pos a, Pos b) => salas.contains(a) && salas.contains(b);
}

const _dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)];

Masmorra gerarMasmorra(int semente, {int total = 9, int nMoldes = 4}) {
  final rnd = Random(semente);
  final salas = <Pos>{(0, 0)};
  var atual = (0, 0);
  // FAÇA: passeio aleatório até salas.length == total

  // FAÇA: BFS a partir de (0, 0) para achar a sala mais distante (chefe)
  const chefe = (0, 0);

  final moldes = {for (final s in salas) s: rnd.nextInt(nMoldes)};
  return Masmorra(salas, chefe, moldes);
}
"""), ("lib/geracao/moldes.dart", r"""const moldes = [
  [
    '###########',
    '#.........#',
    '#..g...g..#',
    '#.........#',
    '#....#....#',
    '#.........#',
    '#..g...g..#',
    '#.........#',
    '###########',
  ],
  // FAÇA: mais 3 moldes (corredor, pilares, arena)
];
// As portas são abertas na montagem: o meio de cada lado vira '.' se houver vizinho.
""")],
gabarito=[("lib/geracao/masmorra.dart (trechos)", r"""  while (salas.length < total) {
    final (dx, dy) = _dirs[rnd.nextInt(4)];
    atual = (atual.$1 + dx, atual.$2 + dy);
    salas.add(atual);
  }

  final dist = <Pos, int>{(0, 0): 0};
  final fila = Queue<Pos>()..add((0, 0));
  var chefe = (0, 0);
  while (fila.isNotEmpty) {
    final s = fila.removeFirst();
    if (dist[s]! > dist[chefe]!) chefe = s;
    for (final (dx, dy) in _dirs) {
      final v = (s.$1 + dx, s.$2 + dy);
      if (salas.contains(v) && !dist.containsKey(v)) {
        dist[v] = dist[s]! + 1;
        fila.add(v);
      }
    }
  }"""), ("test/masmorra_test.dart", r"""void main() {
  test('mesma semente, mesma masmorra', () {
    final a = gerarMasmorra(42), b = gerarMasmorra(42);
    expect(a.salas, b.salas);
    expect(a.chefe, b.chefe);
  });

  test('chefe longe do início e total certo', () {
    for (var s = 0; s < 50; s++) {
      final m = gerarMasmorra(s);
      expect(m.salas.length, 9);
      expect(m.chefe, isNot((0, 0)));
    }
  });
}"""), ("Montagem de uma sala", r"""void montarSala(Masmorra m, Pos s) {
  final origem = Vector2(s.$1 * 11 * 16.0, s.$2 * 9 * 16.0);
  final linhas = [...moldes[m.moldes[s]!]].map((l) => l.split('')).toList();
  if (m.temPorta(s, (s.$1, s.$2 - 1))) linhas[0][5] = '.';
  if (m.temPorta(s, (s.$1, s.$2 + 1))) linhas[8][5] = '.';
  if (m.temPorta(s, (s.$1 - 1, s.$2))) linhas[4][0] = '.';
  if (m.temPorta(s, (s.$1 + 1, s.$2))) linhas[4][10] = '.';
  for (var y = 0; y < 9; y++) {
    for (var x = 0; x < 11; x++) {
      final p = origem + Vector2(x * 16.0, y * 16.0);
      switch (linhas[y][x]) {
        case '#': world.add(Parede(position: p, size: Vector2.all(16)));
        case 'g': if (s != (0, 0)) world.add(Gato(position: p + Vector2.all(8)));
      }
    }
  }
}""")],
pronto=["Cada semente gera uma masmorra diferente e a mesma semente repete", "Sempre há caminho do início até o chefe", "Os testes da geração passam sem abrir o jogo", "A semente aparece na tela"],
quiz=[
("Para que serve a semente do Random?", ["Deixar o jogo mais aleatório", "Reproduzir exatamente a mesma sequência de sorteios", "Acelerar a geração"], 1,
 "Mesma semente, mesma masmorra: bom para testes, bugs e desafio diário."),
("Como o algoritmo escolhe a sala do chefe?", ["Sorteia", "A mais distante do início, medida por BFS", "Sempre a última criada"], 1,
 "A BFS mede quantas portas separam cada sala do início."),
("Por que gerar dados primeiro e montar componentes depois?", ["Para testar a geração sem abrir o jogo", "Porque a Flame exige", "Para usar menos memória"], 0,
 "A função pura recebe uma semente e devolve dados, fáceis de verificar em teste."),
]
)

aula(
id=21, parte=6, titulo="Hordas, tiros e reaproveitamento",
resumo="Ondas de inimigos, tiro automático no mais próximo, pool de objetos e colisão por quadtree para manter 60 FPS com centenas de coisas na tela.",
usa=["Aulas 12 e 20"],
teoria=r"""
<p>Roguelikes de ação têm muitos objetos ao mesmo tempo: dezenas de inimigos e centenas de tiros. Criar e destruir cada um custa memória e tempo, e o coletor de lixo causa engasgos.</p>
<h4>Pool de objetos</h4>
<p>Em vez de destruir o tiro que acertou, você o <b>guarda</b> numa lista de livres. Para o próximo tiro, pega um da lista; só cria um novo se a lista estiver vazia.</p>
<pre data-lang="dart">class Pool&lt;T extends Component&gt; {
  Pool(this.criar);
  final T Function() criar;
  final _livres = &lt;T&gt;[];

  T pegar() =&gt; _livres.isNotEmpty ? _livres.removeLast() : criar();
  void devolver(T c) { c.removeFromParent(); _livres.add(c); }
}</pre>
<p>Cuidado: o <code>onLoad</code> roda uma vez só. O que precisa ser zerado a cada uso (posição, direção, tempo de vida) vai num método <code>reiniciar</code> chamado ao pegar do pool.</p>
<h4>Colisão por quadtree</h4>
<p>A detecção padrão compara objetos que se sobrepõem num eixo. Com centenas espalhados por uma masmorra grande, a <b>quadtree</b> divide o espaço em quadrantes e só compara quem está perto: troque <code>HasCollisionDetection</code> por <code>HasQuadTreeCollisionDetection</code> e chame <code>initializeCollisionDetection</code> com o tamanho do mundo.</p>
<h4>Ondas</h4>
<p>Um componente <code>Ondas</code> conta o tempo e solta inimigos nas bordas da sala em quantidade crescente: onda n tem 4 + 2n inimigos. A dificuldade vira uma fórmula fácil de ajustar.</p>
<p class="nota">Meça antes e depois, como na Aula 12. A meta é 60 FPS com 300 tiros e 80 inimigos num celular simples.</p>
""",
passos=[
"Crie <code>lib/combate/tiro.dart</code>, <code>pool.dart</code> e <code>ondas.dart</code>.",
"FAÇA: complete o <code>Tiro</code> com <code>reiniciar</code> e devolução ao pool ao acertar, bater na parede ou passar de 1,2 s.",
"FAÇA: o caramelo atira sozinho a cada 0,35 s no inimigo mais próximo.",
"Inimigos ganham vida (3 acertos) e piscam ao levar tiro.",
"Troque para quadtree e meça o FPS com 80 inimigos, com e sem pool.",
"Anote a tabela antes/depois no README.",
],
arquivos=[("lib/combate/tiro.dart", r"""import 'package:flame/collisions.dart';
import 'package:flame/components.dart';

import '../masmorra_game.dart';

class Tiro extends SpriteComponent
    with HasGameReference<MasmorraGame>, CollisionCallbacks {
  Tiro() : super(size: Vector2.all(8), anchor: Anchor.center);

  final direcao = Vector2.zero();
  double _vida = 0;
  static const velocidade = 220.0;

  @override
  Future<void> onLoad() async {
    sprite = await game.loadSprite('tiro.png');
    add(CircleHitbox());
  }

  void reiniciar(Vector2 origem, Vector2 dir) {
    // FAÇA: posição, direção normalizada e vida zerada
  }

  @override
  void update(double dt) {
    super.update(dt);
    // FAÇA: ande; depois de 1,2 s, devolva ao pool (game.tiros.devolver(this))
  }

  @override
  void onCollisionStart(Set<Vector2> pontos, PositionComponent other) {
    super.onCollisionStart(pontos, other);
    // FAÇA: em Parede ou inimigo: dano no inimigo (se for) e devolva ao pool
  }
}
"""), ("lib/masmorra_game.dart (trecho)", r"""class MasmorraGame extends FlameGame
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
""")],
gabarito=[("lib/combate/tiro.dart (métodos)", r"""  void reiniciar(Vector2 origem, Vector2 dir) {
    position.setFrom(origem);
    direcao..setFrom(dir)..normalize();
    _vida = 0;
  }

  @override
  void update(double dt) {
    super.update(dt);
    position.addScaled(direcao, velocidade * dt);
    _vida += dt;
    if (_vida > 1.2) game.tiros.devolver(this);
  }

  @override
  void onCollisionStart(Set<Vector2> pontos, PositionComponent other) {
    super.onCollisionStart(pontos, other);
    if (other is Inimigo) other.levarTiro();
    if (other is Parede || other is Inimigo) game.tiros.devolver(this);
  }"""), ("Tiro automático no caramelo", r"""double _recarga = 0;

// no update do caramelo
_recarga -= dt;
if (_recarga <= 0) {
  final alvo = game.world.children.query<Inimigo>().fold<Inimigo?>(null, (melhor, i) =>
      melhor == null || i.position.distanceToSquared(position) <
          melhor.position.distanceToSquared(position) ? i : melhor);
  if (alvo != null && alvo.position.distanceTo(position) < 160) {
    game.atirar(position, alvo.position - position);
    _recarga = 0.35;
  }
}
// query<T>() precisa de world.children.register<Inimigo>() no onLoad do jogo,
// ou use world.children.whereType<Inimigo>() se forem poucos."""), ("lib/combate/ondas.dart", r"""class Ondas extends Component with HasGameReference<MasmorraGame> {
  int onda = 0;
  double _espera = 2;

  @override
  void update(double dt) {
    _espera -= dt;
    if (_espera > 0 || game.world.children.whereType<Inimigo>().isNotEmpty) return;
    onda++;
    for (var i = 0; i < 4 + 2 * onda; i++) {
      game.world.add(Inimigo(position: game.pontoNaBorda()));
    }
    _espera = 3;
  }
}""")],
pronto=["O caramelo atira sozinho no inimigo mais próximo", "Tiros acertados ou velhos voltam ao pool, sem criar objetos novos o tempo todo", "As ondas crescem e a contagem aparece na tela", "Você tem números de FPS antes e depois do pool e da quadtree"],
quiz=[
("Por que reaproveitar tiros num pool?", ["Para atirar mais longe", "Evitar criar e descartar objetos o tempo todo, o que causa engasgos", "Porque a Flame limita os componentes"], 1,
 "Menos objetos criados é menos trabalho para o coletor de lixo."),
("Um tiro reaproveitado aparece no lugar errado. O que faltou?", ["Chamar reiniciar ao pegar do pool", "Um novo onLoad", "Aumentar o pool"], 0,
 "O onLoad não roda de novo; o estado de cada uso precisa ser zerado."),
("Quando a quadtree ajuda mais?", ["Com poucos objetos juntos", "Com muitos objetos espalhados num mundo grande", "Só em jogos 3D"], 1,
 "Ela evita comparar objetos que estão longe uns dos outros."),
]
)

aula(
id=22, parte=6, titulo="Níveis e upgrades",
resumo="Experiência, subida de nível com a escolha de 1 entre 3 upgrades sorteados por peso, e atributos que mudam o jogo.",
usa=["Aulas 6, 7 e 21"],
teoria=r"""
<p>O coração de um roguelike moderno é a <b>escolha</b>: a cada nível, o jogador escolhe 1 entre 3 melhorias, e cada partida vira um personagem diferente.</p>
<h4>Atributos no estado</h4>
<p>Velocidade, dano, tempo de recarga, alcance e ímã (raio para atrair ossos) ficam num objeto <code>Atributos</code> dentro do cubit da partida. O caramelo e os tiros <b>leem</b> esses valores em vez de constantes. Um upgrade é só uma função que recebe atributos e devolve atributos novos.</p>
<pre data-lang="dart">class Upgrade {
  const Upgrade(this.nome, this.descricao, this.peso, this.aplicar);
  final String nome, descricao;
  final double peso;                       // raridade: maior sai mais
  final Atributos Function(Atributos) aplicar;
}</pre>
<h4>Sorteio com peso</h4>
<p>Some os pesos, sorteie um número entre 0 e o total e ande pela lista subtraindo os pesos até passar do número. Upgrades raros têm peso pequeno. Para 3 opções diferentes, retire o escolhido antes do próximo sorteio.</p>
<h4>Curva de experiência</h4>
<p>Cada osso dá 1 de experiência, e o nível n precisa de 5 + 3n. Ou seja: o primeiro nível vem rápido, e os seguintes pedem cada vez mais.</p>
<p class="nota">Ao subir de nível, pause o jogo e abra o overlay. O jogador decide com calma, e o sorteio usa o mesmo <code>Random(semente)</code> da masmorra: a partida inteira fica reproduzível.</p>
""",
passos=[
"Crie <code>lib/progresso/atributos.dart</code>, <code>upgrades.dart</code> e o <code>PartidaCubit</code>.",
"FAÇA: complete o <code>sortear</code> por peso, sem repetir.",
"Inimigos derrotados deixam um osso; o ímã puxa ossos dentro do raio.",
"FAÇA: ao subir de nível, pause e mostre o overlay com 3 cartas; tocar numa aplica o upgrade e retoma o jogo.",
"Faça o caramelo e os tiros lerem os atributos do cubit.",
"Escreva um teste: com a semente 7, o sorteio sempre devolve 3 upgrades diferentes.",
],
arquivos=[("lib/progresso/upgrades.dart", r"""import 'dart:math';

import 'atributos.dart';

class Upgrade {
  const Upgrade(this.nome, this.descricao, this.peso, this.aplicar);
  final String nome, descricao;
  final double peso;
  final Atributos Function(Atributos) aplicar;
}

final todosUpgrades = <Upgrade>[
  Upgrade('Patas ligeiras', '+15% de velocidade', 10, (a) => a.copyWith(velocidade: a.velocidade * 1.15)),
  Upgrade('Latido forte', '+1 de dano', 8, (a) => a.copyWith(dano: a.dano + 1)),
  Upgrade('Fôlego', '−15% no tempo entre tiros', 8, (a) => a.copyWith(recarga: a.recarga * 0.85)),
  Upgrade('Faro', '+40% no raio do ímã', 6, (a) => a.copyWith(ima: a.ima * 1.4)),
  Upgrade('Osso dourado', '+1 vida máxima', 3, (a) => a.copyWith(vidaMax: a.vidaMax + 1)),
];

List<Upgrade> sortear(List<Upgrade> todos, Random rnd, {int n = 3}) {
  final restantes = [...todos];
  final escolhidos = <Upgrade>[];
  // FAÇA: sorteio por peso, retirando o escolhido a cada rodada
  return escolhidos;
}
"""), ("lib/progresso/atributos.dart", r"""class Atributos {
  const Atributos({this.velocidade = 70, this.dano = 1, this.recarga = 0.35, this.ima = 24, this.vidaMax = 3});
  final double velocidade, recarga, ima;
  final int dano, vidaMax;

  Atributos copyWith({double? velocidade, int? dano, double? recarga, double? ima, int? vidaMax}) =>
      Atributos(
        velocidade: velocidade ?? this.velocidade,
        dano: dano ?? this.dano,
        recarga: recarga ?? this.recarga,
        ima: ima ?? this.ima,
        vidaMax: vidaMax ?? this.vidaMax,
      );
}
""")],
gabarito=[("sortear", r"""List<Upgrade> sortear(List<Upgrade> todos, Random rnd, {int n = 3}) {
  final restantes = [...todos];
  final escolhidos = <Upgrade>[];
  while (escolhidos.length < n && restantes.isNotEmpty) {
    final total = restantes.fold<double>(0, (s, u) => s + u.peso);
    var r = rnd.nextDouble() * total;
    var i = 0;
    while (i < restantes.length - 1 && r >= restantes[i].peso) {
      r -= restantes[i].peso;
      i++;
    }
    escolhidos.add(restantes.removeAt(i));
  }
  return escolhidos;
}"""), ("PartidaCubit (experiência)", r"""void ganharXp(int q) {
  var xp = state.xp + q, nivel = state.nivel;
  var subiu = false;
  while (xp >= 5 + 3 * nivel) {
    xp -= 5 + 3 * nivel;
    nivel++;
    subiu = true;
  }
  emit(state.copyWith(xp: xp, nivel: nivel,
      opcoes: subiu ? sortear(todosUpgrades, rnd) : null));
}

void escolher(Upgrade u) =>
    emit(state.copyWith(atributos: u.aplicar(state.atributos), opcoes: const []));

// No jogo: FlameBlocListenable com listenWhen (novo.opcoes.isNotEmpty)
//   -> pauseEngine(); overlays.add('upgrade');
// O overlay mostra 3 cartas; ao tocar: cubit.escolher(u); overlays.remove('upgrade'); resumeEngine();""")],
pronto=["Ossos dão experiência e a barra de nível aparece no Hud", "Subir de nível pausa e mostra 3 upgrades diferentes", "Os upgrades mudam de verdade a velocidade, o dano e os tiros", "O teste do sorteio passa"],
quiz=[
("Como fazer um upgrade sair menos vezes no sorteio?", ["Colocar no fim da lista", "Dar a ele um peso menor", "Sortear duas vezes"], 1,
 "A chance de cada um é o seu peso dividido pela soma dos pesos."),
("Por que o caramelo deve ler a velocidade do cubit em vez de uma constante?", ["Os upgrades mudam o valor durante a partida", "Constantes são lentas", "O cubit é obrigatório"], 0,
 "Com o valor no estado, aplicar um upgrade muda o jogo na hora."),
("Nível n precisa de 5 + 3n de experiência. Quanto pede o nível 4?", ["12", "17", "20"], 1,
 "5 + 3 × 4 = 17."),
]
)

aula(
id=23, parte=6, titulo="Meta-progressão e desafio diário",
resumo="Moedas que ficam entre partidas, uma loja de desbloqueios, o resumo da corrida e uma masmorra do dia igual para todos.",
usa=["Aulas 15, 20 e 22", "Oficina Flutter 2 · ranking com Supabase"],
teoria=r"""
<p>Num roguelike, a partida acaba e quase tudo se perde. O que faz o jogador voltar é a <b>meta-progressão</b>: algo que fica de uma partida para outra.</p>
<h4>Dois tipos de progresso</h4>
<table class="tab"><thead><tr><th></th><th>Da partida</th><th>Meta (permanente)</th></tr></thead><tbody>
<tr><td>Exemplos</td><td>Nível, upgrades, vida atual</td><td>Moedas, personagens liberados, vida inicial extra</td></tr>
<tr><td>Onde fica</td><td><code>PartidaCubit</code>, recriado a cada partida</td><td><code>MetaCubit</code>, salvo no aparelho</td></tr>
<tr><td>Quando zera</td><td>Ao morrer</td><td>Nunca (só se o jogador apagar)</td></tr>
</tbody></table>
<p>Desbloqueios devem abrir <b>opções</b>, não só aumentar números. Um caramelo de pelo preto com tiro triplo e menos vida muda o jeito de jogar; um "+5% de dano" quase ninguém sente.</p>
<h4>Desafio diário</h4>
<p>A semente do dia é a data como número: 26/11/2026 vira 20261126. Todo mundo que jogar hoje recebe a mesma masmorra e os mesmos sorteios. Com o ranking em Supabase da Oficina 2, a turma compete na mesma partida. Para ser justo, o desafio diário ignora os desbloqueios da meta.</p>
<pre data-lang="dart">int sementeDoDia([DateTime? d]) {
  final h = d ?? DateTime.now();
  return h.year * 10000 + h.month * 100 + h.day;
}</pre>
<p class="nota">A tela de resumo da corrida (tempo, onda alcançada, inimigos, moedas ganhas) é o momento de ensinar: mostre o que o jogador conquistou e o que ainda falta liberar.</p>
""",
passos=[
"Crie o <code>MetaCubit</code> com moedas e desbloqueios, salvo em JSON como na Aula 19.",
"Ao morrer, converta o desempenho em moedas (1 por onda + 1 a cada 10 inimigos) e mostre a tela de resumo.",
"FAÇA: uma tela de loja em Flutter com 3 desbloqueios: vida inicial +1, ímã maior desde o início, caramelo preto (tiro triplo, 2 vidas).",
"FAÇA: botão Desafio do dia no menu, usando <code>sementeDoDia()</code> e sem desbloqueios.",
"Opcional: envie o resultado do desafio para o ranking do Supabase da Oficina 2, com apelido.",
"Teste com 3 colegas no mesmo dia e compare as masmorras.",
],
arquivos=[("lib/progresso/meta_cubit.dart", r"""import 'dart:convert';

import 'package:flutter_bloc/flutter_bloc.dart';
import 'package:shared_preferences/shared_preferences.dart';

class MetaEstado {
  const MetaEstado({this.moedas = 0, this.liberados = const {}});
  final int moedas;
  final Set<String> liberados;   // 'vida_extra', 'ima', 'caramelo_preto'

  Map<String, dynamic> toJson() => {'moedas': moedas, 'liberados': liberados.toList()};
  factory MetaEstado.fromJson(Map<String, dynamic> j) =>
      MetaEstado(moedas: j['moedas'] ?? 0, liberados: Set<String>.from(j['liberados'] ?? const []));
}

class MetaCubit extends Cubit<MetaEstado> {
  MetaCubit() : super(const MetaEstado());

  static const precos = {'vida_extra': 30, 'ima': 20, 'caramelo_preto': 60};

  // FAÇA: carregar(), ganhar(moedas), bool comprar(item) e _salvar()
}
""")],
gabarito=[("meta_cubit.dart", r"""  static const _chave = 'masmorra.meta';

  Future<void> carregar() async {
    final t = (await SharedPreferences.getInstance()).getString(_chave);
    if (t != null) emit(MetaEstado.fromJson(jsonDecode(t)));
  }

  Future<void> _salvar() async =>
      (await SharedPreferences.getInstance()).setString(_chave, jsonEncode(state.toJson()));

  void ganhar(int m) {
    emit(MetaEstado(moedas: state.moedas + m, liberados: state.liberados));
    _salvar();
  }

  bool comprar(String item) {
    final preco = precos[item]!;
    if (state.liberados.contains(item) || state.moedas < preco) return false;
    emit(MetaEstado(moedas: state.moedas - preco, liberados: {...state.liberados, item}));
    _salvar();
    return true;
  }"""), ("Começar uma partida", r"""PartidaCubit novaPartida({required bool diario, required MetaEstado meta}) {
  final semente = diario ? sementeDoDia() : DateTime.now().millisecondsSinceEpoch;
  var atributos = const Atributos();
  if (!diario) {
    if (meta.liberados.contains('vida_extra')) atributos = atributos.copyWith(vidaMax: 4);
    if (meta.liberados.contains('ima')) atributos = atributos.copyWith(ima: 40);
  }
  return PartidaCubit(semente: semente, atributos: atributos);
}""")],
pronto=["Moedas e desbloqueios continuam depois de fechar o jogo", "A loja libera os 3 itens e o caramelo preto joga diferente", "O desafio do dia gera a mesma masmorra em aparelhos diferentes", "A tela de resumo mostra o que foi conquistado na partida"],
quiz=[
("O que deve zerar quando o caramelo morre?", ["As moedas da meta", "O nível e os upgrades da partida", "Os desbloqueios"], 1,
 "O progresso da partida zera; a meta-progressão fica."),
("Como todos os alunos recebem a mesma masmorra hoje?", ["Usando a data do dia como semente", "Baixando a masmorra de um servidor", "Desligando o Random"], 0,
 "Semente igual gera a mesma masmorra e os mesmos sorteios em qualquer aparelho."),
("Por que o desafio diário ignora os desbloqueios?", ["Para a disputa ser justa entre quem joga há muito e quem começou agora", "Por limitação técnica", "Para ficar mais fácil"], 0,
 "Todo mundo parte das mesmas condições."),
]
)

# ---------------------------------------------------------------- PARTE 7 · PROJETO FINAL
aula(
id=85, parte=19, titulo="Projeto final: os três jogos num só",
resumo="O bairro top-down vira o mapa central; portais levam às fases de plataforma e à masmorra roguelike, e o progresso volta para o bairro.",
usa=["Todas as aulas"],
teoria=r"""
<p>Você tem três jogos e um núcleo compartilhado. O projeto final junta os três numa campanha, num único app:</p>
<ul>
<li><b>O bairro (Parte 5) é o mapa central.</b> Vizinhos dão missões, a loja vende desbloqueios e há portais.</li>
<li><b>Portais de plataforma (Partes 1 a 4)</b> levam a fases feitas à mão. Cada fase concluída libera uma habilidade do caramelo (pulo duplo, corrida).</li>
<li><b>O portal da masmorra (Parte 6)</b> leva ao roguelike. As habilidades liberadas abrem salas especiais, e as moedas voltam para o bairro.</li>
</ul>
<h4>Arquitetura</h4>
<p>Cada modo continua sendo um <code>FlameGame</code> próprio. Quem os conecta é o Flutter: o bairro abre um modo com <code>Navigator.push</code> e espera o resultado; o modo termina com <code>Navigator.pop(context, resultado)</code>.</p>
<pre data-lang="dart">final r = await Navigator.push&lt;ResultadoFase&gt;(context,
    MaterialPageRoute(builder: (_) =&gt; TelaPlataforma(fase: 2)));
if (r != null &amp;&amp; r.venceu) campanha.concluirFase(2, r.ossos);</pre>
<p>Um <code>CampanhaCubit</code>, acima de tudo no app e salvo em JSON, guarda o progresso: fases concluídas, habilidades, moedas e missões. Os cubits de cada modo continuam cuidando só da partida atual.</p>
<h4>Escopo mínimo</h4>
<ul>
<li>bairro com 2 vizinhos, 1 missão e 3 portais, montado no Ateliê de Mapas;</li>
<li>2 fases de plataforma, cada uma liberando uma habilidade;</li>
<li>masmorra de 9 salas com chefe;</li>
<li>iluminação, sombras e brilho da Parte 7 nos três modos (arte em 48×48 é opcional);</li>
<li>um único save da campanha; testes passando; publicado na web e com APK.</li>
<li>opcional: portais para a arena do Caramelo Fighter (Parte 8), para a rua da Briga no Bairro (Parte 9), para os Túneis (Parte 10), para a pista do Caramelo Kart (Parte 11), para as batalhas da Lenda do Caramelo (Parte 12), para os combates das Cartas do Caramelo (Parte 13) uma estrada até o Sítio do Caramelo (Parte 14), cuja colheita vira suprimento para as outras fases, e minijogos no bairro: defender o quintal (Parte 15), o fliperama com o Caramelo no Espaço (Parte 16), o quebra-cabeça na banca de jornal (Parte 17) e o tabuleiro de táticas na praça (Parte 18), com o resultado voltando como moedas e habilidades.</li>
</ul>
<h4>Teste com jogadores (playtest)</h4>
<ol>
<li>Entregue o celular e diga só "jogue". Não explique nada.</li>
<li>Observe calado e anote onde a pessoa travou, morreu ou se perdeu.</li>
<li>No fim, pergunte: o que foi mais divertido, o que irritou, o que você mudaria.</li>
<li>Corrija os 3 problemas que mais apareceram e teste de novo.</li>
</ol>
<p class="nota">Um jogo pequeno e terminado vale mais que um grande pela metade. Se o tempo apertar, corte fases, nunca o acabamento.</p>
""",
passos=[
"Crie o app <code>caramelo_aventura</code> que depende do <code>core_game</code> e dos três jogos (transforme cada um em pacote ou mova as pastas <code>lib/</code> para <code>lib/modos/</code>).",
"FAÇA: o <code>CampanhaCubit</code> com fases concluídas, habilidades, moedas e missão, salvo em JSON.",
"No bairro, objetos de nome portal_plataforma_1, portal_plataforma_2 e portal_masmorra abrem cada modo pelo Navigator e recebem o resultado.",
"FAÇA: a habilidade pulo duplo, liberada pela fase 1, passa a valer na fase 2.",
"Faça o playtest com 3 pessoas e corrija os 3 principais problemas.",
"Publique na web, gere o APK e monte a página do jogo com controles e créditos.",
],
arquivos=[("lib/campanha/campanha_cubit.dart", r"""import 'dart:convert';

import 'package:flutter_bloc/flutter_bloc.dart';
import 'package:shared_preferences/shared_preferences.dart';

class Campanha {
  const Campanha({this.fases = const {}, this.habilidades = const {}, this.moedas = 0, this.missao = 0});
  final Set<int> fases;              // fases de plataforma concluídas
  final Set<String> habilidades;     // 'pulo_duplo', 'corrida'
  final int moedas;
  final int missao;

  Map<String, dynamic> toJson() => {
        'fases': fases.toList(), 'habilidades': habilidades.toList(),
        'moedas': moedas, 'missao': missao,
      };
  factory Campanha.fromJson(Map<String, dynamic> j) => Campanha(
        fases: Set<int>.from(j['fases'] ?? const []),
        habilidades: Set<String>.from(j['habilidades'] ?? const []),
        moedas: j['moedas'] ?? 0,
        missao: j['missao'] ?? 0,
      );
}

class CampanhaCubit extends Cubit<Campanha> {
  CampanhaCubit() : super(const Campanha());

  static const recompensas = {1: 'pulo_duplo', 2: 'corrida'};

  // FAÇA: carregar(), _salvar(), concluirFase(n, ossos), ganharMoedas(m)
}
"""), ("lib/modos/resultado.dart", r"""class ResultadoFase {
  const ResultadoFase({required this.venceu, this.ossos = 0, this.moedas = 0});
  final bool venceu;
  final int ossos;
  final int moedas;
}

// No PainelFim de cada modo:
// Navigator.pop(context, ResultadoFase(venceu: venceu, ossos: estado.ossos));
""")],
gabarito=[("campanha_cubit.dart", r"""  static const _chave = 'aventura.campanha';

  Future<void> carregar() async {
    final t = (await SharedPreferences.getInstance()).getString(_chave);
    if (t != null) emit(Campanha.fromJson(jsonDecode(t)));
  }

  Future<void> _salvar() async =>
      (await SharedPreferences.getInstance()).setString(_chave, jsonEncode(state.toJson()));

  void concluirFase(int n, int ossos) {
    final nova = recompensas[n];
    emit(Campanha(
      fases: {...state.fases, n},
      habilidades: {...state.habilidades, if (nova != null) nova},
      moedas: state.moedas + ossos,
      missao: state.missao,
    ));
    _salvar();
  }

  void ganharMoedas(int m) {
    emit(Campanha(fases: state.fases, habilidades: state.habilidades,
        moedas: state.moedas + m, missao: state.missao));
    _salvar();
  }"""), ("Pulo duplo no caramelo de plataforma", r"""// CarameloGame recebe as habilidades ao ser criado:
//   CarameloGame(cubit: ..., habilidades: campanha.state.habilidades)

int _pulosNoAr = 0;

// no update, depois do pulo normal:
if (noChao) _pulosNoAr = 0;
if (_desdePedido < tempoBuffer && !noChao && _desdeChao >= tempoCoyote &&
    game.habilidades.contains('pulo_duplo') && _pulosNoAr == 0) {
  velocidade.y = -forcaPulo * 0.85;
  _pulosNoAr = 1;
  _desdePedido = 1;
  poeira();
}""")],
pronto=["Do bairro dá para entrar e voltar das fases e da masmorra", "Concluir a fase 1 libera o pulo duplo, que funciona na fase 2", "Moedas da masmorra e ossos das fases aparecem no bairro", "Fechar e abrir o app mantém toda a campanha", "Playtest feito, link web público e APK funcionando"],
quiz=[
("Como o bairro recebe o resultado de uma fase de plataforma?", ["Lendo uma variável global", "await Navigator.push e Navigator.pop(context, resultado)", "Pelo hot reload"], 1,
 "A rota devolve um valor quando é fechada; o bairro espera esse valor."),
("Onde fica o progresso que vale para os três modos?", ["No cubit de cada partida", "No CampanhaCubit, salvo no aparelho", "No caramelo"], 1,
 "Cada modo cuida da partida atual; a campanha guarda o que é permanente."),
("O prazo apertou. O que cortar?", ["O acabamento e os testes", "Fases e conteúdo extra, mantendo o acabamento", "O save"], 1,
 "Menos conteúdo bem acabado vale mais que muito conteúdo pela metade."),
]
)
