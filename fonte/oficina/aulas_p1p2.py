# Conteúdo das Partes 1 e 2 da Oficina Flutter 3
# Cada aula: id, parte, titulo, resumo, usa (aulas/temas anteriores), teoria (HTML),
# passos (HTML), arquivos [(nome, codigo)], gabarito [(nome, codigo)], pronto [..], quiz [..]

AULAS = []

def aula(**k):
    AULAS.append(k)

# ---------------------------------------------------------------- PARTE 1
aula(
id=1, parte=1, titulo="Ambiente e primeiro projeto Flame",
resumo="Sair do simulador: criar um projeto Flutter de verdade, instalar a Flame e rodar o jogo na web e no Android.",
usa=["Oficina Flutter 2 · Parte 4 (Flame simplificado)"],
teoria=r"""
<p>Na Oficina Flutter 2 o código rodava num simulador dentro do navegador, com uma Flame simplificada. Agora o jogo roda no <b>Flutter de verdade</b>: o código é compilado, usa a Flame completa e pode virar um app na loja.</p>
<h4>O que muda</h4>
<ul>
<li><b>Ferramentas:</b> Flutter SDK, um editor (VS Code com as extensões Dart e Flutter) e o Chrome para testar na web. Para Android: Android Studio com um emulador, ou o celular com depuração USB.</li>
<li><b>Pacotes:</b> a Flame é um pacote do pub.dev. Você instala com <code>flutter pub add flame</code>, e o comando escreve a versão no <code>pubspec.yaml</code>.</li>
<li><b>Assets:</b> imagens ficam em <code>assets/images/</code> e precisam ser declaradas no <code>pubspec.yaml</code>. A Flame procura imagens nessa pasta por padrão.</li>
<li><b>Hot reload × hot restart:</b> o hot reload (<code>r</code>) troca o código sem reiniciar, mas o <code>onLoad</code> do jogo já rodou. Mudou algo que é montado no <code>onLoad</code>? Use o hot restart (<code>R</code>).</li>
</ul>
<h4>A menor estrutura de um jogo Flame</h4>
<p>Um jogo Flame é uma classe que estende <code>FlameGame</code>, colocada na tela por um <code>GameWidget</code>. O <code>FlameGame</code> já traz um <code>world</code> (onde ficam as coisas do jogo) e uma <code>camera</code> (que decide o que aparece na tela).</p>
<pre data-lang="dart">void main() {
  runApp(GameWidget(game: CarameloGame()));
}

class CarameloGame extends FlameGame {
  @override
  Future&lt;void&gt; onLoad() async {
    world.add(TextComponent(text: 'Olá, Flame!'));
  }
}</pre>
<h4>Estrutura de pastas do projeto da oficina</h4>
<pre data-lang="text">caramelo_corre/
├─ pubspec.yaml
├─ assets/images/      ← sprites do caramelo (os mesmos da Oficina 2)
├─ lib/
│  ├─ main.dart
│  ├─ caramelo_game.dart
│  └─ componentes/     ← um arquivo por componente
└─ test/</pre>
<p class="nota">O projeto inicial da oficina já vem com <code>lib/</code>, <code>assets/</code> e o <code>pubspec.yaml</code>. As pastas de plataforma (<code>web/</code>, <code>android/</code>) são geradas por você com <code>flutter create .</code>, que não apaga o que já existe.</p>
<p class="nota">Desde o Flutter 3.47, os widgets do Material (<code>Scaffold</code>, <code>ElevatedButton</code>, <code>MaterialApp</code>) saíram do SDK e viraram o pacote <code>material_ui</code>. Nas aulas que usam esses widgets, instale com <code>flutter pub add material_ui</code> e importe <code>package:material_ui/material_ui.dart</code>. O antigo <code>package:flutter/material.dart</code> ainda funciona, mas aparece como obsoleto no analisador.</p>
""",
passos=[
"Instale o Flutter SDK e confira com <code>flutter doctor</code>. Para esta aula bastam o Flutter e o Chrome.",
"Baixe o <b>projeto inicial</b> (botão no topo da página) e descompacte numa pasta chamada <code>caramelo_corre</code>.",
"Dentro da pasta, gere as plataformas: <code>flutter create --platforms=web,android .</code>",
"Rode <code>flutter pub get</code> e depois <code>flutter run -d chrome</code>.",
"FAÇA: mude a cor do céu e o texto do título em <code>caramelo_game.dart</code>. Teste com hot reload e depois com hot restart, e repare na diferença.",
],
arquivos=[("lib/caramelo_game.dart", r"""import 'package:flame/components.dart';
import 'package:flame/game.dart';
import 'package:flutter/widgets.dart';

class CarameloGame extends FlameGame {
  CarameloGame()
      : super(
          camera: CameraComponent.withFixedResolution(width: 320, height: 180),
        );

  @override
  Color backgroundColor() => const Color(0xFF8FD3F0); // FAÇA: troque a cor

  @override
  Future<void> onLoad() async {
    camera.viewfinder.anchor = Anchor.topLeft;

    world.add(RectangleComponent(
      position: Vector2(0, 160),
      size: Vector2(320, 20),
      paint: Paint()..color = const Color(0xFF6B8E3D),
    ));

    // FAÇA: troque o texto do título
    world.add(TextComponent(text: 'Caramelo Corre', position: Vector2(8, 8)));
  }
}
""")],
gabarito=[("lib/caramelo_game.dart (trecho)", r"""  @override
  Color backgroundColor() => const Color(0xFFFFC98B); // pôr do sol

  @override
  Future<void> onLoad() async {
    camera.viewfinder.anchor = Anchor.topLeft;
    // ...
    world.add(TextComponent(text: 'Caramelo Corre: a fuga', position: Vector2(8, 8)));
  }
// A cor do céu muda com hot reload, porque backgroundColor() é chamado a cada quadro.
// O texto só muda com hot restart (R), porque é criado dentro do onLoad.""")],
pronto=["O jogo abre no Chrome com o chão verde e o título", "Você sabe quando usar hot reload e quando usar hot restart", "As pastas web/ e android/ foram geradas pelo flutter create"],
quiz=[
("Você mudou o texto de um componente criado no onLoad e o hot reload não mostrou a mudança. Por quê?",
 ["O hot reload não funciona com Flame", "O onLoad já rodou; é preciso hot restart", "Faltou rodar flutter pub get"], 1,
 "O hot reload mantém o estado do jogo. Código que só roda no onLoad precisa de hot restart."),
("Onde a Flame procura as imagens por padrão?", ["lib/images/", "assets/images/", "web/assets/"], 1,
 "game.images.load('heroi.png') lê assets/images/heroi.png, que precisa estar declarado no pubspec.yaml."),
("O que o comando flutter create . faz numa pasta que já tem lib/ e pubspec.yaml?", ["Apaga tudo e recria", "Gera só o que falta, como web/ e android/", "Nada, dá erro"], 1,
 "Ele completa o projeto sem sobrescrever os seus arquivos."),
]
)

