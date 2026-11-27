from aulas_p1p2 import aula

# ---------------------------------------------------------------- PARTE 3
aula(
id=9, parte=3, titulo="Shaders e pós-processamento",
resumo="Um programa GLSL que roda na GPU sobre a tela inteira: vinheta permanente e um clarão vermelho quando o caramelo se machuca.",
usa=["Aula 6", "Oficina Flutter 2 · leitura de efeitos visuais"],
teoria=r"""
<p>Um <b>shader de fragmento</b> é um pequeno programa que a GPU roda para <b>cada pixel</b> da tela, em paralelo. Ele recebe a coordenada do pixel e devolve uma cor. Em vez de desenhar uma vinheta com mil retângulos, você descreve a regra uma vez: quanto mais longe do centro, mais escuro.</p>
<h4>Como o Flutter usa shaders</h4>
<ol>
<li>O arquivo <code>.frag</code> (GLSL) fica no projeto e é declarado em <code>flutter: shaders:</code> no <code>pubspec.yaml</code>. O Flutter compila na hora do build.</li>
<li>No Dart, <code>FragmentProgram.fromAsset</code> carrega o programa e <code>fragmentShader()</code> cria uma instância.</li>
<li>Os <b>uniforms</b> (valores vindos do Dart) são passados por índice com <code>setFloat</code>, na ordem em que aparecem no arquivo. Imagens vão com <code>setImageSampler</code>.</li>
</ol>
<h4>Pós-processamento na Flame</h4>
<p>A classe <code>PostProcess</code> da Flame liga o shader à cena. No método <code>postProcess</code>, <code>rasterizeSubtree()</code> fotografa tudo o que seria desenhado, o shader recebe essa imagem e devolve a imagem transformada. Para a tela toda, use <code>camera.postProcess</code>; para um grupo de componentes, <code>PostProcessComponent</code>.</p>
<pre data-lang="glsl">uniform vec2 uTamanho;      // índices 0 e 1
uniform float uDano;        // índice 2
uniform sampler2D uImagem;  // sampler 0</pre>
<p class="nota">Shaders são caros quando fazem muita conta por pixel. Uma vinheta e uma mistura de cor são baratas; um desfoque com 30 amostras por pixel já pesa no celular.</p>
""",
passos=[
"Crie a pasta <code>shaders/</code> e o arquivo <code>shaders/tela.frag</code>.",
"Declare no <code>pubspec.yaml</code>, dentro de <code>flutter:</code>, a lista <code>shaders: [shaders/tela.frag]</code> (veja o gabarito).",
"Crie <code>lib/efeitos/efeito_tela.dart</code> e ligue com <code>camera.postProcess = efeito</code>.",
"FAÇA: no <code>update</code> do jogo, faça <code>efeito.dano</code> voltar a 0 em cerca de meio segundo.",
"FAÇA: em <code>levarDano()</code>, ponha <code>game.efeito.dano = 1</code>.",
"Desafio: crie um uniform <code>uTempo</code> e faça a vinheta pulsar quando restar só 1 vida.",
],
arquivos=[("shaders/tela.frag", r"""#version 460 core
#include <flutter/runtime_effect.glsl>

uniform vec2 uTamanho;
uniform float uDano;
uniform sampler2D uImagem;

out vec4 fragColor;

void main() {
  vec2 uv = FlutterFragCoord().xy / uTamanho;
  vec4 cor = texture(uImagem, uv);

  float d = distance(uv, vec2(0.5));
  cor.rgb *= 1.0 - smoothstep(0.45, 0.85, d) * 0.6;          // vinheta

  cor.rgb = mix(cor.rgb, vec3(1.0, 0.15, 0.1), uDano * 0.45); // clarão de dano
  fragColor = cor;
}
"""), ("lib/efeitos/efeito_tela.dart", r"""import 'dart:ui';

import 'package:flame/components.dart';
import 'package:flame/post_process.dart';

class EfeitoTela extends PostProcess {
  late FragmentShader _shader;
  double dano = 0;

  @override
  Future<void> onLoad() async {
    final programa = await FragmentProgram.fromAsset('shaders/tela.frag');
    _shader = programa.fragmentShader();
  }

  @override
  void postProcess(Vector2 size, Canvas canvas) {
    final imagem = rasterizeSubtree();
    _shader
      ..setFloat(0, size.x)
      ..setFloat(1, size.y)
      ..setFloat(2, dano)
      ..setImageSampler(0, imagem);
    canvas.drawRect(Offset.zero & size.toSize(), Paint()..shader = _shader);
  }
}
""")],
gabarito=[("pubspec.yaml (trecho)", r"""flutter:
  uses-material-design: true
  assets:
    - assets/images/
  shaders:
    - shaders/tela.frag"""), ("lib/caramelo_game.dart (trecho)", r"""  final efeito = EfeitoTela();

  @override
  Future<void> onLoad() async {
    // ...
    camera.postProcess = efeito;
  }

  @override
  void update(double dt) {
    super.update(dt);
    if (efeito.dano > 0) {
      efeito.dano = (efeito.dano - dt * 2).clamp(0.0, 1.0);
    }
  }""")],
pronto=["A tela tem uma vinheta escura nas bordas", "Levar dano pinta a tela de vermelho e o efeito some sozinho", "Você sabe explicar o que é um uniform e por que a ordem importa"],
quiz=[
("Quantas vezes o shader de fragmento roda por quadro?", ["Uma vez", "Uma vez por pixel", "Uma vez por componente"], 1,
 "Ele roda para cada pixel, em paralelo na GPU."),
("uniform vec2 uTamanho; uniform float uDano;  Qual índice de setFloat é o uDano?", ["1", "2", "0"], 1,
 "vec2 ocupa os índices 0 e 1; o float seguinte é o 2."),
("Para aplicar o shader só ao caramelo, e não à tela toda, o que usar?", ["camera.postProcess", "PostProcessComponent com o caramelo como filho", "Paint.color"], 1,
 "O PostProcessComponent aplica o efeito apenas aos seus filhos."),
]
)