aula(
id=2, parte=1, titulo="Componentes e ciclo de vida",
resumo="Como a Flame monta, atualiza e remove componentes, e como criar seus próprios componentes em arquivos separados.",
usa=["Aula 1", "Oficina Flutter 2 · componentes e laço do jogo"],
teoria=r"""
<p>Tudo na Flame é um <b>componente</b> numa árvore: o jogo tem o <code>world</code> e a <code>camera</code>; o world tem plataformas, ossos e o caramelo; o caramelo pode ter um hitbox como filho. Cada componente passa pelo mesmo <b>ciclo de vida</b>.</p>
<table class="tab"><thead><tr><th>Método</th><th>Quando roda</th><th>Use para</th></tr></thead><tbody>
<tr><td><code>onLoad()</code></td><td>Uma vez, antes de entrar na árvore (pode ser <code>async</code>)</td><td>Carregar imagens, criar filhos</td></tr>
<tr><td><code>onMount()</code></td><td>Toda vez que entra na árvore</td><td>Ler o pai, registrar coisas</td></tr>
<tr><td><code>onGameResize(size)</code></td><td>Ao montar e quando a janela muda</td><td>Ajustar posições à tela</td></tr>
<tr><td><code>update(dt)</code></td><td>A cada quadro</td><td>Movimento e regras</td></tr>
<tr><td><code>render(canvas)</code></td><td>A cada quadro, depois do update</td><td>Desenho próprio</td></tr>
<tr><td><code>onRemove()</code></td><td>Ao sair da árvore</td><td>Limpar timers e listeners</td></tr>
</tbody></table>
<h4>Três regras práticas</h4>
<ul>
<li><b>Ordem de desenho:</b> filhos são desenhados por <code>priority</code> (maior fica na frente). Use para pôr o caramelo à frente do cenário.</li>
<li><b>Acesso ao jogo:</b> o mixin <code>HasGameReference&lt;CarameloGame&gt;</code> dá a propriedade <code>game</code> já com o tipo certo.</li>
<li><b>Mundo × tela:</b> o que vai em <code>world</code> se move com a câmera. Placar e botões vão em <code>camera.viewport</code>, que fica parado na tela.</li>
</ul>
<pre data-lang="dart">class Osso extends SpriteAnimationComponent with HasGameReference&lt;CarameloGame&gt; {
  Osso({required super.position}) : super(size: Vector2.all(16));

  double _tempo = 0;
  late final double _yBase = position.y;

  @override
  Future&lt;void&gt; onLoad() async {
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
}</pre>
<p class="nota">Esqueceu o <code>super.update(dt)</code>? A animação para e os filhos param de atualizar. É o erro mais comum ao sair do simulador.</p>
""",
passos=[
"Crie a pasta <code>lib/componentes/</code> com os arquivos <code>plataforma.dart</code> e <code>osso.dart</code>.",
"FAÇA: complete a classe <code>Plataforma</code> para desenhar um retângulo verde com um hitbox passivo.",
"FAÇA: complete o <code>Osso</code> para animar e flutuar.",
"No <code>onLoad</code> do jogo, troque o retângulo do chão por plataformas e adicione 3 ossos.",
"Coloque um <code>print</code> em cada método do ciclo de vida do Osso, rode e confira a ordem no console.",
],
arquivos=[("lib/componentes/plataforma.dart", r"""import 'package:flame/collisions.dart';
import 'package:flame/components.dart';
import 'package:material_ui/material_ui.dart';

class Plataforma extends RectangleComponent {
  Plataforma({required super.position, required super.size})
      : super(paint: Paint()..color = const Color(0xFF6B8E3D));

  @override
  Future<void> onLoad() async {
    // FAÇA: adicione um RectangleHitbox passivo
  }
}
"""), ("lib/componentes/osso.dart", r"""import 'dart:math';

import 'package:flame/components.dart';
import '../caramelo_game.dart';

class Osso extends SpriteAnimationComponent with HasGameReference<CarameloGame> {
  Osso({required super.position}) : super(size: Vector2.all(16));

  double _tempo = 0;
  late final double _yBase = position.y;

  @override
  Future<void> onLoad() async {
    // FAÇA: carregue osso.png com 6 quadros de 16×16
  }

  @override
  void update(double dt) {
    super.update(dt);
    // FAÇA: faça o osso subir e descer 2 pixels com sin()
  }
}
""")],
gabarito=[("lib/componentes/plataforma.dart", r"""  @override
  Future<void> onLoad() async {
    add(RectangleHitbox(collisionType: CollisionType.passive));
  }"""), ("lib/componentes/osso.dart", r"""  @override
  Future<void> onLoad() async {
    animation = await game.loadSpriteAnimation(
      'osso.png',
      SpriteAnimationData.sequenced(amount: 6, stepTime: 0.1, textureSize: Vector2.all(16)),
    );
    add(CircleHitbox(collisionType: CollisionType.passive));
  }

  @override
  void update(double dt) {
    super.update(dt);
    _tempo += dt;
    position.y = _yBase + sin(_tempo * 4) * 2;
  }"""), ("lib/caramelo_game.dart (onLoad)", r"""  @override
  Future<void> onLoad() async {
    camera.viewfinder.anchor = Anchor.topLeft;
    await world.addAll([
      Plataforma(position: Vector2(0, 160), size: Vector2(320, 20)),
      Plataforma(position: Vector2(120, 120), size: Vector2(64, 8)),
      Plataforma(position: Vector2(220, 90), size: Vector2(64, 8)),
      Osso(position: Vector2(144, 100)),
      Osso(position: Vector2(244, 70)),
      Osso(position: Vector2(40, 140)),
    ]);
  }""")],
pronto=["Três ossos animados flutuam sobre as plataformas", "O console mostra onLoad → onMount → onGameResize antes do primeiro update", "Cada componente está no seu próprio arquivo"],
quiz=[
("Qual método roda toda vez que o componente entra na árvore, inclusive ao ser readicionado?", ["onLoad", "onMount", "update"], 1,
 "O onLoad roda uma vez só; o onMount roda a cada entrada na árvore."),
("O placar deve ficar parado enquanto a câmera segue o caramelo. Onde ele vai?", ["world", "camera.viewport", "dentro do caramelo"], 1,
 "O viewport é a camada da tela; o world se move com a câmera."),
("A animação do osso parou depois que você sobrescreveu update(). O que faltou?", ["super.update(dt)", "render()", "priority"], 0,
 "É o super.update(dt) que avança a animação e atualiza os filhos."),
]
)