aula(
id=10, parte=3, titulo="Áudio de verdade",
resumo="Efeitos e música com flame_audio: pré-carregamento, volumes, botão de mudo e a regra dos navegadores sobre som.",
usa=["Aula 7"],
teoria=r"""
<p>Som é metade da sensação de um jogo. O pacote <code>flame_audio</code> cuida de dois tipos:</p>
<ul>
<li><b>Efeitos curtos</b> (pulo, osso, dano): <code>FlameAudio.play('pulo.wav')</code>. Para sons repetidos muito rápido, como passos, <code>FlameAudio.createPool</code> reaproveita tocadores.</li>
<li><b>Música de fundo</b>: <code>FlameAudio.bgm</code> toca em loop e, com <code>bgm.initialize()</code>, pausa sozinha quando o app vai para segundo plano.</li>
</ul>
<h4>Pré-carregar</h4>
<p>O primeiro <code>play</code> de um arquivo que não foi carregado atrasa: o primeiro pulo sai sem som ou com atraso. Carregue tudo antes de jogar com <code>FlameAudio.audioCache.loadAll([...])</code>. Os arquivos ficam em <code>assets/audio/</code>.</p>
<h4>A regra do navegador</h4>
<p>Navegadores <b>bloqueiam som até o jogador interagir</b> com a página. Por isso a música começa no toque do botão Jogar, nunca no <code>main</code>.</p>
<h4>De onde vêm os sons</h4>
<ul>
<li><b>Gerar:</b> sites como o jsfxr criam efeitos de 8 bits e exportam <code>.wav</code>.</li>
<li><b>Bibliotecas livres:</b> Kenney e OpenGameArt têm pacotes com licença para uso em jogos. Sempre confira a licença e dê crédito quando pedido.</li>
</ul>
<p class="nota">Centralize o áudio numa classe <code>Som</code>. Assim o botão de mudo, os volumes e uma troca de pacote mudam num lugar só.</p>
""",
passos=[
"Instale: <code>flutter pub add flame_audio</code>.",
"Gere ou baixe <code>pulo.wav</code>, <code>osso.wav</code>, <code>dano.wav</code> e uma música <code>tema.mp3</code>. Coloque em <code>assets/audio/</code> e declare a pasta no <code>pubspec.yaml</code>.",
"Crie <code>lib/som.dart</code>.",
"FAÇA: complete <code>Som</code> e chame <code>Som.carregar()</code> e <code>FlameAudio.bgm.initialize()</code> no <code>main</code>.",
"Toque os efeitos no pulo, ao pegar osso e ao levar dano. A música começa no botão Jogar e para ao voltar ao menu.",
"Adicione um botão de mudo no Hud.",
],
arquivos=[("lib/som.dart", r"""import 'package:flame_audio/flame_audio.dart';

class Som {
  static bool mudo = false;

  static Future<void> carregar() {
    // FAÇA: pré-carregue os 4 arquivos
    throw UnimplementedError();
  }

  static void efeito(String nome, {double volume = 0.7}) {
    // FAÇA: toque, a menos que esteja mudo
  }

  static void tocarTema() {
    // FAÇA
  }

  static void pararTema() => FlameAudio.bgm.stop();

  static void alternarMudo() {
    mudo = !mudo;
    mudo ? FlameAudio.bgm.pause() : FlameAudio.bgm.resume();
  }
}
""")],
gabarito=[("lib/som.dart", r"""  static Future<void> carregar() => FlameAudio.audioCache
      .loadAll(['pulo.wav', 'osso.wav', 'dano.wav', 'tema.mp3']);

  static void efeito(String nome, {double volume = 0.7}) {
    if (!mudo) FlameAudio.play(nome, volume: volume);
  }

  static void tocarTema() {
    if (!mudo) FlameAudio.bgm.play('tema.mp3', volume: 0.35);
  }"""), ("lib/main.dart", r"""Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  FlameAudio.bgm.initialize();
  await Som.carregar();
  runApp(/* ... igual à Aula 7 ... */);
}

// TelaMenu, no botão Jogar:
onPressed: () async {
  Som.tocarTema();
  await Navigator.push(context, MaterialPageRoute(builder: (_) => const TelaJogo()));
  Som.pararTema();   // voltou ao menu
},"""), ("pubspec.yaml (trecho)", r"""  assets:
    - assets/images/
    - assets/audio/""")],
pronto=["Pulo, osso e dano têm som, sem atraso no primeiro toque", "A música começa ao jogar e para no menu", "O botão de mudo desliga música e efeitos", "Os créditos dos sons estão anotados no README"],
quiz=[
("Por que a música não pode começar no main de um jogo web?", ["O navegador bloqueia som antes de uma interação", "O main não aceita async", "A música pesa demais"], 0,
 "Navegadores só liberam o áudio depois de um toque ou clique do jogador."),
("O primeiro pulo sai sem som. Qual a causa provável?", ["O arquivo não foi pré-carregado", "Volume alto demais", "Falta de bgm.initialize()"], 0,
 "Sem loadAll, o primeiro play ainda está carregando o arquivo."),
("Para que serve FlameAudio.bgm.initialize()?", ["Pré-carregar efeitos", "Pausar e retomar a música quando o app sai e volta", "Criar um pool"], 1,
 "Ele observa o ciclo de vida do app para a música não continuar em segundo plano."),
]
)

aula(
id=11, parte=3, titulo="Game feel no código",
resumo="Tempo de coiote, pulo antecipado, poeira ao pousar, esticar e achatar, tremor de tela e parada de impacto.",
usa=["Aulas 3, 5 e 9", "Oficina Flutter 2 · leitura de game feel"],
teoria=r"""
<p>Na Oficina 2 você leu sobre <i>game feel</i>. Aqui ele vira código. São seis truques pequenos, e juntos mudam a sensação do jogo inteiro.</p>
<table class="tab"><thead><tr><th>Truque</th><th>O que faz</th><th>Valor típico</th></tr></thead><tbody>
<tr><td>Tempo de coiote</td><td>Ainda deixa pular logo depois de sair da beirada</td><td>0,08 a 0,12 s</td></tr>
<tr><td>Pulo antecipado (buffer)</td><td>Guarda o pedido de pulo feito um pouco antes de tocar o chão</td><td>0,1 a 0,15 s</td></tr>
<tr><td>Pulo variável</td><td>Soltar a tecla cedo corta a subida: pulo curto ou longo</td><td>velocidade × 0,5</td></tr>
<tr><td>Esticar e achatar</td><td>Achata o sprite no pouso por um instante</td><td>escala 1,25 × 0,8 por 0,06 s</td></tr>
<tr><td>Partículas</td><td>Poeira no pouso, brilho ao pegar osso</td><td>6 a 10 partículas, 0,3 s</td></tr>
<tr><td>Tremor + parada</td><td>No dano, a tela treme e o jogo congela por um instante</td><td>3 px; 0,06 s</td></tr>
</tbody></table>
<h4>Efeitos da Flame</h4>
<p>Efeitos são componentes filhos que mudam uma propriedade ao longo do tempo e se removem sozinhos. O <code>EffectController</code> diz a duração, se volta (<code>alternate</code>) e quantas vezes repete.</p>
<pre data-lang="dart">add(ScaleEffect.by(Vector2(1.25, 0.8),
    EffectController(duration: 0.06, alternate: true)));</pre>
<h4>Partículas</h4>
<p><code>Particle.generate</code> cria várias partículas de uma vez; <code>AcceleratedParticle</code> dá velocidade e gravidade; <code>CircleParticle</code> desenha. Tudo vai dentro de um <code>ParticleSystemComponent</code>, que some quando as partículas acabam.</p>
<p class="nota">Faça um vídeo curto do jogo antes e outro depois desta aula. A diferença convence mais que qualquer explicação.</p>
""",
passos=[
"Grave 15 segundos de jogo (antes).",
"FAÇA: troque o pulo do caramelo por tempo de coiote + buffer + pulo variável.",
"FAÇA: ao pousar, chame <code>poeira()</code> e o efeito de achatar.",
"No jogo, crie <code>tremer()</code> e <code>congelar()</code> e chame os dois no dano.",
"Ao pegar osso, solte partículas douradas no lugar do osso.",
"Grave de novo (depois) e compare.",
],
arquivos=[("lib/componentes/caramelo.dart (novos campos e update)", r"""  static const tempoCoyote = 0.1;
  static const tempoBuffer = 0.12;

  double _desdeChao = 1;     // segundos desde a última vez no chão
  double _desdePedido = 1;   // segundos desde que pediu o pulo
  bool segurandoPulo = false;
  bool _estavaNoChao = false;

  // no onKeyEvent: KeyDownEvent de pulo -> _desdePedido = 0; segurandoPulo = true
  //                KeyUpEvent de pulo   -> segurandoPulo = false

  @override
  void update(double dt) {
    super.update(dt);
    if (noChao && !_estavaNoChao) aoPousar();
    _estavaNoChao = noChao;

    _desdeChao = noChao ? 0 : _desdeChao + dt;
    _desdePedido += dt;

    // FAÇA: pule se o pedido é recente E esteve no chão há pouco
    // FAÇA: se soltou o pulo enquanto sobe, corte a velocidade pela metade

    // ... gravidade, estado, movimento (igual antes)
  }

  void aoPousar() {
    // FAÇA: poeira() + ScaleEffect de achatar
  }
""")],
gabarito=[("lib/componentes/caramelo.dart", r"""    if (_desdePedido < tempoBuffer && _desdeChao < tempoCoyote) {
      velocidade.y = -forcaPulo;
      _desdePedido = 1;
      _desdeChao = 1;
      Som.efeito('pulo.wav');
    }
    if (!segurandoPulo && velocidade.y < -60) {
      velocidade.y *= 0.5;
    }

  void aoPousar() {
    poeira();
    add(ScaleEffect.by(Vector2(1.25, 0.8),
        EffectController(duration: 0.06, alternate: true)));
  }

  void poeira() {
    final rnd = Random();
    parent?.add(ParticleSystemComponent(
      position: position.clone(),
      particle: Particle.generate(
        count: 8,
        lifespan: 0.35,
        generator: (i) => AcceleratedParticle(
          speed: Vector2(rnd.nextDouble() * 60 - 30, -rnd.nextDouble() * 40),
          acceleration: Vector2(0, 120),
          child: CircleParticle(
            radius: 1.2,
            paint: Paint()..color = const Color(0xCCE9D8B4),
          ),
        ),
      ),
    ));
  }
// imports: dart:math, flame/effects.dart, flame/particles.dart, material_ui/material_ui.dart"""),
("lib/caramelo_game.dart", r"""  double _congelado = 0;

  void congelar(double segundos) => _congelado = segundos;

  void tremer({double forca = 3}) {
    camera.viewport.add(MoveEffect.by(
      Vector2(forca, 0),
      EffectController(duration: 0.04, alternate: true, repeatCount: 3),
    ));
  }

  @override
  void update(double dt) {
    if (_congelado > 0) {      // parada de impacto: o mundo para um instante
      _congelado -= dt;
      return;
    }
    super.update(dt);
    // ... efeito.dano como na Aula 9
  }

// em Caramelo.levarDano():  game.congelar(0.06); game.tremer();
// O tremor vai no viewport porque a câmera.follow reposiciona o viewfinder a cada quadro.""")],
pronto=["Dá para pular logo depois de sair da beirada", "Apertar o pulo um pouco antes de pousar ainda pula", "Toque curto faz pulo baixo; segurar faz pulo alto", "Pouso tem poeira e achatamento; dano tem tremor e parada"],
quiz=[
("O jogador aperta pulo 0,08 s antes de tocar o chão e nada acontece. O que falta?", ["Tempo de coiote", "Buffer de pulo", "Mais gravidade"], 1,
 "O buffer guarda o pedido por alguns décimos e executa assim que o caramelo pousa."),
("Por que o tremor vai no viewport e não no viewfinder?", ["O viewfinder não aceita efeitos", "O follow reposiciona o viewfinder a cada quadro e apagaria o tremor", "Fica mais leve"], 1,
 "A câmera que segue o caramelo sobrescreveria o deslocamento."),
("O que acontece com um efeito depois que termina?", ["Fica parado no componente", "Remove-se sozinho por padrão", "Repete para sempre"], 1,
 "Efeitos terminados saem da árvore, a não ser que você peça o contrário."),
]
)