aula(
id=3, parte=1, titulo="Caramelo animado e controlado",
resumo="Animações por estado, teclado, gravidade e pouso nas plataformas: o caramelo vira personagem jogável.",
usa=["Aula 2", "Oficina Flutter 2 · sprites, teclado e máquina de estados"],
teoria=r"""
<p>O caramelo tem três estados visuais: <b>parado</b>, <b>correndo</b> e <b>pulando</b>. O <code>SpriteAnimationGroupComponent</code> guarda uma animação por estado; basta trocar <code>current</code>.</p>
<pre data-lang="dart">enum EstadoCaramelo { parado, correndo, pulando }

class Caramelo extends SpriteAnimationGroupComponent&lt;EstadoCaramelo&gt; { ... }

animations = { EstadoCaramelo.parado: sentado, EstadoCaramelo.correndo: andando, ... };
current = EstadoCaramelo.correndo;</pre>
<h4>Teclado na Flame</h4>
<p>O jogo recebe o mixin <code>HasKeyboardHandlerComponents</code>, e o componente que quer as teclas recebe <code>KeyboardHandler</code>. O método <code>onKeyEvent</code> traz o evento e o conjunto de teclas apertadas agora.</p>
<ul>
<li>Use <code>keysPressed</code> para o que é contínuo (andar).</li>
<li>Use <code>event is KeyDownEvent</code> para o que acontece uma vez (pular).</li>
</ul>
<h4>Física de plataforma, sem motor de física</h4>
<p>Para um jogo de plataforma, a física manual dá mais controle que o Forge2D. A cada quadro:</p>
<ol>
<li>velocidade horizontal = direção × velocidade máxima;</li>
<li>se pediu pulo e está no chão, velocidade vertical = −força do pulo;</li>
<li>a gravidade soma na velocidade vertical;</li>
<li>a posição anda <code>velocidade × dt</code>.</li>
</ol>
<p>A detecção de colisão da Flame roda <b>depois</b> dos <code>update</code>. Por isso o pouso é resolvido no <code>onCollision</code>: se o caramelo está caindo e os pés estão perto do topo da plataforma, ele é colocado em cima e <code>noChao</code> vira verdadeiro para o próximo quadro.</p>
<p class="nota">Com <code>anchor: Anchor.bottomCenter</code>, a posição do caramelo é a dos pés. Isso simplifica o pouso e faz o <code>flipHorizontally()</code> virar o sprite no lugar.</p>
""",
passos=[
"No jogo, adicione os mixins <code>HasCollisionDetection</code> e <code>HasKeyboardHandlerComponents</code>.",
"Crie <code>lib/componentes/caramelo.dart</code> com o código abaixo.",
"FAÇA: complete o <code>onKeyEvent</code> (setas ou A/D andam, espaço ou seta para cima pula).",
"FAÇA: complete o <code>onCollision</code> para pousar nas plataformas.",
"FAÇA: faça o caramelo pegar ossos com <code>onCollisionStart</code> e remover o osso.",
"Adicione o caramelo ao world em (40, 160) e guarde-o num campo <code>late Caramelo caramelo</code> do jogo.",
],
arquivos=[("lib/componentes/caramelo.dart", r"""import 'package:flame/collisions.dart';
import 'package:flame/components.dart';
import 'package:flutter/services.dart';

import '../caramelo_game.dart';
import 'osso.dart';
import 'plataforma.dart';

enum EstadoCaramelo { parado, correndo, pulando }

class Caramelo extends SpriteAnimationGroupComponent<EstadoCaramelo>
    with HasGameReference<CarameloGame>, KeyboardHandler, CollisionCallbacks {
  Caramelo({required super.position})
      : super(size: Vector2.all(16), anchor: Anchor.bottomCenter, priority: 10);

  static const gravidade = 600.0;
  static const velocidadeMax = 90.0;
  static const forcaPulo = 260.0;

  final velocidade = Vector2.zero();
  int direcao = 0;
  bool querPular = false;
  bool noChao = false;

  @override
  Future<void> onLoad() async {
    final quadro = Vector2.all(16);
    animations = {
      EstadoCaramelo.parado: await game.loadSpriteAnimation('caramelo_sentado.png',
          SpriteAnimationData.sequenced(amount: 2, stepTime: 0.4, textureSize: quadro)),
      EstadoCaramelo.correndo: await game.loadSpriteAnimation('heroi.png',
          SpriteAnimationData.sequenced(amount: 4, stepTime: 0.1, textureSize: quadro)),
      EstadoCaramelo.pulando: await game.loadSpriteAnimation('caramelo_pulo.png',
          SpriteAnimationData.sequenced(amount: 1, stepTime: 1, textureSize: quadro)),
    };
    current = EstadoCaramelo.parado;
    add(RectangleHitbox(position: Vector2(2, 2), size: Vector2(12, 14)));
  }

  @override
  bool onKeyEvent(KeyEvent event, Set<LogicalKeyboardKey> keysPressed) {
    // FAÇA: calcule direcao (-1, 0 ou 1) e marque querPular
    return true;
  }

  @override
  void update(double dt) {
    super.update(dt);
    velocidade.x = direcao * velocidadeMax;
    if (querPular && noChao) velocidade.y = -forcaPulo;
    querPular = false;
    velocidade.y = (velocidade.y + gravidade * dt).clamp(-forcaPulo, 400);

    current = !noChao
        ? EstadoCaramelo.pulando
        : (direcao == 0 ? EstadoCaramelo.parado : EstadoCaramelo.correndo);

    noChao = false; // o onCollision liga de novo se ainda estiver apoiado
    position += velocidade * dt;

    if ((direcao < 0 && scale.x > 0) || (direcao > 0 && scale.x < 0)) {
      flipHorizontally();
    }
  }

  @override
  void onCollision(Set<Vector2> pontos, PositionComponent other) {
    super.onCollision(pontos, other);
    // FAÇA: se other é Plataforma e o caramelo está caindo com os pés
    // a menos de 8 px do topo, coloque-o em cima e marque noChao
  }

  @override
  void onCollisionStart(Set<Vector2> pontos, PositionComponent other) {
    super.onCollisionStart(pontos, other);
    // FAÇA: se other é Osso, remova o osso
  }
}
""")],
gabarito=[("lib/componentes/caramelo.dart (métodos)", r"""  @override
  bool onKeyEvent(KeyEvent event, Set<LogicalKeyboardKey> keysPressed) {
    final esq = keysPressed.contains(LogicalKeyboardKey.arrowLeft) ||
        keysPressed.contains(LogicalKeyboardKey.keyA);
    final dir = keysPressed.contains(LogicalKeyboardKey.arrowRight) ||
        keysPressed.contains(LogicalKeyboardKey.keyD);
    direcao = (dir ? 1 : 0) - (esq ? 1 : 0);
    if (event is KeyDownEvent &&
        (event.logicalKey == LogicalKeyboardKey.space ||
            event.logicalKey == LogicalKeyboardKey.arrowUp)) {
      querPular = true;
    }
    return true;
  }

  @override
  void onCollision(Set<Vector2> pontos, PositionComponent other) {
    super.onCollision(pontos, other);
    if (other is Plataforma && velocidade.y >= 0) {
      final topo = other.position.y;
      if (position.y - topo < 8) {
        position.y = topo;
        velocidade.y = 0;
        noChao = true;
      }
    }
  }

  @override
  void onCollisionStart(Set<Vector2> pontos, PositionComponent other) {
    super.onCollisionStart(pontos, other);
    if (other is Osso) other.removeFromParent();
  }"""), ("lib/caramelo_game.dart (trecho)", r"""class CarameloGame extends FlameGame
    with HasCollisionDetection, HasKeyboardHandlerComponents {
  // ...
  late Caramelo caramelo;

  @override
  Future<void> onLoad() async {
    // ... plataformas e ossos
    caramelo = Caramelo(position: Vector2(40, 160));
    await world.add(caramelo);
  }
}""")],
pronto=["O caramelo anda, vira para os dois lados e pula", "Ele pousa nas plataformas e cai quando sai delas", "Os ossos somem quando ele encosta", "A animação muda entre sentado, correndo e pulando"],
quiz=[
("Para o pulo acontecer uma vez por toque na tecla, o que você testa?", ["keysPressed.contains(space)", "event is KeyDownEvent", "event is KeyUpEvent"], 1,
 "keysPressed continua verdadeiro enquanto a tecla está apertada; KeyDownEvent chega uma vez."),
("Por que o pouso é resolvido no onCollision e não no update?", ["Porque a colisão é calculada depois dos updates", "Porque update não pode mudar a posição", "Porque é mais rápido"], 0,
 "A Flame detecta as colisões depois de todos os update; o callback é onde a sobreposição já é conhecida."),
("Para que serve o hitbox passivo nas plataformas?", ["Elas não colidem com nada", "Não testam colisão entre si, só com hitboxes ativos", "Ficam invisíveis"], 1,
 "Passivos só são comparados com ativos. Com muitas plataformas, isso economiza muitas comparações."),
]
)