aula(
id=12, parte=3, titulo="Desempenho medido",
resumo="Modo profile, DevTools e contador de FPS para achar o gargalo real antes de otimizar.",
usa=["Aulas 2, 3 e 11"],
teoria=r"""
<p>Otimizar sem medir é chute. O fluxo profissional é: <b>medir, achar o gargalo, mudar uma coisa, medir de novo</b>.</p>
<h4>Os três modos de execução</h4>
<table class="tab"><thead><tr><th>Modo</th><th>Comando</th><th>Serve para</th></tr></thead><tbody>
<tr><td>debug</td><td><code>flutter run</code></td><td>Desenvolver (hot reload). <b>Lento: nunca meça aqui.</b></td></tr>
<tr><td>profile</td><td><code>flutter run --profile</code></td><td>Medir: rápido como o release, com DevTools</td></tr>
<tr><td>release</td><td><code>flutter run --release</code></td><td>O que o jogador recebe</td></tr>
</tbody></table>
<p>Meça num <b>celular simples</b>, não só no computador. Um quadro a 60 FPS tem 16,7 ms; se o update + render passar disso, o jogo engasga.</p>
<h4>Ferramentas</h4>
<ul>
<li><code>FpsTextComponent()</code> no viewport mostra o FPS na tela.</li>
<li><code>debugMode = true</code> no jogo desenha os hitboxes e posições de todos os componentes.</li>
<li>No DevTools, a aba <b>Performance</b> mostra quadros lentos, e o <b>CPU Profiler</b> mostra quais funções gastaram o tempo.</li>
</ul>
<h4>Gargalos comuns em jogos Flame</h4>
<ul>
<li><b>Colisão:</b> muitos hitboxes ativos. Deixe parados como passivos; em mundos grandes use <code>HasQuadTreeCollisionDetection</code>.</li>
<li><b>Lixo de memória:</b> <code>position += velocidade * dt</code> cria um <code>Vector2</code> novo por quadro. <code>position.addScaled(velocidade, dt)</code> não cria nada.</li>
<li><b>Coisas fora da tela:</b> partículas e inimigos longe do caramelo ainda atualizam. Remova ou pause o que está longe.</li>
<li><b>Muitos sprites iguais</b> (chão em blocos): <code>SpriteBatch</code> desenha milhares numa chamada só.</li>
</ul>
""",
passos=[
"Adicione <code>FpsTextComponent</code> no viewport.",
"Crie um teste de estresse: a tecla T adiciona 500 ossos em posições aleatórias da fase.",
"Rode em <code>--profile</code>, aperte T até o FPS cair, e anote quantos ossos e qual FPS.",
"Abra o DevTools e descubra qual função mais aparece no CPU Profiler.",
"FAÇA: aplique as otimizações (hitbox passivo, <code>addScaled</code>, remover ossos longe da câmera do update) e meça de novo.",
"Registre na tabela do seu README: antes, depois e o que mudou.",
],
arquivos=[("lib/caramelo_game.dart (estresse)", r"""// No jogo:  with ..., KeyboardEvents  ->  ou trate a tecla T no Caramelo
void estresse() {
  final rnd = Random();
  for (var i = 0; i < 500; i++) {
    world.add(Osso(position: Vector2(rnd.nextDouble() * larguraFase, rnd.nextDouble() * 150)));
  }
}

// FAÇA: no Caramelo.onKeyEvent, KeyDownEvent de LogicalKeyboardKey.keyT chama game.estresse()
""")],
gabarito=[("Otimizações", r"""// 1. Osso: o hitbox já é passivo (Aula 2). Confira!
add(CircleHitbox(collisionType: CollisionType.passive));

// 2. Caramelo.update: sem criar Vector2 novo
position.addScaled(velocidade, dt);

// 3. Osso.update: só anima quando está perto da câmera
@override
void update(double dt) {
  final dx = (position.x - game.camera.viewfinder.position.x).abs();
  if (dx > 220) return;          // fora da tela (160 + margem)
  super.update(dt);
  _tempo += dt;
  position.y = _yBase + sin(_tempo * 4) * 2;
}

// 4. FPS na tela
camera.viewport.add(FpsTextComponent(position: Vector2(270, 4)));""")],
pronto=["Você mediu em modo profile, não em debug", "Há uma tabela antes/depois com números reais", "Você achou a função mais cara no CPU Profiler", "O jogo mantém 60 FPS com pelo menos o dobro de ossos de antes"],
quiz=[
("Em que modo medir o desempenho?", ["debug", "profile", "qualquer um"], 1,
 "O debug é bem mais lento que o release; o profile é rápido e ainda permite o DevTools."),
("Quanto tempo cabe em um quadro a 60 FPS?", ["16,7 ms", "60 ms", "1 ms"], 0,
 "1000 ms ÷ 60 quadros ≈ 16,7 ms."),
("Por que position.addScaled(velocidade, dt) é melhor que position += velocidade * dt?", ["Fica mais preciso", "Não cria um Vector2 novo a cada quadro", "Funciona com gravidade"], 1,
 "Menos objetos criados é menos trabalho para o coletor de lixo."),
]
)