aula(
id=4, parte=1, titulo="Câmera, mundo e fase maior que a tela",
resumo="Resolução fixa, câmera que segue o caramelo, limites da fase, fundo fixo e placar preso na tela.",
usa=["Aula 3"],
teoria=r"""
<p>Desde a Aula 1 o jogo usa <code>CameraComponent.withFixedResolution(width: 320, height: 180)</code>. Isso quer dizer: o jogo sempre "pensa" em 320×180 pixels, e a Flame escala esse quadro para caber na janela, com faixas nas bordas se a proporção for outra. Para pixel art, é o que mantém os sprites de 16×16 nítidos e do mesmo tamanho em qualquer tela.</p>
<h4>As partes da câmera</h4>
<ul>
<li><b>viewfinder:</b> o "olho" da câmera dentro do world. Tem <code>position</code>, <code>zoom</code> e <code>anchor</code>.</li>
<li><b>viewport:</b> a janela na tela. Componentes adicionados nele não se movem com o world (placar, botões).</li>
<li><b>backdrop:</b> uma camada atrás do world, também presa na tela (céu, montanhas distantes).</li>
</ul>
<h4>Seguir e limitar</h4>
<pre data-lang="dart">camera.viewfinder.anchor = Anchor.center;
camera.follow(caramelo, maxSpeed: 200);           // persegue com velocidade máxima
camera.setBounds(Rectangle.fromLTRB(160, 90, larguraFase - 160, 90));</pre>
<p>Os limites são para a <b>posição do viewfinder</b>, não para a borda da tela. Com âncora no centro e tela de 320×180, o viewfinder vai de x = 160 até largura − 160, e o y fica travado em 90 se a fase tem 180 de altura.</p>
<p class="nota">Evite <code>zoom</code> quebrado com pixel art (1,5 ou 2,3): pixels ficam com larguras diferentes. Prefira zoom inteiro ou a resolução fixa.</p>
""",
passos=[
"Crie uma fase de 960 px de largura: chão em três pedaços com buracos e 6 plataformas no ar.",
"Mude a âncora do viewfinder para o centro e faça a câmera seguir o caramelo.",
"FAÇA: limite a câmera para não mostrar fora da fase.",
"FAÇA: coloque o céu (<code>ceu.png</code>) no <code>camera.backdrop</code>, esticado para 320×180.",
"FAÇA: se o caramelo cair abaixo de y = 220, volte-o para o início.",
"Mova o título para <code>camera.viewport</code> e confira que ele fica parado.",
],
arquivos=[("lib/caramelo_game.dart (onLoad)", r"""  static const larguraFase = 960.0;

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
""")],
gabarito=[("lib/caramelo_game.dart", r"""    camera.setBounds(Rectangle.fromLTRB(160, 90, larguraFase - 160, 90));

    camera.backdrop.add(SpriteComponent(
      sprite: await loadSprite('ceu.png'),
      size: Vector2(320, 180),
    ));
    // Rectangle vem de: import 'package:flame/geometry.dart';"""), ("lib/componentes/caramelo.dart (update)", r"""    if (position.y > 220) {      // caiu no buraco
      position.setValues(40, 160);
      velocidade.setZero();
    }""")],
pronto=["A câmera segue o caramelo e para nas bordas da fase", "O céu fica parado atrás e o título não se move", "Cair no buraco devolve o caramelo ao início", "A janela pode mudar de tamanho sem deformar os pixels"],
quiz=[
("Em que camada vai um fundo que não deve se mover com a câmera?", ["world", "camera.backdrop", "camera.viewfinder"], 1,
 "O backdrop fica atrás do world e preso à tela."),
("Tela de 320×180, âncora no centro, fase de 960 de largura. Qual o x máximo do viewfinder?", ["960", "800", "640"], 1,
 "960 − 160 = 800, para que a borda direita da tela coincida com o fim da fase."),
("Por que evitar zoom 1,5 em pixel art?", ["Fica lento", "Os pixels ficam com tamanhos diferentes", "A câmera para de seguir"], 1,
 "Escala quebrada faz alguns pixels do sprite ocuparem 1 pixel da tela e outros 2."),
]
)