# ---------------------------------------------------------------- PARTE 4
aula(
id=13, parte=4, titulo="Publicar na web",
resumo="Build de release, WebAssembly, caminho base, tela de carregamento e publicação no itch.io ou na Vercel.",
usa=["Aulas 10 e 12"],
teoria=r"""
<p>A web é o jeito mais rápido de alguém jogar o seu jogo: um link e pronto. O build gera uma pasta <code>build/web</code> com arquivos estáticos, que qualquer hospedagem serve.</p>
<pre data-lang="text">flutter build web --release            # padrão
flutter build web --release --wasm     # WebAssembly: mais rápido nos navegadores que suportam
flutter build web --base-href /caramelo/   # quando o jogo fica numa subpasta</pre>
<h4>Onde publicar</h4>
<table class="tab"><thead><tr><th>Lugar</th><th>Como</th><th>Bom para</th></tr></thead><tbody>
<tr><td>itch.io</td><td>Compacte o <b>conteúdo</b> de <code>build/web</code> num .zip e envie como jogo HTML</td><td>Comunidade de jogos, game jams</td></tr>
<tr><td>Vercel</td><td>Suba <code>build/web</code> pelo painel, pela CLI ou por um repositório</td><td>Link próprio, deploy a cada push</td></tr>
<tr><td>GitHub Pages</td><td>Publique <code>build/web</code> com <code>--base-href /nome-do-repo/</code></td><td>Grátis junto do código</td></tr>
</tbody></table>
<h4>Cuidados</h4>
<ul>
<li><b>Tamanho:</b> o primeiro carregamento baixa o motor do Flutter (alguns MB). Mostre uma tela de carregamento no <code>web/index.html</code> e mantenha as imagens leves.</li>
<li><b>Tela cheia e proporção:</b> no itch.io, marque o botão de tela cheia e use um tamanho 16:9, como 960×540.</li>
<li><b>Som:</b> só depois do primeiro toque (Aula 10).</li>
<li><b>Teclado e toque:</b> na web o jogador pode estar num celular. Os controles de toque da Aula 7 precisam aparecer.</li>
</ul>
<p class="nota">O .zip do itch.io precisa ter o <code>index.html</code> na raiz. Compactar a pasta <code>web</code> inteira (com ela dentro) é o erro mais comum.</p>
""",
passos=[
"Rode <code>flutter build web --release</code> e abra <code>build/web</code> com um servidor local (<code>python3 -m http.server</code> dentro da pasta).",
"Teste também com <code>--wasm</code> e compare o tempo de carregamento.",
"Edite <code>web/index.html</code>: título do jogo, cor de fundo igual ao céu e um texto Carregando.",
"Publique no itch.io como rascunho (ou na Vercel) e jogue pelo celular.",
"Mande o link para dois colegas e anote o que eles estranharam.",
],
arquivos=[],
gabarito=[("web/index.html (trecho do body)", r"""<body style="background:#8FD3F0;margin:0">
  <div id="carregando" style="font:20px sans-serif;color:#0F1B2D;
       position:fixed;inset:0;display:grid;place-items:center">
    Carregando o Caramelo…
  </div>
  <script src="flutter_bootstrap.js" async></script>
</body>
<!-- O Flutter cobre o aviso quando desenha o primeiro quadro.
     Se o seu index.html for de outra versão, mantenha o script que ele já tem. -->""")],
pronto=["O jogo abre por um link público", "Funciona no celular com os botões de toque", "A tela de carregamento tem o nome do jogo", "Dois colegas jogaram e você anotou o retorno"],
quiz=[
("O jogo vai ficar em seusite.com/caramelo/. O que muda no build?", ["--wasm", "--base-href /caramelo/", "--release"], 1,
 "O base-href diz ao Flutter onde procurar os próprios arquivos."),
("O itch.io diz que não achou o index.html. Provável causa?", ["O zip tem a pasta web dentro, e não os arquivos na raiz", "Faltou --wasm", "O jogo é grande demais"], 0,
 "O index.html precisa estar na raiz do .zip."),
("Por que testar o jogo web num celular?", ["Muita gente abre links pelo celular, sem teclado", "Fica mais rápido", "O itch.io exige"], 0,
 "Sem os controles de toque, quem abre pelo celular não consegue jogar."),
]
)