# ---------------------------------------------------------------- PARTE 2
aula(
id=5, parte=2, titulo="Entidades e comportamentos",
resumo="Separar o que uma coisa é do que ela faz, com flame_behaviors, criando inimigos a partir de peças reutilizáveis.",
usa=["Aula 3", "Oficina Flutter 2 · inimigos com máquina de estados"],
teoria=r"""
<p>O <code>Caramelo</code> da Aula 3 já tem mais de 100 linhas fazendo tudo: entrada, física, animação e colisão. Num jogo real, cada inimigo novo copiaria metade disso. O pacote <code>flame_behaviors</code>, da Very Good Ventures, propõe outra organização:</p>
<ul>
<li>uma <b>entidade</b> (<code>Entity</code> ou <code>PositionedEntity</code>) é a coisa no jogo: o gato, o pombo;</li>
<li>um <b>comportamento</b> (<code>Behavior</code>) é um componente filho que faz uma coisa só: patrulhar, voar em onda, machucar ao encostar.</li>
</ul>
<p>Um inimigo novo vira uma lista de comportamentos que já existem.</p>
<pre data-lang="dart">class Gato extends PositionedEntity {
  Gato({required super.position}) : super(
    size: Vector2.all(16), anchor: Anchor.bottomCenter,
    behaviors: [
      PatrulhaBehavior(distancia: 48, velocidade: 30),
      PropagatingCollisionBehavior(RectangleHitbox()),
      MachucaCarameloBehavior(),
    ],
  );
}</pre>
<h4>Comportamento genérico ou específico</h4>
<p><code>Behavior&lt;PositionedEntity&gt;</code> serve para qualquer entidade com posição. <code>Behavior&lt;Gato&gt;</code> só pode ser adicionado ao gato. Dentro do comportamento, <code>parent</code> é a entidade.</p>
<h4>Colisão por comportamento</h4>
<p>O <code>PropagatingCollisionBehavior</code> recebe o hitbox e repassa as colisões. Um <code>CollisionBehavior&lt;Caramelo, Gato&gt;</code> só é chamado quando o gato colide com o caramelo, sem <code>if (other is ...)</code>.</p>
<p class="nota">Comportamentos pequenos também são fáceis de testar sozinhos, que é o tema da Aula 8.</p>
""",
passos=[
"Instale: <code>flutter pub add flame_behaviors</code>.",
"Crie <code>lib/comportamentos/patrulha.dart</code>, <code>onda.dart</code> e <code>machuca_caramelo.dart</code>.",
"FAÇA: complete a <code>PatrulhaBehavior</code> (anda até a distância, vira e volta).",
"FAÇA: crie a <code>OndaBehavior</code> para o pombo voar subindo e descendo.",
"No caramelo, crie o método <code>levarDano()</code>: um quique para cima, um empurrão para trás e 1 segundo sem levar dano.",
"Crie as entidades <code>Gato</code> e <code>Pombo</code> e coloque 2 gatos no chão e 2 pombos no ar.",
],
arquivos=[("lib/comportamentos/patrulha.dart", r"""import 'package:flame_behaviors/flame_behaviors.dart';

class PatrulhaBehavior extends Behavior<PositionedEntity> {
  PatrulhaBehavior({required this.distancia, required this.velocidade});

  final double distancia;
  final double velocidade;
  double? _inicioX;
  int _sentido = 1;

  @override
  void update(double dt) {
    _inicioX ??= parent.position.x;
    // FAÇA: ande no sentido atual; ao passar da distância, inverta e vire o sprite
  }
}
"""), ("lib/comportamentos/machuca_caramelo.dart", r"""import 'package:flame/components.dart';
import 'package:flame_behaviors/flame_behaviors.dart';

import '../componentes/caramelo.dart';

class MachucaCarameloBehavior extends CollisionBehavior<Caramelo, PositionedEntity> {
  @override
  void onCollisionStart(Set<Vector2> intersectionPoints, Caramelo other) {
    other.levarDano();
  }
}
"""), ("lib/entidades/gato.dart", r"""import 'package:flame/collisions.dart';
import 'package:flame/components.dart';
import 'package:flame_behaviors/flame_behaviors.dart';

import '../caramelo_game.dart';
import '../comportamentos/machuca_caramelo.dart';
import '../comportamentos/patrulha.dart';

class Gato extends PositionedEntity with HasGameReference<CarameloGame> {
  Gato({required super.position, double distancia = 48})
      : super(
          size: Vector2.all(16),
          anchor: Anchor.bottomCenter,
          behaviors: [
            PatrulhaBehavior(distancia: distancia, velocidade: 30),
            PropagatingCollisionBehavior(RectangleHitbox()),
            MachucaCarameloBehavior(),
          ],
        );

  @override
  Future<void> onLoad() async {
    await add(SpriteAnimationComponent(
      size: size,
      animation: await game.loadSpriteAnimation('gato.png',
          SpriteAnimationData.sequenced(amount: 2, stepTime: 0.3, textureSize: Vector2.all(16))),
    ));
  }
}
""")],
gabarito=[("lib/comportamentos/patrulha.dart (update)", r"""  @override
  void update(double dt) {
    _inicioX ??= parent.position.x;
    parent.position.x += _sentido * velocidade * dt;
    if ((parent.position.x - _inicioX!).abs() >= distancia) {
      _sentido = -_sentido;
      parent.flipHorizontally();
    }
  }"""), ("lib/comportamentos/onda.dart", r"""import 'dart:math';

import 'package:flame_behaviors/flame_behaviors.dart';

class OndaBehavior extends Behavior<PositionedEntity> {
  OndaBehavior({this.altura = 10, this.frequencia = 3});

  final double altura;
  final double frequencia;
  double? _yBase;
  double _t = 0;

  @override
  void update(double dt) {
    _yBase ??= parent.position.y;
    _t += dt;
    parent.position.y = _yBase! + sin(_t * frequencia) * altura;
  }
}
// Pombo = PatrulhaBehavior(distancia: 80, velocidade: 40) + OndaBehavior() + MachucaCarameloBehavior()"""),
("lib/componentes/caramelo.dart (dano)", r"""  double _invencivel = 0;

  void levarDano() {
    if (_invencivel > 0) return;
    _invencivel = 1.0;
    velocidade.y = -180;
    position.x -= 12 * scale.x.sign;   // empurra para trás de onde olha
  }

  // no update:
  if (_invencivel > 0) {
    _invencivel -= dt;
    opacity = (_invencivel * 10).floor().isEven ? 1 : 0.3;  // pisca
  } else {
    opacity = 1;
  }""")],
pronto=["Gatos patrulham o chão e pombos voam em onda", "Encostar num inimigo faz o caramelo quicar e piscar", "Nenhum inimigo tem código de movimento próprio: tudo vem dos comportamentos", "O Pombo foi montado só reaproveitando comportamentos"],
quiz=[
("Qual a vantagem principal de PatrulhaBehavior ser Behavior<PositionedEntity>?", ["Fica mais rápido", "Serve para qualquer entidade com posição", "Não precisa de update"], 1,
 "Genérico, ele é reaproveitado no gato, no pombo e em qualquer inimigo novo."),
("Dentro de um Behavior, quem é parent?", ["O jogo", "A entidade à qual ele pertence", "O world"], 1,
 "O comportamento é filho da entidade e age sobre ela."),
("Para que serve o PropagatingCollisionBehavior?", ["Desenhar o hitbox", "Receber as colisões do hitbox e repassá-las aos CollisionBehavior", "Ligar a gravidade"], 1,
 "Ele liga o hitbox aos comportamentos de colisão da entidade."),
]
)