aula(
id=14, parte=4, titulo="Android: ícone, assinatura e loja",
resumo="Tela cheia na horizontal, nome e ícone do app, chave de assinatura e o pacote .aab para a Play Store.",
usa=["Aula 7"],
teoria=r"""
<p>Para virar app no celular, o jogo precisa de identidade (nome, ícone, identificador único) e de uma <b>assinatura digital</b> que prova que as atualizações vêm de você.</p>
<h4>Tela cheia e horizontal</h4>
<pre data-lang="dart">Future&lt;void&gt; main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await Flame.device.fullScreen();
  await Flame.device.setLandscape();
  runApp(...);
}</pre>
<h4>Identidade do app</h4>
<ul>
<li><b>applicationId</b> em <code>android/app/build.gradle.kts</code>: um nome único e permanente, como <code>br.com.seunome.caramelocorre</code>. Depois de publicado, não muda mais.</li>
<li><b>Nome visível</b>: <code>android:label</code> no <code>AndroidManifest.xml</code>.</li>
<li><b>Ícone</b>: o pacote <code>flutter_launcher_icons</code> gera todos os tamanhos a partir de uma imagem de 1024×1024.</li>
</ul>
<h4>Assinatura</h4>
<p>A chave fica num arquivo <code>.jks</code> criado com o <code>keytool</code> (vem com o Java do Android Studio). As senhas ficam em <code>android/key.properties</code>, que <b>nunca vai para o GitHub</b>. Perdeu a chave? Sem o Play App Signing, não dá mais para atualizar o app.</p>
<h4>APK ou AAB</h4>
<ul>
<li><code>flutter build apk --release</code>: um arquivo para instalar direto no celular dos colegas.</li>
<li><code>flutter build appbundle</code>: o formato que a Play Store pede. Comece pelo teste interno, que libera o app para até 100 testadores por e-mail.</li>
</ul>
<p class="nota">A conta de desenvolvedor da Play Console tem uma taxa única. Para a turma, o APK compartilhado e o teste interno de uma conta da instituição costumam bastar.</p>
""",
passos=[
"Ponha tela cheia e horizontal no <code>main</code>.",
"Troque o <code>applicationId</code> e o <code>android:label</code>.",
"FAÇA: gere o ícone com <code>flutter_launcher_icons</code> (veja o gabarito).",
"Crie a chave com o <code>keytool</code>, o <code>key.properties</code>, e ligue a assinatura no <code>build.gradle.kts</code>.",
"Adicione <code>android/key.properties</code> e <code>*.jks</code> ao <code>.gitignore</code>.",
"Gere o APK, instale num celular e jogue. Se tiver conta, envie o .aab para o teste interno.",
],
arquivos=[("Terminal", r"""keytool -genkey -v -keystore ~/caramelo.jks -keyalg RSA -keysize 2048 \
        -validity 10000 -alias caramelo
"""), ("android/key.properties", r"""storePassword=SUA_SENHA
keyPassword=SUA_SENHA
keyAlias=caramelo
storeFile=/caminho/para/caramelo.jks
""")],
gabarito=[("pubspec.yaml (ícone)", r"""dev_dependencies:
  flutter_launcher_icons: any

flutter_launcher_icons:
  android: true
  ios: false
  image_path: "assets/icone.png"

# depois: dart run flutter_launcher_icons"""), ("android/app/build.gradle.kts (trechos)", r"""import java.util.Properties
import java.io.FileInputStream

val keystoreProperties = Properties()
val keystorePropertiesFile = rootProject.file("key.properties")
if (keystorePropertiesFile.exists()) {
    keystoreProperties.load(FileInputStream(keystorePropertiesFile))
}

android {
    // ...
    defaultConfig {
        applicationId = "br.com.seunome.caramelocorre"
        // ...
    }

    signingConfigs {
        create("release") {
            keyAlias = keystoreProperties["keyAlias"] as String
            keyPassword = keystoreProperties["keyPassword"] as String
            storeFile = keystoreProperties["storeFile"]?.let { file(it) }
            storePassword = keystoreProperties["storePassword"] as String
        }
    }
    buildTypes {
        release {
            signingConfig = signingConfigs.getByName("release")
        }
    }
}"""), (".gitignore (acrescentar)", r"""android/key.properties
*.jks""")],
pronto=["O app abre em tela cheia e na horizontal", "Nome e ícone são os do Caramelo Corre", "O APK de release instala e roda num celular", "key.properties e .jks estão fora do Git"],
quiz=[
("O que acontece se você trocar o applicationId depois de publicar?", ["Nada", "A loja trata como um app novo", "Só muda o ícone"], 1,
 "O applicationId é a identidade do app; trocar cria outro app."),
("Qual formato a Play Store pede?", [".apk", ".aab (app bundle)", ".zip"], 1,
 "A loja gera os APKs otimizados para cada aparelho a partir do .aab."),
("Por que key.properties fica fora do Git?", ["É grande demais", "Tem as senhas da chave de assinatura", "O Git não aceita .properties"], 1,
 "Com a chave e as senhas, qualquer um poderia assinar versões em seu nome."),
]
)