aula(
id=6, parte=2, titulo="Estado do jogo com flame_bloc",
resumo="Vidas, ossos e fim de jogo num Cubit: as regras ficam num lugar só, e os componentes só pedem e reagem.",
usa=["Aula 5"],
teoria=r"""
<p>Hoje as regras do jogo estão espalhadas: o caramelo remove o osso, o inimigo chama <code>levarDano</code> e ninguém conta as vidas. Quando o placar, a tela de fim e o save precisarem saber disso, a confusão cresce. A solução é ter <b>um único dono do estado</b>.</p>
<h4>Cubit: estado + ações</h4>
<p>Um <code>Cubit</code> (do pacote <code>bloc</code>) guarda um estado imutável e expõe métodos que emitem um estado novo. Quem quer saber das mudanças escuta.</p>
<pre data-lang="dart">class JogoCubit extends Cubit&lt;JogoEstado&gt; {
  JogoCubit() : super(const JogoEstado());

  void pegarOsso() =&gt; emit(state.copyWith(ossos: state.ossos + 1));
}</pre>
<h4>Ligando à Flame</h4>
<ul>
<li><code>FlameBlocProvider</code>: componente que entrega o cubit aos filhos. Com <code>.value</code>, usa um cubit criado fora.</li>
<li><code>FlameBlocReader</code>: mixin que dá a propriedade <code>bloc</code> para chamar ações.</li>
<li><code>FlameBlocListenable</code>: mixin que chama <code>onNewState</code> a cada mudança, com <code>listenWhen</code> para filtrar.</li>
</ul>
<p>O cubit é criado no <code>main</code> e passado ao jogo. Assim, na Aula 7, os widgets Flutter vão escutar o <b>mesmo</b> cubit.</p>
<p class="nota">Regra de ouro: componente não decide regra. O osso não soma ponto; ele avisa <code>bloc.pegarOsso()</code>. Quem decide se acabou o jogo é o cubit.</p>
""",
passos=[
"Instale: <code>flutter pub add flame_bloc flutter_bloc</code>.",
"Crie <code>lib/estado/jogo_cubit.dart</code>.",
"FAÇA: complete <code>perderVida()</code> (com 0 vidas, o status vira perdeu) e <code>chegar()</code>.",
"No jogo, coloque a fase dentro de um <code>FlameBlocProvider.value</code> e faça o caramelo chamar o cubit ao pegar osso e ao levar dano.",
"FAÇA: crie o componente <code>Placar</code> no viewport que mostra vidas e ossos.",
"Crie uma bandeira (<code>coracao.png</code> serve) no fim da fase que chama <code>bloc.chegar()</code>. Ao vencer ou perder, pause o jogo e mostre uma mensagem.",
],
arquivos=[("lib/estado/jogo_cubit.dart", r"""import 'package:flutter_bloc/flutter_bloc.dart';

enum StatusJogo { jogando, venceu, perdeu }

class JogoEstado {
  const JogoEstado({this.vidas = 3, this.ossos = 0, this.status = StatusJogo.jogando});

  final int vidas;
  final int ossos;
  final StatusJogo status;

  JogoEstado copyWith({int? vidas, int? ossos, StatusJogo? status}) => JogoEstado(
        vidas: vidas ?? this.vidas,
        ossos: ossos ?? this.ossos,
        status: status ?? this.status,
      );
}

class JogoCubit extends Cubit<JogoEstado> {
  JogoCubit() : super(const JogoEstado());

  void pegarOsso() => emit(state.copyWith(ossos: state.ossos + 1));

  void perderVida() {
    // FAÇA
  }

  void chegar() {
    // FAÇA
  }

  void reiniciar() => emit(const JogoEstado());
}
"""), ("lib/main.dart", r"""import 'package:flame/game.dart';
import 'package:flutter/widgets.dart';

import 'caramelo_game.dart';
import 'estado/jogo_cubit.dart';

void main() {
  final cubit = JogoCubit();
  runApp(GameWidget(game: CarameloGame(cubit: cubit)));
}
"""), ("lib/componentes/placar.dart", r"""import 'package:flame/components.dart';
import 'package:flame_bloc/flame_bloc.dart';

import '../estado/jogo_cubit.dart';

class Placar extends PositionComponent
    with FlameBlocListenable<JogoCubit, JogoEstado> {
  final _texto = TextComponent(position: Vector2(6, 4));

  @override
  Future<void> onLoad() async {
    add(_texto);
    // FAÇA: mostre o estado inicial (bloc.state)
  }

  @override
  void onNewState(JogoEstado state) {
    // FAÇA: atualize _texto.text
  }
}
""")],
gabarito=[("lib/estado/jogo_cubit.dart", r"""  void perderVida() {
    if (state.status != StatusJogo.jogando) return;
    final vidas = state.vidas - 1;
    emit(state.copyWith(
      vidas: vidas,
      status: vidas <= 0 ? StatusJogo.perdeu : null,
    ));
  }

  void chegar() {
    if (state.status == StatusJogo.jogando) {
      emit(state.copyWith(status: StatusJogo.venceu));
    }
  }"""), ("lib/componentes/placar.dart", r"""  @override
  Future<void> onLoad() async {
    add(_texto);
    onNewState(bloc.state);
  }

  @override
  void onNewState(JogoEstado state) {
    _texto.text = 'Vidas ${state.vidas}   Ossos ${state.ossos}';
  }"""), ("lib/caramelo_game.dart (trecho)", r"""class CarameloGame extends FlameGame
    with HasCollisionDetection, HasKeyboardHandlerComponents {
  CarameloGame({required this.cubit})
      : super(camera: CameraComponent.withFixedResolution(width: 320, height: 180));

  final JogoCubit cubit;

  @override
  Future<void> onLoad() async {
    caramelo = Caramelo(position: Vector2(40, 160));
    await world.add(FlameBlocProvider<JogoCubit, JogoEstado>.value(
      value: cubit,
      children: [...montarFase(), caramelo, ObservadorFim()],
    ));
    camera.viewport.add(FlameBlocProvider<JogoCubit, JogoEstado>.value(
      value: cubit,
      children: [Placar()],
    ));
    // ... câmera
  }
}

class ObservadorFim extends Component
    with FlameBlocListenable<JogoCubit, JogoEstado>, HasGameReference<CarameloGame> {
  @override
  bool listenWhen(JogoEstado anterior, JogoEstado novo) => anterior.status != novo.status;

  @override
  void onNewState(JogoEstado state) {
    if (state.status == StatusJogo.jogando) return;
    game.camera.viewport.add(TextComponent(
      text: state.status == StatusJogo.venceu ? 'Chegou em casa!' : 'Fim de jogo',
      position: Vector2(160, 90),
      anchor: Anchor.center,
    ));
    game.pauseEngine();
  }
}"""), ("lib/componentes/caramelo.dart (trecho)", r"""class Caramelo extends SpriteAnimationGroupComponent<EstadoCaramelo>
    with HasGameReference<CarameloGame>, KeyboardHandler, CollisionCallbacks,
        FlameBlocReader<JogoCubit, JogoEstado> {
  // ...
  void levarDano() {
    if (_invencivel > 0) return;
    _invencivel = 1.0;
    bloc.perderVida();
    // ... quique
  }

  @override
  void onCollisionStart(Set<Vector2> pontos, PositionComponent other) {
    super.onCollisionStart(pontos, other);
    if (other is Osso) {
      other.removeFromParent();
      bloc.pegarOsso();
    }
  }
}""")],
pronto=["O placar mostra vidas e ossos e atualiza na hora", "Perder 3 vidas mostra Fim de jogo e pausa", "Chegar na bandeira mostra a vitória", "Nenhum componente além do cubit faz contas de vidas ou ossos"],
quiz=[
("Um Placar precisa reagir a cada mudança do estado. Qual mixin ele usa?", ["FlameBlocReader", "FlameBlocListenable", "HasGameReference"], 1,
 "O Listenable chama onNewState a cada estado novo; o Reader só dá acesso ao bloc."),
("Por que criar o cubit no main e não dentro do jogo?", ["Para os widgets Flutter usarem o mesmo cubit", "Porque o jogo não aceita objetos", "Para ficar mais rápido"], 0,
 "Criado fora, ele é compartilhado entre a Flame e a interface Flutter da Aula 7."),
("O ObservadorFim só deve agir quando o status muda. Como filtrar?", ["listenWhen comparando os status", "if no update", "Removendo o componente"], 0,
 "listenWhen decide se onNewState será chamado para aquela mudança."),
]
)