aula(
id=15, parte=4, titulo="Recordes, conquistas e ranking",
resumo="Salvar o recorde no aparelho com shared_preferences e ligar ranking e conquistas da loja com games_services.",
usa=["Aulas 6, 7 e 14", "Oficina Flutter 2 · recorde com Hive e ranking com Supabase"],
teoria=r"""
<p>Na Oficina 2 você salvou recordes com Hive e montou um ranking com Supabase. Aqui o foco é o que um jogo publicado costuma usar.</p>
<h4>Salvar no aparelho</h4>
<p>Para poucos valores (recorde, volume, fases liberadas), <code>shared_preferences</code> é o mais simples: chave e valor, funcionando no Android, no iOS e na web.</p>
<pre data-lang="dart">final prefs = await SharedPreferences.getInstance();
await prefs.setInt('recorde_ossos', 12);
final recorde = prefs.getInt('recorde_ossos') ?? 0;</pre>
<p>Centralize num repositório (<code>Recordes</code>): o resto do jogo não sabe onde nem como os dados ficam guardados, e trocar por Hive ou por um servidor depois muda um arquivo só.</p>
<h4>Serviços da loja</h4>
<p>Play Games (Android) e Game Center (iOS) oferecem <b>ranking</b> e <b>conquistas</b> prontos, com a tela do próprio sistema. O pacote <code>games_services</code> fala com os dois. Os IDs de cada ranking e conquista são criados na Play Console ou no App Store Connect.</p>
<pre data-lang="dart">await GamesServices.signIn();
await GamesServices.submitScore(score: Score(androidLeaderboardID: 'ID_DO_RANKING', value: ossos));
await GamesServices.unlock(achievement: Achievement(androidID: 'ID_DA_CONQUISTA'));</pre>
<p class="nota">A API do <code>games_services</code> muda entre versões: confira o exemplo no pub.dev da versão que você instalou. Na web, esses serviços não existem; use o ranking com Supabase da Oficina 2.</p>
<h4>Privacidade</h4>
<p>Recorde no aparelho não sai do celular. Ranking online envolve o nome do jogador: peça só um apelido, nunca e-mail ou nome completo de estudantes menores de idade.</p>
""",
passos=[
"Instale: <code>flutter pub add shared_preferences</code>.",
"Crie <code>lib/dados/recordes.dart</code>.",
"FAÇA: complete <code>salvarSeMelhor</code>.",
"No <code>PainelFim</code>, salve o resultado e mostre Novo recorde! quando for o caso.",
"Mostre o recorde no menu com um <code>FutureBuilder</code>.",
"Opcional (Android com Play Console): crie um ranking de ossos e envie o resultado com <code>games_services</code>.",
],
arquivos=[("lib/dados/recordes.dart", r"""import 'package:shared_preferences/shared_preferences.dart';

class Recordes {
  static const _chaveOssos = 'recorde_ossos';

  static Future<int> lerOssos() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getInt(_chaveOssos) ?? 0;
  }

  /// Salva se for melhor e devolve true quando bateu o recorde.
  static Future<bool> salvarSeMelhor(int ossos) async {
    // FAÇA
    return false;
  }
}
""")],
gabarito=[("lib/dados/recordes.dart", r"""  static Future<bool> salvarSeMelhor(int ossos) async {
    final prefs = await SharedPreferences.getInstance();
    final atual = prefs.getInt(_chaveOssos) ?? 0;
    if (ossos <= atual) return false;
    await prefs.setInt(_chaveOssos, ossos);
    return true;
  }"""), ("lib/telas/tela_menu.dart (recorde)", r"""FutureBuilder<int>(
  future: Recordes.lerOssos(),
  builder: (context, snap) => Text(
    'Recorde: ${snap.data ?? 0} ossos',
    style: const TextStyle(fontSize: 18),
  ),
),
// O menu precisa ser StatefulWidget e chamar setState(() {}) ao voltar do jogo,
// para o FutureBuilder ler o recorde novo."""), ("lib/telas/overlays.dart (PainelFim)", r"""FutureBuilder<bool>(
  future: Recordes.salvarSeMelhor(context.read<JogoCubit>().state.ossos),
  builder: (context, snap) => snap.data == true
      ? const Text('Novo recorde!', style: TextStyle(fontSize: 20, color: Colors.orange))
      : const SizedBox.shrink(),
),""")],
pronto=["O recorde continua salvo depois de fechar e abrir o jogo", "O menu mostra o recorde atual", "O fim de jogo avisa quando há recorde novo", "Só o arquivo Recordes sabe que existe shared_preferences"],
quiz=[
("Para guardar o recorde e o volume no aparelho, o que é mais simples?", ["shared_preferences", "Um servidor", "Um arquivo PNG"], 0,
 "Para poucos pares chave-valor, shared_preferences resolve em qualquer plataforma."),
("Onde se criam os IDs de ranking do Play Games?", ["No pubspec.yaml", "Na Play Console", "No código Dart"], 1,
 "Rankings e conquistas são configurados na Play Console, e o código só usa os IDs."),
("Num ranking online da turma, que dado pedir?", ["E-mail", "Só um apelido", "Nome completo e idade"], 1,
 "Peça o mínimo necessário; um apelido basta para o ranking."),
]
)