aula(
id=7, parte=2, titulo="Telas e interface com widgets Flutter",
resumo="Menu e telas em Flutter, placar e pausa como overlays, e botões de toque para jogar no celular.",
usa=["Aula 6", "Oficina Flutter 2 · overlays e Navigator"],
teoria=r"""
<p>A Flame desenha o jogo; o Flutter é muito melhor para <b>interface</b>: textos com fonte, botões acessíveis, layouts que se adaptam. A combinação recomendada é:</p>
<ul>
<li><b>Telas inteiras</b> (menu, créditos, seleção de fase) como widgets e rotas do <code>Navigator</code>;</li>
<li><b>Camadas sobre o jogo</b> (placar, pausa, fim de jogo, botões de toque) como <b>overlays</b> do <code>GameWidget</code>.</li>
</ul>
<pre data-lang="dart">GameWidget&lt;CarameloGame&gt;(
  game: jogo,
  overlayBuilderMap: {
    'hud': (context, game) =&gt; const Hud(),
    'pausa': (context, game) =&gt; PainelPausa(game: game),
  },
  initialActiveOverlays: const ['hud'],
);

// dentro do jogo
overlays.add('pausa');
pauseEngine();</pre>
<h4>Placar com BlocBuilder</h4>
<p>Com o cubit acima do <code>GameWidget</code> (<code>BlocProvider.value</code>), o placar vira um widget comum com <code>BlocBuilder</code>. O componente <code>Placar</code> da Aula 6 pode ser removido.</p>
<h4>Controles de toque</h4>
<p>No celular não há teclado. Um overlay com três botões resolve: esquerda e direita mudam <code>caramelo.direcao</code> enquanto estão apertados, e o botão de pulo liga <code>querPular</code>. Use <code>Listener</code> com <code>onPointerDown</code> e <code>onPointerUp</code>: ele reage na hora do toque, sem esperar o gesto terminar.</p>
<p class="nota">O jogo é recriado a cada partida: guarde o <code>CarameloGame</code> num <code>State</code> e crie um novo ao reiniciar. Isso evita restos da partida anterior.</p>
""",
passos=[
"Crie <code>lib/telas/tela_menu.dart</code> e <code>lib/telas/tela_jogo.dart</code>.",
"No <code>main</code>, use <code>MaterialApp</code> com o menu como tela inicial e o cubit num <code>BlocProvider</code>.",
"FAÇA: complete o overlay <code>Hud</code> com <code>BlocBuilder</code> e um botão de pausa.",
"FAÇA: complete os <code>ControlesToque</code>.",
"Troque o <code>ObservadorFim</code> para abrir o overlay <code>fim</code>, com botões Jogar de novo e Menu.",
"Teste no Chrome com o modo celular das ferramentas de desenvolvedor e, se puder, num Android.",
],
arquivos=[("lib/main.dart", r"""import 'package:material_ui/material_ui.dart';
import 'package:flutter_bloc/flutter_bloc.dart';

import 'estado/jogo_cubit.dart';
import 'telas/tela_menu.dart';

void main() {
  runApp(BlocProvider(
    create: (_) => JogoCubit(),
    child: const MaterialApp(debugShowCheckedModeBanner: false, home: TelaMenu()),
  ));
}
"""), ("lib/telas/tela_jogo.dart", r"""import 'package:flame/game.dart';
import 'package:material_ui/material_ui.dart';
import 'package:flutter_bloc/flutter_bloc.dart';

import '../caramelo_game.dart';
import '../estado/jogo_cubit.dart';
import 'overlays.dart';

class TelaJogo extends StatefulWidget {
  const TelaJogo({super.key});
  @override
  State<TelaJogo> createState() => _TelaJogoState();
}

class _TelaJogoState extends State<TelaJogo> {
  late CarameloGame _jogo = _novoJogo();

  CarameloGame _novoJogo() {
    final cubit = context.read<JogoCubit>()..reiniciar();
    return CarameloGame(cubit: cubit);
  }

  void reiniciar() => setState(() => _jogo = _novoJogo());

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.black,
      body: GameWidget<CarameloGame>(
        key: ObjectKey(_jogo),
        game: _jogo,
        overlayBuilderMap: {
          'hud': (context, game) => Hud(game: game),
          'controles': (context, game) => ControlesToque(game: game),
          'pausa': (context, game) => PainelPausa(game: game),
          'fim': (context, game) => PainelFim(game: game, aoReiniciar: reiniciar),
        },
        initialActiveOverlays: const ['hud', 'controles'],
      ),
    );
  }
}
"""), ("lib/telas/overlays.dart", r"""import 'package:material_ui/material_ui.dart';
import 'package:flutter_bloc/flutter_bloc.dart';

import '../caramelo_game.dart';
import '../estado/jogo_cubit.dart';

class Hud extends StatelessWidget {
  const Hud({super.key, required this.game});
  final CarameloGame game;

  @override
  Widget build(BuildContext context) {
    // FAÇA: BlocBuilder<JogoCubit, JogoEstado> mostrando vidas e ossos
    // e um IconButton de pausa que chama game.pauseEngine() e abre 'pausa'
    return const SizedBox.shrink();
  }
}

class ControlesToque extends StatelessWidget {
  const ControlesToque({super.key, required this.game});
  final CarameloGame game;

  Widget _botao(IconData icone, VoidCallback aoApertar, VoidCallback aoSoltar) {
    return Listener(
      onPointerDown: (_) => aoApertar(),
      onPointerUp: (_) => aoSoltar(),
      onPointerCancel: (_) => aoSoltar(),
      child: Container(
        width: 64, height: 64, margin: const EdgeInsets.all(8),
        decoration: BoxDecoration(color: Colors.white24, borderRadius: BorderRadius.circular(32)),
        child: Icon(icone, color: Colors.white, size: 32),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    // FAÇA: Align no rodapé com ← → à esquerda e o pulo à direita
    return const SizedBox.shrink();
  }
}
""")],
gabarito=[("lib/telas/overlays.dart (Hud e ControlesToque)", r"""class Hud extends StatelessWidget {
  // ...
  @override
  Widget build(BuildContext context) {
    return SafeArea(
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Row(children: [
          BlocBuilder<JogoCubit, JogoEstado>(
            builder: (context, s) => Text('♥ ${s.vidas}    Ossos ${s.ossos}',
                style: const TextStyle(color: Colors.white, fontSize: 20,
                    shadows: [Shadow(blurRadius: 3)])),
          ),
          const Spacer(),
          IconButton(
            icon: const Icon(Icons.pause, color: Colors.white),
            tooltip: 'Pausar',
            onPressed: () {
              game.pauseEngine();
              game.overlays.add('pausa');
            },
          ),
        ]),
      ),
    );
  }
}

// ControlesToque.build
  @override
  Widget build(BuildContext context) {
    final c = game.caramelo;
    return SafeArea(
      child: Align(
        alignment: Alignment.bottomCenter,
        child: Row(children: [
          _botao(Icons.arrow_back, () => c.direcao = -1, () => c.direcao = 0),
          _botao(Icons.arrow_forward, () => c.direcao = 1, () => c.direcao = 0),
          const Spacer(),
          _botao(Icons.arrow_upward, () => c.querPular = true, () {}),
        ]),
      ),
    );
  }"""), ("lib/telas/overlays.dart (pausa e fim)", r"""class PainelPausa extends StatelessWidget {
  const PainelPausa({super.key, required this.game});
  final CarameloGame game;

  @override
  Widget build(BuildContext context) => Center(
        child: Card(
          child: Padding(
            padding: const EdgeInsets.all(24),
            child: Column(mainAxisSize: MainAxisSize.min, children: [
              const Text('Pausado', style: TextStyle(fontSize: 24)),
              const SizedBox(height: 16),
              FilledButton(
                onPressed: () {
                  game.overlays.remove('pausa');
                  game.resumeEngine();
                },
                child: const Text('Continuar'),
              ),
              TextButton(onPressed: () => Navigator.pop(context), child: const Text('Menu')),
            ]),
          ),
        ),
      );
}

class PainelFim extends StatelessWidget {
  const PainelFim({super.key, required this.game, required this.aoReiniciar});
  final CarameloGame game;
  final VoidCallback aoReiniciar;

  @override
  Widget build(BuildContext context) {
    final venceu = context.read<JogoCubit>().state.status == StatusJogo.venceu;
    return Center(
      child: Card(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Column(mainAxisSize: MainAxisSize.min, children: [
            Text(venceu ? 'Chegou em casa!' : 'Fim de jogo', style: const TextStyle(fontSize: 24)),
            const SizedBox(height: 16),
            FilledButton(onPressed: aoReiniciar, child: const Text('Jogar de novo')),
            TextButton(onPressed: () => Navigator.pop(context), child: const Text('Menu')),
          ]),
        ),
      ),
    );
  }
}

// No ObservadorFim.onNewState:  game.pauseEngine(); game.overlays.add('fim');"""), ("lib/telas/tela_menu.dart", r"""import 'package:material_ui/material_ui.dart';
import 'tela_jogo.dart';

class TelaMenu extends StatelessWidget {
  const TelaMenu({super.key});

  @override
  Widget build(BuildContext context) => Scaffold(
        backgroundColor: const Color(0xFF8FD3F0),
        body: Center(
          child: Column(mainAxisSize: MainAxisSize.min, children: [
            const Text('Caramelo Corre', style: TextStyle(fontSize: 40, fontWeight: FontWeight.w800)),
            const SizedBox(height: 24),
            FilledButton(
              onPressed: () => Navigator.push(
                  context, MaterialPageRoute(builder: (_) => const TelaJogo())),
              child: const Text('Jogar'),
            ),
          ]),
        ),
      );
}""")],
pronto=["O jogo abre num menu Flutter e o botão Jogar inicia a fase", "O placar é um widget e atualiza pelo cubit", "Pausa, fim de jogo e Jogar de novo funcionam", "Dá para jogar só com os botões de toque"],
quiz=[
("Qual a melhor escolha para o menu principal?", ["Um componente Flame", "Uma tela Flutter no Navigator", "Um overlay sempre ativo"], 1,
 "Telas inteiras ficam melhores como widgets e rotas; overlays são para camadas sobre o jogo."),
("Por que usar Listener com onPointerDown nos botões de toque?", ["Reage no instante do toque e avisa quando solta", "É o único que funciona na web", "Desenha o botão"], 0,
 "Andar precisa saber quando o dedo encosta e quando sai; um onTap só avisa no fim."),
("Como abrir o painel de pausa a partir do jogo?", ["overlays.add('pausa')", "Navigator.push", "world.add(PainelPausa())"], 0,
 "Overlays são ligados e desligados pelo nome registrado no overlayBuilderMap."),
]
)

aula(
id=8, parte=2, titulo="Testes automáticos com flame_test",
resumo="Testar regras do cubit e comportamentos sem abrir o jogo, para mudar o código sem medo de quebrar.",
usa=["Aulas 5 e 6"],
teoria=r"""
<p>Cada mudança no jogo pode quebrar algo que funcionava: o pulo, a contagem de vidas, a patrulha. Testar tudo na mão a cada vez é lento. Testes automáticos rodam em segundos com <code>flutter test</code>.</p>
<h4>Três níveis</h4>
<table class="tab"><thead><tr><th>Tipo</th><th>Ferramenta</th><th>Exemplo</th></tr></thead><tbody>
<tr><td>Regra pura</td><td><code>test()</code></td><td>Perder a 3ª vida muda o status para perdeu</td></tr>
<tr><td>Componente num jogo</td><td><code>testWithFlameGame()</code></td><td>A patrulha anda 15 px em meio segundo</td></tr>
<tr><td>Imagem</td><td><code>testGolden()</code></td><td>A cena renderizada é igual à imagem salva</td></tr>
</tbody></table>
<h4>O jogo dentro do teste</h4>
<p><code>testWithFlameGame</code> entrega um <code>FlameGame</code> já inicializado. Você adiciona componentes, espera com <code>await game.ready()</code> e avança o tempo chamando <code>game.update(dt)</code> à mão. Nada depende do relógio real: 0,5 segundo de jogo roda em microssegundos.</p>
<pre data-lang="dart">testWithFlameGame('patrulha anda para a direita', (game) async {
  final e = EntidadeTeste(position: Vector2(100, 0),
      behaviors: [PatrulhaBehavior(distancia: 30, velocidade: 30)]);
  game.world.add(e);
  await game.ready();
  game.update(0.5);
  expect(e.position.x, closeTo(115, 0.01));
});</pre>
<p><code>PositionedEntity</code> é uma classe abstrata: no teste, crie uma subclasse mínima só para receber os comportamentos.</p>
<pre data-lang="dart">class EntidadeTeste extends PositionedEntity {
  EntidadeTeste({super.position, super.size, super.behaviors});
}</pre>
<p class="nota">Por isso os comportamentos da Aula 5 são genéricos: dá para testá-los numa entidade vazia, sem carregar sprites.</p>
""",
passos=[
"Instale: <code>flutter pub add dev:flame_test</code>.",
"Crie <code>test/jogo_cubit_test.dart</code> e <code>test/patrulha_test.dart</code>.",
"FAÇA: escreva os testes marcados com FAÇA.",
"Rode <code>flutter test</code> e veja todos passarem.",
"Quebre a regra de propósito (ex.: troque <code>vidas &lt;= 0</code> por <code>vidas &lt; 0</code>) e veja o teste falhar. Depois desfaça.",
],
arquivos=[("test/jogo_cubit_test.dart", r"""import 'package:caramelo_corre/estado/jogo_cubit.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('começa com 3 vidas e 0 ossos', () {
    final c = JogoCubit();
    expect(c.state.vidas, 3);
    expect(c.state.ossos, 0);
  });

  test('perder 3 vidas termina o jogo', () {
    // FAÇA
  });

  test('depois de perder, chegar não vira vitória', () {
    // FAÇA
  });
}
"""), ("test/patrulha_test.dart", r"""import 'package:caramelo_corre/comportamentos/patrulha.dart';
import 'package:flame/components.dart';
import 'package:flame_behaviors/flame_behaviors.dart';
import 'package:flame_test/flame_test.dart';
import 'package:flutter_test/flutter_test.dart';

/// PositionedEntity é abstrata: esta subclasse mínima só recebe os comportamentos.
class EntidadeTeste extends PositionedEntity {
  EntidadeTeste({super.position, super.size, super.behaviors});
}

void main() {
  testWithFlameGame('anda para a direita', (game) async {
    final e = EntidadeTeste(
      position: Vector2(100, 0),
      size: Vector2.all(16),
      behaviors: [PatrulhaBehavior(distancia: 30, velocidade: 30)],
    );
    game.world.add(e);
    await game.ready();
    game.update(0.5);
    expect(e.position.x, closeTo(115, 0.01));
  });

  testWithFlameGame('vira ao chegar na distância', (game) async {
    // FAÇA: avance até passar de 130 e confira que volta para a esquerda
  });
}
""")],
gabarito=[("test/jogo_cubit_test.dart", r"""  test('perder 3 vidas termina o jogo', () {
    final c = JogoCubit();
    c.perderVida();
    c.perderVida();
    expect(c.state.status, StatusJogo.jogando);
    c.perderVida();
    expect(c.state.vidas, 0);
    expect(c.state.status, StatusJogo.perdeu);
  });

  test('depois de perder, chegar não vira vitória', () {
    final c = JogoCubit();
    for (var i = 0; i < 3; i++) {
      c.perderVida();
    }
    c.chegar();
    expect(c.state.status, StatusJogo.perdeu);
  });"""), ("test/patrulha_test.dart", r"""  testWithFlameGame('vira ao chegar na distância', (game) async {
    final e = EntidadeTeste(
      position: Vector2(100, 0),
      size: Vector2.all(16),
      behaviors: [PatrulhaBehavior(distancia: 30, velocidade: 30)],
    );
    game.world.add(e);
    await game.ready();
    game.update(1.1);              // x = 133: passou de 30 e virou
    final xNaVolta = e.position.x;
    game.update(0.5);
    expect(e.position.x, lessThan(xNaVolta));
    expect(e.scale.x, -1);         // o sprite virou
  });""")],
pronto=["flutter test roda pelo menos 5 testes passando", "Você viu um teste falhar ao quebrar uma regra", "Os testes não carregam imagens nem abrem janela"],
quiz=[
("Como avançar 2 segundos de jogo dentro de um teste?", ["await Future.delayed(2s)", "game.update(2)", "Rodar o teste duas vezes"], 1,
 "game.update(dt) avança o tempo do jogo na hora, sem esperar o relógio."),
("Que tipo de teste confere se perder a 3ª vida encerra o jogo?", ["testGolden", "test() puro no cubit", "Teste manual"], 1,
 "É uma regra pura do cubit: não precisa de jogo nem de imagem."),
("O que await game.ready() garante?", ["Que os componentes adicionados terminaram o onLoad e estão montados", "Que o jogo está a 60 FPS", "Que as imagens foram desenhadas"], 0,
 "Adicionar é assíncrono; ready() espera o ciclo de carregamento terminar."),
]
)
