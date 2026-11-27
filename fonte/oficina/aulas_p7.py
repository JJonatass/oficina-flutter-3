from aulas_p1p2 import aula

# ---------------------------------------------------------------- PARTE 7 · ACABAMENTO VISUAL
aula(
id=24, parte=7, titulo="Iluminação 2D",
resumo="A masmorra no escuro, com uma luz quente em volta do caramelo, tochas que tremulam e tiros que brilham, feita com camadas de desenho do próprio Flutter.",
usa=["Aulas 2, 9 e 21"],
teoria=r"""
<p>Luz é a melhoria visual que mais muda um jogo com pouco trabalho. A mesma sala com os mesmos sprites passa de "tela de teste" para "lugar perigoso" quando o fundo escurece e só o que importa fica iluminado.</p>
<h4>A ideia: um mapa de escuridão com furos</h4>
<ol>
<li>Uma camada cobre a tela com uma cor escura (a luz ambiente, por exemplo um azul quase preto).</li>
<li>Cada fonte de luz <b>apaga</b> um círculo nessa camada, com borda suave (gradiente radial e <code>BlendMode.dstOut</code>).</li>
<li>Por cima, cada luz soma um pouco da sua <b>cor</b> (<code>BlendMode.plus</code>): laranja nas tochas, azul nos tiros.</li>
</ol>
<p>O <code>canvas.saveLayer</code> isola a camada: o <code>dstOut</code> apaga só a escuridão, não o cenário embaixo.</p>
<pre data-lang="dart">canvas.saveLayer(area, Paint());
canvas.drawRect(area, Paint()..color = ambiente);               // escuridão
for (final l in luzes) {
  canvas.drawCircle(l.centro, l.raio, Paint()
    ..blendMode = BlendMode.dstOut
    ..shader = RadialGradient(colors: [Color(0xFFFFFFFF), Color(0x00FFFFFF)])
        .createShader(Rect.fromCircle(center: l.centro, radius: l.raio)));
}
canvas.restore();</pre>
<h4>Quem é luz?</h4>
<p>Um mixin <code>FonteDeLuz</code> marca qualquer componente que ilumina, com raio, cor e intensidade. A camada procura todos eles a cada quadro. Assim o caramelo, a tocha e o tiro viram luz com uma linha cada.</p>
<h4>Tremular</h4>
<p>Tocha de verdade não tem luz fixa. Varie o raio com duas ondas de frequências diferentes: <code>raio = 60 + sin(t × 7) × 3 + sin(t × 13) × 2</code>. Parece irregular sem precisar de sorteio a cada quadro.</p>
<p class="nota">Também dá para fazer luz num shader (Aula 9), passando as luzes como uniforms. A versão com canvas funciona igual em todas as plataformas e é mais fácil de depurar; comece por ela.</p>
""",
passos=[
"Crie <code>core_game/lib/src/luz.dart</code> com o mixin <code>FonteDeLuz</code> e o componente <code>CamadaLuz</code> e exporte no <code>core_game.dart</code>.",
"FAÇA: complete o <code>render</code> da <code>CamadaLuz</code> (escuridão, furos e cor somada).",
"Na masmorra, adicione a camada ao world com <code>priority</code> alta (acima de todos os personagens).",
"FAÇA: faça o caramelo (raio 90, cor quente), os tiros (raio 16, ciano) e as tochas (raio 60, laranja, tremulando) virarem luz.",
"Crie a componente <code>Tocha</code> lida do mapa (objetos de nome tocha).",
"Compare o FPS com e sem a camada, com 300 tiros na tela (Aula 12).",
],
arquivos=[("core_game/lib/src/luz.dart", r"""import 'dart:ui';

import 'package:flame/components.dart';
import 'package:flutter/painting.dart';

mixin FonteDeLuz on PositionComponent {
  double raioLuz = 60;
  Color corLuz = const Color(0xFFFFD08A);
  double intensidade = 1;     // 0 a 1
}

class CamadaLuz extends Component with HasGameReference {
  CamadaLuz({this.ambiente = const Color(0xE6080614)}) : super(priority: 100000);

  Color ambiente;

  @override
  void render(Canvas canvas) {
    final area = (game as dynamic).camera.visibleWorldRect as Rect;
    final luzes = game.descendants().whereType<FonteDeLuz>();

    // FAÇA 1: saveLayer, retângulo de escuridão, um furo dstOut por luz, restore
    // FAÇA 2: para cada luz, some a cor com BlendMode.plus (alfa ~0.25 × intensidade)
  }
}
"""), ("caramelo_masmorra/lib/cenario/tocha.dart", r"""import 'dart:math';
import 'dart:ui';

import 'package:core_game/core_game.dart';
import 'package:flame/components.dart';

class Tocha extends SpriteComponent with HasGameReference, FonteDeLuz {
  Tocha({required super.position}) : super(size: Vector2.all(16), anchor: Anchor.bottomCenter);

  double _t = Random().nextDouble() * 10;  // cada tocha começa num ponto da onda

  @override
  Future<void> onLoad() async {
    sprite = await Sprite.load('tiles.png', srcPosition: Vector2(48, 32), srcSize: Vector2.all(16));
    corLuz = const Color(0xFFFF8A33);
  }

  @override
  void update(double dt) {
    super.update(dt);
    _t += dt;
    // FAÇA: raioLuz tremulando entre ~55 e ~65
  }
}
""")],
gabarito=[("CamadaLuz.render", r"""  @override
  void render(Canvas canvas) {
    final area = (game as dynamic).camera.visibleWorldRect as Rect;
    final luzes = game.descendants().whereType<FonteDeLuz>().toList();

    canvas.saveLayer(area, Paint());
    canvas.drawRect(area, Paint()..color = ambiente);
    for (final l in luzes) {
      final c = l.absoluteCenter.toOffset();
      canvas.drawCircle(c, l.raioLuz, Paint()
        ..blendMode = BlendMode.dstOut
        ..shader = RadialGradient(colors: [
          Color.fromRGBO(255, 255, 255, l.intensidade),
          const Color(0x00FFFFFF),
        ]).createShader(Rect.fromCircle(center: c, radius: l.raioLuz)));
    }
    canvas.restore();

    for (final l in luzes) {
      final c = l.absoluteCenter.toOffset();
      canvas.drawCircle(c, l.raioLuz, Paint()
        ..blendMode = BlendMode.plus
        ..shader = RadialGradient(colors: [
          l.corLuz.withValues(alpha: 0.25 * l.intensidade),
          l.corLuz.withValues(alpha: 0),
        ]).createShader(Rect.fromCircle(center: c, radius: l.raioLuz)));
    }
  }
// Em versões antigas do Flutter, troque withValues(alpha: x) por withOpacity(x)."""), ("Tocha.update e uso", r"""  @override
  void update(double dt) {
    super.update(dt);
    _t += dt;
    raioLuz = 60 + sin(_t * 7) * 3 + sin(_t * 13) * 2;
  }

// Caramelo:  class CarameloTop ... with FonteDeLuz  ->  no onLoad: raioLuz = 90;
// Tiro:      class Tiro ... with FonteDeLuz       ->  raioLuz = 16; corLuz = Color(0xFF66DDFF);
// Jogo:      world.add(CamadaLuz());""")],
pronto=["A masmorra fica escura e só as áreas com luz aparecem", "As tochas tremulam e cada uma num ritmo", "Os tiros iluminam o caminho por onde passam", "Você mediu o FPS com e sem a camada de luz"],
quiz=[
("Para que serve o canvas.saveLayer na camada de luz?", ["Salvar a imagem em arquivo", "Isolar a escuridão, para o dstOut apagar só ela e não o cenário", "Deixar o desenho mais rápido"], 1,
 "Sem a camada isolada, o dstOut apagaria também o que já foi desenhado embaixo."),
("Qual BlendMode soma a cor da luz por cima da cena?", ["BlendMode.dstOut", "BlendMode.plus", "BlendMode.clear"], 1,
 "plus soma as cores, como luz de verdade; dstOut só abre o buraco."),
("Por que usar duas ondas com frequências diferentes para a tocha?", ["Para parecer irregular sem sortear a cada quadro", "Porque sin() sozinho não funciona", "Para economizar memória"], 0,
 "A soma de ondas com frequências diferentes não se repete de um jeito fácil de notar."),
]
)

aula(
id=25, parte=7, titulo="Profundidade, sombras e cenário vivo",
resumo="Paredes com topo e face, camada de frente que cobre o caramelo, sombras sob os personagens e variação no piso para a sala não parecer repetida.",
usa=["Aulas 17 e 24"],
teoria=r"""
<p>Visto de cima, um cenário chapado parece um tabuleiro. Três truques de desenho dão volume sem 3D.</p>
<h4>1. Paredes com topo e face</h4>
<p>Cada parede vira dois blocos: o <b>topo</b> (mais claro, onde bate a luz) e a <b>face</b> (mais escura, o lado que o jogador vê). No Tiled, isso é só uma camada a mais. A face fica embaixo do topo e projeta uma <b>sombra</b> no chão: uma faixa escura e borrada de poucos pixels.</p>
<h4>2. Camada de frente</h4>
<p>Quando o caramelo passa atrás de uma parede, a parte de cima da parede deve cobri-lo. No Tiled, crie a camada <b>frente</b> com o topo das paredes e das árvores. No jogo, ela é desenhada com prioridade acima dos personagens:</p>
<pre data-lang="dart">final frente = mapa.tileMap.getLayer&lt;TileLayer&gt;('frente');
frente?.visible = false;            // não desenha junto do mapa
world.add(CamadaFrente(mapa));      // desenha só essa camada, com priority alta</pre>
<h4>3. Sombras sob os personagens</h4>
<p>Uma elipse escura e semitransparente sob os pés "cola" o personagem no chão. No pombo, que voa, a sombra fica mais longe e menor: o jogador entende a altura sem ninguém explicar.</p>
<h4>Cenário vivo</h4>
<ul>
<li><b>Variação:</b> 3 ou 4 versões do bloco de piso, sorteadas com peso (a comum sai mais). Desenhe as variações no <b>modo Blocos</b> do <a href="https://claude.ai/artifact/6pjEZXtJ4KGoUDuiYbRshS">Ateliê de Sprites</a>, com a prévia comparando um bloco ao lado do outro. Os <b>Wang sets</b> do Tiled fazem os cantos das paredes se encaixarem sozinhos.</li>
<li><b>Decoração:</b> ossadas, teias, poças, rachaduras, sem colisão. Use pouco e longe do caminho principal.</li>
<li><b>Movimento parado:</b> bandeiras, poeira, água. Cenário que se mexe um pouco parece vivo.</li>
</ul>
<p class="nota">Leitura vem antes de beleza: o jogador precisa distinguir num relance chão, parede, inimigo e item. Decoração nunca pode ter a cor dos inimigos.</p>
""",
passos=[
"No Tiled, separe as paredes em topo e face e crie a camada <code>frente</code>.",
"FAÇA: crie a <code>CamadaFrente</code>, que desenha só a camada frente acima dos personagens.",
"FAÇA: crie o componente <code>Sombra</code> e coloque como filho do caramelo, dos gatos e dos pombos.",
"Crie 3 variações do piso e sorteie com peso na montagem das salas (Aula 20).",
"Espalhe decoração sem colisão (no máximo 4 por sala) e confira que nada se confunde com inimigo ou item.",
"Tire um print antes e outro depois e compare.",
],
arquivos=[("core_game/lib/src/sombra.dart", r"""import 'package:flame/components.dart';
import 'package:flutter/painting.dart';

/// Elipse escura sob os pés. altura = distância do chão (pombos voam).
class Sombra extends PositionComponent with HasAncestor<PositionComponent> {
  Sombra({this.largura = 12, this.altura = 0}) : super(priority: -1);

  final double largura;
  double altura;

  @override
  void render(Canvas canvas) {
    // FAÇA: elipse centrada embaixo do pai; quanto mais alto, menor e mais clara
  }
}
"""), ("caramelo_masmorra/lib/cenario/camada_frente.dart", r"""import 'dart:ui';

import 'package:flame/components.dart';
import 'package:flame_tiled/flame_tiled.dart';

class CamadaFrente extends Component {
  CamadaFrente(this.mapa) : super(priority: 50000);  // acima dos personagens, abaixo da luz
  final TiledComponent mapa;

  @override
  void render(Canvas canvas) {
    // FAÇA: mostre a camada 'frente', desenhe o mapa e esconda de novo
  }
}
""")],
gabarito=[("Sombra.render", r"""  @override
  void render(Canvas canvas) {
    final pai = parent as PositionComponent;
    final escala = (1 - altura / 40).clamp(0.4, 1.0);
    final w = largura * escala, h = w * 0.35;
    final centro = Offset(pai.size.x / 2, pai.size.y + altura - 1);
    canvas.drawOval(
      Rect.fromCenter(center: centro, width: w, height: h),
      Paint()..color = Color.fromRGBO(0, 0, 0, 0.45 * escala),
    );
  }
// Uso: caramelo.add(Sombra());  pombo.add(Sombra(altura: 10));"""), ("CamadaFrente.render", r"""  @override
  void render(Canvas canvas) {
    final frente = mapa.tileMap.getLayer<TileLayer>('frente');
    final fundo = mapa.tileMap.map.layers.where((l) => l.name != 'frente').toList();
    if (frente == null) return;
    for (final l in fundo) { l.visible = false; }
    frente.visible = true;
    mapa.tileMap.render(canvas);
    frente.visible = false;
    for (final l in fundo) { l.visible = true; }
  }
// Mais simples e mais rápido para mapas grandes: dois .tmx (bairro.tmx e bairro_frente.tmx)
// e dois TiledComponent, o segundo com priority alta.""")],
pronto=["Paredes têm topo, face e sombra no chão", "O caramelo some atrás do topo das paredes e aparece na frente da base", "Todos os personagens têm sombra; a do pombo mostra que ele voa", "O piso tem variação e a decoração não confunde a leitura"],
quiz=[
("Por que a face da parede é mais escura que o topo?", ["Para gastar menos tinta", "A luz vem de cima: o topo recebe mais luz que o lado", "Para esconder erros"], 1,
 "Topo claro e face escura dão a sensação de altura com uma regra só."),
("O caramelo passa atrás de uma parede e continua aparecendo por cima dela. O que falta?", ["Uma sombra", "A camada frente desenhada acima dos personagens", "Mais luz"], 1,
 "O topo das paredes precisa ser desenhado depois dos personagens."),
("Como mostrar que o pombo está voando?", ["Deixar o sprite maior", "A sombra fica longe e menor embaixo dele", "Mudar a cor do pombo"], 1,
 "A distância entre o sprite e a sombra é lida como altura."),
]
)

aula(
id=26, parte=7, titulo="Brilho, rastros e cor",
resumo="Halo em volta do que é claro, rastro atrás dos tiros, poeira no ar e um ajuste de cor final no shader de tela.",
usa=["Aulas 9, 11 e 24"],
teoria=r"""
<p>Depois da luz e das sombras, os últimos detalhes são os que fazem a tela "brilhar". São efeitos pequenos e baratos.</p>
<h4>Brilho (bloom) barato</h4>
<p>Um bloom de verdade borra a tela inteira e pesa no celular. O truque usado em muitos jogos 2D: desenhar um <b>halo</b> só atrás do que deve brilhar. Um círculo com gradiente radial e <code>BlendMode.plus</code>, um pouco maior que o tiro, já dá o efeito.</p>
<h4>Rastros</h4>
<p>Guarde as últimas posições do tiro numa fila curta (6 posições) e desenhe uma linha que vai ficando transparente. O olho entende a direção e a velocidade na hora.</p>
<h4>Poeira no ar</h4>
<p>Um <code>ParticleSystemComponent</code> que gera, sem parar, poucas partículas lentas perto do caramelo. Com a camada de luz da Aula 24, elas só aparecem onde há luz, como poeira num raio de sol.</p>
<h4>Ajuste de cor no shader</h4>
<p>O shader de tela da Aula 9 ganha dois uniforms: <b>saturação</b> e <b>contraste</b>. Cada parte do jogo pode ter seu clima: bairro mais quente e saturado, masmorra mais fria. No dano, a saturação cai por um instante, o que reforça o impacto.</p>
<pre data-lang="glsl">float cinza = dot(cor.rgb, vec3(0.299, 0.587, 0.114));
cor.rgb = mix(vec3(cinza), cor.rgb, uSaturacao);      // 0 = preto e branco
cor.rgb = (cor.rgb - 0.5) * uContraste + 0.5;</pre>
<p class="nota">Cada efeito sozinho parece pouco. Desligue todos e ligue um por um: é assim que se decide o que fica e com que força.</p>
""",
passos=[
"FAÇA: crie o componente <code>Halo</code> e coloque nos tiros e nos ossos.",
"FAÇA: crie o <code>Rastro</code>, que desenha as últimas 6 posições do pai.",
"Adicione a poeira ambiente em volta do caramelo (4 partículas por segundo, vida de 2 s).",
"Acrescente <code>uSaturacao</code> e <code>uContraste</code> ao <code>tela.frag</code> e ao <code>EfeitoTela</code>.",
"No dano, derrube a saturação para 0,3 e volte a 1 em meio segundo.",
"Monte uma tela de opções com a chave Efeitos visuais (liga e desliga halo, rastro e poeira) para celulares fracos.",
],
arquivos=[("core_game/lib/src/brilho.dart", r"""import 'dart:collection';
import 'dart:ui';

import 'package:flame/components.dart';
import 'package:flutter/painting.dart';

class Halo extends PositionComponent {
  Halo({this.raio = 10, this.cor = const Color(0xFF66DDFF)}) : super(priority: -1);
  final double raio;
  final Color cor;

  @override
  void render(Canvas canvas) {
    // FAÇA: círculo com gradiente radial e BlendMode.plus no centro do pai
  }
}

class Rastro extends Component with ParentIsA<PositionComponent> {
  Rastro({this.cor = const Color(0xFF66DDFF), this.tamanho = 6});
  final Color cor;
  final int tamanho;
  final _pontos = Queue<Offset>();

  @override
  void update(double dt) {
    // FAÇA: guarde parent.absoluteCenter; mantenha só as últimas [tamanho]
  }

  @override
  void render(Canvas canvas) {
    // Cuidado: o canvas está no espaço do pai. Converta com parent.absoluteToLocal.
    // FAÇA: linhas entre os pontos, cada vez mais transparentes
  }
}
""")],
gabarito=[("Halo e Rastro", r"""// Halo.render
  @override
  void render(Canvas canvas) {
    final pai = parent! as PositionComponent;
    final c = Offset(pai.size.x / 2, pai.size.y / 2);
    canvas.drawCircle(c, raio, Paint()
      ..blendMode = BlendMode.plus
      ..shader = RadialGradient(colors: [cor.withValues(alpha: 0.55), cor.withValues(alpha: 0)])
          .createShader(Rect.fromCircle(center: c, radius: raio)));
  }

// Rastro
  @override
  void update(double dt) {
    _pontos.addFirst(parent.absoluteCenter.toOffset());
    while (_pontos.length > tamanho) { _pontos.removeLast(); }
  }

  @override
  void render(Canvas canvas) {
    final pts = _pontos.map((p) => parent.absoluteToLocal(Vector2(p.dx, p.dy)).toOffset()).toList();
    for (var i = 0; i < pts.length - 1; i++) {
      final a = 1 - i / pts.length;
      canvas.drawLine(pts[i], pts[i + 1], Paint()
        ..color = cor.withValues(alpha: 0.6 * a)
        ..strokeWidth = 2 * a);
    }
  }
// Um tiro do pool (Aula 21) precisa limpar _pontos em reiniciar()."""), ("tela.frag (acréscimos)", r"""uniform vec2 uTamanho;     // 0, 1
uniform float uDano;       // 2
uniform float uSaturacao;  // 3
uniform float uContraste;  // 4
uniform sampler2D uImagem;

// depois da vinheta e antes do clarão de dano:
float cinza = dot(cor.rgb, vec3(0.299, 0.587, 0.114));
cor.rgb = mix(vec3(cinza), cor.rgb, uSaturacao);
cor.rgb = clamp((cor.rgb - 0.5) * uContraste + 0.5, 0.0, 1.0);

// EfeitoTela: ..setFloat(3, saturacao)..setFloat(4, contraste)""")],
pronto=["Tiros e ossos têm halo e os tiros deixam rastro", "Há poeira no ar só onde há luz", "Saturação e contraste mudam pelo shader, e o dano tira a cor por um instante", "A opção Efeitos visuais desliga os extras e o FPS sobe"],
quiz=[
("Por que desenhar um halo atrás do tiro em vez de borrar a tela toda?", ["Fica bem mais barato e o efeito é quase o mesmo", "O Flutter não sabe borrar", "Para o tiro ficar maior"], 0,
 "O bloom de tela inteira processa todos os pixels; o halo só onde precisa."),
("uSaturacao = 0 deixa a imagem como?", ["Mais colorida", "Em tons de cinza", "Toda preta"], 1,
 "Saturação zero mistura tudo para o cinza de mesma luminosidade."),
("Por que oferecer uma chave para desligar efeitos?", ["Por exigência da loja", "Celulares fracos podem rodar o jogo liso sem os extras", "Para esconder bugs"], 1,
 "Efeitos são opcionais; jogar sem engasgos não é."),
]
)

aula(
id=27, parte=7, titulo="Ateliê: redesenhe os sprites",
resumo="Desafio de arte: a turma pega os sprites da Oficina 2 ampliados para 48×48 e redesenha cada posição no Ateliê de Sprites, até virar animação pronta para a Flame.",
usa=["Aulas 3 e 24 a 26"],
teoria=r"""
<p>Os sprites da oficina têm 16×16 pixels: o caramelo inteiro cabe em 256 pixels. Em 48×48 são 2.304, nove vezes mais espaço para olhos, orelhas, pelagem e animações mais suaves. A base já existe: os mesmos sprites da Oficina 2, ampliados. <b>O desafio desta aula é melhorá-los.</b></p>
<h4>Por que 48 e não 32 ou 64?</h4>
<ul>
<li><b>É 3× 16.</b> Mapas, grade e proporções da oficina continuam valendo: tudo multiplica por 3.</li>
<li><b>Fecha com telas comuns.</b> 960×540 (3× 320×180) cabe exatamente 2 vezes numa tela Full HD, sem pixel deformado.</li>
<li><b>Ainda é pixel art.</b> Dá para desenhar à mão; um aluno anima um personagem em uma ou duas aulas.</li>
</ul>
<h4>A base ampliada</h4>
<p>A ampliação usa o algoritmo Scale3x, que arredonda as diagonais mas <b>não cria detalhe nenhum</b>: o caramelo continua com os traços de 16×16. É o ponto de partida, não o fim.</p>
<h4>O Ateliê de Sprites</h4>
<p>O <a href="https://claude.ai/artifact/6pjEZXtJ4KGoUDuiYbRshS">Ateliê de Sprites</a> é a ferramenta da oficina para essa tarefa. Ele abre com o caramelo da Oficina 2 já carregado e organiza o trabalho como num estúdio de animação:</p>
<ul>
<li><b>Um quadro por posição.</b> Cada animação (parado, andar, correr, pular, atacar, dano) é uma fila de quadros, e cada quadro é desenhado à parte.</li>
<li><b>Papel vegetal.</b> O quadro anterior aparece em vermelho clarinho e o próximo em azul, por baixo do atual, para cada posição encaixar na seguinte.</li>
<li><b>Chão e centro.</b> Duas linhas-guia mostram onde ficam os pés e o meio do corpo. Com os pés sempre no chão, o personagem não "pula" sozinho entre os quadros. Os botões de empurrar ajustam o desenho inteiro pixel a pixel.</li>
<li><b>Prévia tocando.</b> A animação roda ao lado enquanto você desenha, na velocidade escolhida, e pode andar pela tela para conferir a corrida.</li>
<li><b>Biblioteca da Oficina 2.</b> Todos os sprites da oficina, já ampliados, para importar como base.</li>
<li><b>Exportar para a Flame.</b> Gera a folha com todas as animações (uma por linha), um JSON e o código Dart que monta o <code>SpriteAnimationGroupComponent</code>.</li>
</ul>
<h4>Modo Blocos: o cenário</h4>
<p>Para grama, terra, tijolo, pedra e água, crie um projeto novo com o modelo <b>Blocos da Oficina 2</b>. Os 24 blocos ampliados aparecem numa grade, cada um com o número que o Tiled usa.</p>
<ul>
<li><b>Desenho contínuo nas bordas:</b> o que sai por um lado do bloco entra pelo outro, e a textura emenda sem costura quando o bloco se repete.</li>
<li><b>Ver emendas:</b> desloca a vista em meio bloco e põe as bordas no meio da tela, para você corrigir a costura desenhando direto sobre ela.</li>
<li><b>Prévia repetida:</b> mostra o bloco 3×3, ou alternado com outro (grama ao lado de terra, por exemplo).</li>
<li><b>Nome e sólido:</b> cada bloco ganha um nome e a marcação de sólido. Os dois vão para o arquivo <code>.tsx</code> que o Tiled abre direto, e o código exportado cria as paredes da fase a partir dos blocos sólidos.</li>
</ul>
<h4>Como redesenhar bem</h4>
<ol>
<li><b>Silhueta primeiro.</b> Redesenhe o contorno na nova resolução. Se a silhueta preta já diz "é o caramelo", o resto é detalhe.</li>
<li><b>Paleta da turma.</b> 3 ou 4 tons por material (pelo, focinho, coleira), definidos juntos e usados por todos. Assim os sprites de grupos diferentes combinam.</li>
<li><b>Luz de cima.</b> Clareie as bordas de cima e escureça as de baixo. As ferramentas Clarear e Escurecer do Ateliê puxam a cor para o amarelo e para o roxo, como fazem os pixel artists.</li>
<li><b>Mais quadros.</b> A corrida passa de 4 para 6 quadros, o pulo ganha 3 (subindo, no alto, caindo) e o personagem ganha ataque e dano.</li>
<li><b>Teste no jogo cedo.</b> Exporte uma versão ainda feia e coloque no jogo. Ver o personagem andando no cenário mostra o que precisa melhorar.</li>
</ol>
<p class="nota">Arte de pacotes prontos também vale (Kenney, itch.io), com licença para jogos e crédito quando pedido. Só não misture estilos muito diferentes no mesmo jogo.</p>
""",
passos=[
"Em turma, definam a paleta: 3 ou 4 tons para o pelo do caramelo, o focinho, o contorno, o gato e o pombo. Ponham as cores na paleta do Ateliê e salvem o projeto para todos usarem o mesmo.",
"Dividam o trabalho por grupo: caramelo (parado, andar, correr), caramelo (pular, atacar, dano), gato, pombo, ossos e coração, e um grupo para os blocos de cenário no modo Blocos.",
"FAÇA: no Ateliê, importe a base da Biblioteca da Oficina 2 e redesenhe cada quadro por cima: silhueta, cores da paleta, luz e sombra.",
"FAÇA: complete os quadros que faltam (corrida de 6, pulo de 3, ataque de 4, dano de 1), conferindo com o papel vegetal e mantendo os pés no chão.",
"Exporte o pacote para a Flame, copie a folha para <code>assets/images/</code> e troque o carregamento do caramelo pelo código gerado.",
"Mostrem os sprites para a turma num painel antes/depois e votem no que mais melhorou.",
],
arquivos=[("Lista de quadros (contrato com o código)", r"""caramelo   parado 2 · andar 4 · correr 6 · pular 3 (subindo, no alto, caindo) · atacar 4 · dano 1
blocos     os 24 da Oficina 2 (modo Blocos), grama/terra/pedra/tijolo/madeira marcados como sólidos
gato       andar 4 · alerta 1 · ataque 3
pombo      voar 4
osso       brilho 6
coracao    1
Todos em quadros de 48×48, pés na linha do chão do Ateliê, olhando para a direita.
""")],
gabarito=[("Usar o código exportado pelo Ateliê", r"""// caramelo.dart veio no pacote exportado; caramelo.png em assets/images/
import 'caramelo.dart';

class Caramelo extends SpriteAnimationGroupComponent<EstadoCaramelo> ... {
  @override
  Future<void> onLoad() async {
    animations = await carregarCaramelo();
    current = EstadoCaramelo.parado;
    // ...
  }
}
// O enum EstadoCaramelo agora tem as animações do Ateliê:
// parado, andar, correr, pular, atacar, dano.
// Ajuste o update do caramelo para escolher entre elas.""")],
baixar="sprites48",
pronto=["A turma definiu e usou uma paleta comum", "Cada quadro foi redesenhado por cima da base, não só ampliado", "As animações têm os quadros da lista, com os pés no chão", "O caramelo redesenhado roda no jogo pelo código exportado do Ateliê"],
quiz=[
("Por que 48×48 combina com a oficina?", ["É o máximo que o Flutter aceita", "É 3× 16: grade e proporções continuam valendo", "É o padrão da Play Store"], 1,
 "Tudo multiplica por 3, e 960×540 cabe exato em Full HD."),
("Para que serve o papel vegetal no Ateliê?", ["Deixar o desenho mais claro", "Ver o quadro anterior e o próximo por baixo e encaixar as posições", "Exportar mais rápido"], 1,
 "Ver os vizinhos é o que deixa a animação contínua."),
("O personagem parece pular sozinho quando a animação toca. Provável causa?", ["Os pés não estão na mesma linha em todos os quadros", "Poucas cores", "A prévia está lenta"], 0,
 "Com os pés sempre na linha do chão, o corpo pode se mexer sem o personagem flutuar."),
]
)

aula(
id=28, parte=7, titulo="Ateliê de Mapas: monte as fases",
resumo="Montar as fases com os blocos redesenhados, em camadas, com objetos e paredes automáticas, testar jogando ali mesmo e exportar o .tmx para a Flame.",
usa=["Aulas 17, 25 e 27"],
teoria=r"""
<p>Com os blocos redesenhados no modo Blocos (Aula 27), falta montar as fases. O <a href="https://claude.ai/artifact/2aNGpoADLJKoHHPBZN6LnZ">Ateliê de Mapas</a> é o editor de fases da oficina: abre no navegador, usa os blocos da turma e salva no formato do Tiled (<code>.tmx</code>), então o que sai dele abre no Tiled e roda com o <code>flame_tiled</code>.</p>
<h4>Camadas</h4>
<table class="tab"><thead><tr><th>Camada</th><th>Para quê</th><th>Colide?</th></tr></thead><tbody>
<tr><td>Fundo</td><td>Chão do top-down, decoração atrás do caramelo</td><td>Não</td></tr>
<tr><td>Blocos</td><td>Chão e paredes da plataforma, muros do bairro</td><td>Sim, os blocos marcados como sólidos</td></tr>
<tr><td>Frente</td><td>Copas de árvore, topo de parede: fica por cima do caramelo (Aula 25)</td><td>Não</td></tr>
<tr><td>Objetos</td><td>Início, chegada, ossos, osso dourado, gato, pombo, tocha</td><td>Cada objeto vira um componente no jogo</td></tr>
</tbody></table>
<p>A colisão sai dos blocos: quem marcou "sólido" no Ateliê de Sprites decidiu onde o caramelo pisa. Ninguém desenha retângulo de parede à mão.</p>
<h4>Testar cedo, testar sempre</h4>
<p>O botão <b>Testar fase</b> solta o caramelo no mapa, no modo plataforma (gravidade, pulo com tempo de coiote) ou top-down (8 direções). A física usa os mesmos números em blocos da Aula 29 (velocidade de 5,625 blocos/s, pulo de 16,25), então o que dá para pular no teste dá para pular no jogo. Água e espinhos tiram vida, e cair no buraco também.</p>
<h4>Desenho de fase em 4 regras</h4>
<ol>
<li><b>Ensine sem texto.</b> A primeira vez que um perigo aparece, ele aparece num lugar seguro, onde errar custa pouco.</li>
<li><b>Ritmo:</b> desafio, descanso, desafio maior. Uma fase sem pausas cansa; uma sem desafios entedia.</li>
<li><b>Ossos mostram o caminho.</b> Uma fileira de ossos sobre um buraco diz "dá para pular aqui".</li>
<li><b>Um segredo por fase:</b> um osso dourado num canto que só quem explora encontra.</li>
</ol>
<h4>Mapas da Oficina 2</h4>
<p>O Ateliê de Mapas abre os <code>.tmx</code> de 16×16 da Oficina 2 e converte para o tamanho dos blocos carregados (16 × 3 = 48), com os objetos no lugar certo. As fases antigas viram ponto de partida.</p>
<p class="nota">O pacote exportado traz a fase (.tmx), o tileset (.tsx e .png) e uma função <code>montarFase</code> em Dart que cria as paredes dos blocos sólidos e chama o seu código para cada objeto.</p>
""",
passos=[
"No Ateliê de Mapas, use <b>Trocar blocos</b> e carregue o pacote .zip de blocos que a turma exportou na Aula 27.",
"Crie uma fase com o modelo Plataforma e redesenhe: 3 trechos com ritmo desafio, descanso, desafio maior.",
"FAÇA: use as 4 regras de desenho de fase: um perigo apresentado em lugar seguro, ossos mostrando os pulos e um osso dourado escondido.",
"Teste a fase a cada mudança grande. Se um pulo não dá, mude a fase, não a física.",
"Monte também um bairro com o modelo Top-down, usando a camada Frente para as copas das árvores.",
"FAÇA: exporte o pacote e ligue a fase ao jogo com a função <code>montarFase</code>, criando os componentes de cada objeto.",
],
arquivos=[("lib/caramelo_game.dart (onLoad, usando o código exportado)", r"""import 'fases/fase1_fase.dart';

@override
Future<void> onLoad() async {
  await montarFase(
    world,
    parede: (pos, tam) => Plataforma(position: pos, size: tam),
    objeto: (tipo, pos, props) {
      // FAÇA: crie o componente certo para cada tipo
      // inicio -> posição do caramelo; osso/dourado -> Osso; gato -> Gato(distancia: props['distancia'])
      // fim -> bandeira de chegada; tocha -> Tocha (Aula 24)
    },
  );
}
""")],
gabarito=[("objeto: (tipo, pos, props)", r"""    objeto: (tipo, pos, props) {
      switch (tipo) {
        case 'inicio':
          caramelo.position.setFrom(pos);   // os pontos vêm nos pés
        case 'osso':
        case 'dourado':
          world.add(Osso(position: pos - Vector2.all(bloco / 2)));
        case 'gato':
          world.add(Gato(position: pos, distancia: (props['distancia'] as num?)?.toDouble() ?? b(3)));
        case 'pombo':
          world.add(Pombo(position: pos));
        case 'fim':
          world.add(Chegada(position: pos, size: Vector2(bloco, bloco * 2)));
        case 'tocha':
          world.add(Tocha(position: pos));
      }
    },
// As distâncias dos inimigos já saem em pixels no .tmx (blocos × tamanho do bloco).""")],
pronto=["A fase usa os blocos redesenhados pela turma", "O teste no Ateliê passa do início à chegada sem pulos impossíveis", "Há um perigo apresentado em lugar seguro e um osso dourado escondido", "A fase exportada roda no jogo com paredes e objetos criados pela montarFase"],
quiz=[
("Em qual camada fica o chão que o caramelo pisa na plataforma?", ["Fundo", "Blocos", "Frente"], 1,
 "Só a camada Blocos colide, e só nos blocos marcados como sólidos."),
("Onde vai a copa de uma árvore que deve cobrir o caramelo quando ele passa embaixo?", ["Fundo", "Blocos", "Frente"], 2,
 "A camada Frente é desenhada por cima dos personagens."),
("O teste mostra que um pulo é impossível. O que mudar?", ["A gravidade do jogo", "A fase", "O tamanho do bloco"], 1,
 "A física é a mesma em todas as fases; quem se ajusta é o desenho da fase."),
]
)

aula(
id=29, parte=7, titulo="Migrar o jogo para 48×48",
resumo="Tirar os números mágicos do código, trocar a resolução virtual para 960×540 e converter mapas e física sem quebrar o que já funciona.",
usa=["Aulas 4, 8, 17 e 27"],
teoria=r"""
<p>Trocar 16 por 48 parece só mudar um número, mas ele está espalhado pelo código: tamanho dos sprites, hitboxes, velocidade, gravidade, força do pulo, raio do ímã, distância de percepção dos gatos, posição dos objetos no mapa. A migração segura tem um princípio: <b>medir tudo em blocos</b>.</p>
<h4>Unidade de bloco</h4>
<p>Em vez de "90 pixels por segundo", pense "5,625 blocos por segundo". Uma constante no núcleo converte:</p>
<pre data-lang="dart">// core_game/lib/src/escala.dart
const double bloco = 48;            // era 16
double b(double blocos) =&gt; blocos * bloco;

static final velocidadeMax = b(5.625);   // era 90 px/s
static final gravidade    = b(37.5);   // era 600 px/s²
static final forcaPulo    = b(16.25);  // era 260 px/s</pre>
<p>Feito isso, o jogo inteiro muda de escala trocando <b>uma</b> linha. É o mesmo princípio do núcleo da Aula 16: um lugar só para cada decisão.</p>
<h4>Resolução virtual</h4>
<p><code>CameraComponent.withFixedResolution(width: 960, height: 540)</code>. O jogador continua vendo 20 × 11,25 blocos, como antes. Numa tela Full HD, cada pixel do sprite vira 2×2 pixels da tela, sem deformar.</p>
<h4>Mapas do Tiled</h4>
<p>O tileset novo vem do modo Blocos do Ateliê (Aula 27): a folha .png e o .tsx, já com as propriedades nome e sólido. Os blocos mudam quando você troca o tileset, mas os <b>objetos</b> (caramelo, gatos, tochas, paredes) estão gravados em pixels. Um script multiplica por 3 o x, o y, a largura e a altura de cada objeto e o tamanho de bloco do mapa.</p>
<h4>Testes como rede de segurança</h4>
<p>Os testes da Aula 8 e das Partes 5 e 6 usam pixels em vários lugares. Converta os testes para blocos <b>primeiro</b>, veja todos passarem em 16, troque para 48 e rode de novo. Se algo quebrar, o teste aponta onde.</p>
<p class="nota">Migre um jogo por vez, começando pela masmorra (menos objetos de mapa). Mantenha a versão 16×16 num branch do Git até a de 48 estar inteira.</p>
""",
passos=[
"Crie um branch <code>arte-48</code> no Git antes de mexer.",
"FAÇA: crie <code>escala.dart</code> no núcleo e troque todos os números de pixel do caramelo, dos inimigos, dos tiros e da IA por <code>b(...)</code>. Com <code>bloco = 16</code>, o jogo deve continuar idêntico.",
"Converta os testes para blocos e veja todos passarem.",
"Troque <code>bloco</code> para 48, a resolução virtual para 960×540 e os sprites pelos da Aula 27.",
"Rode o script de conversão nos mapas .tmx e troque o tileset pelo de 48×48.",
"Rode os testes, jogue as três partes e meça o FPS no celular (Aula 12). Só então junte o branch.",
],
arquivos=[("core_game/lib/src/escala.dart", r"""/// Tamanho de um bloco em pixels. Mude aqui para mudar a escala do jogo inteiro.
const double bloco = 16;   // FAÇA: depois da conversão, troque para 48

/// Converte blocos em pixels.
double b(double blocos) => blocos * bloco;

/// Resolução virtual: 20 × 11,25 blocos.
final double larguraTela = b(20);
final double alturaTela = b(11.25);
"""), ("tools/converter_tmx.py", r"""# Uso: python3 tools/converter_tmx.py assets/tiles/bairro.tmx 3
import sys
import xml.etree.ElementTree as ET

caminho, fator = sys.argv[1], float(sys.argv[2])
arvore = ET.parse(caminho)
mapa = arvore.getroot()

for chave in ('tilewidth', 'tileheight'):
    mapa.set(chave, str(int(int(mapa.get(chave)) * fator)))

for obj in mapa.iter('object'):
    for chave in ('x', 'y', 'width', 'height'):
        if obj.get(chave) is not None:
            obj.set(chave, str(float(obj.get(chave)) * fator))

arvore.write(caminho.replace('.tmx', '_48.tmx'), encoding='UTF-8', xml_declaration=True)
print('ok: troque também o tileset (.tsx) para os blocos de 48×48')
""")],
gabarito=[("Caramelo em blocos (plataforma)", r"""import 'package:core_game/core_game.dart';

class Caramelo extends SpriteAnimationGroupComponent<EstadoCaramelo> ... {
  Caramelo({required super.position})
      : super(size: Vector2.all(bloco), anchor: Anchor.bottomCenter, priority: 10);

  static final gravidade = b(37.5);
  static final velocidadeMax = b(5.625);
  static final forcaPulo = b(16.25);

  // hitbox proporcional
  add(RectangleHitbox(position: Vector2.all(b(0.125)), size: Vector2(b(0.75), b(0.875))));

  // pouso: tolerância de meio bloco
  if (position.y - topo < b(0.5)) { ... }
}

// Jogo
CarameloGame() : super(camera: CameraComponent.withFixedResolution(
    width: larguraTela, height: alturaTela));"""), ("Testes em blocos", r"""testWithFlameGame('patrulha anda 0,94 bloco em meio segundo', (game) async {
  final e = EntidadeTeste(position: Vector2(b(6.25), 0), size: Vector2.all(bloco),
      behaviors: [PatrulhaBehavior(distancia: b(1.875), velocidade: b(1.875))]);
  game.world.add(e);
  await game.ready();
  game.update(0.5);
  expect(e.position.x, closeTo(b(6.25) + b(0.9375), 0.01));
});
// Passa com bloco = 16 e continua passando com bloco = 48.""")],
pronto=["Com bloco = 16 o jogo ficou idêntico depois da troca para b(...)", "Os testes usam blocos e passam em 16 e em 48", "Os três jogos rodam em 960×540 com os sprites de 48×48", "Os mapas foram convertidos pelo script, com objetos no lugar certo", "O FPS no celular continua aceitável"],
quiz=[
("Por que medir velocidades em blocos por segundo?", ["Fica mais preciso", "Mudar a escala do jogo vira trocar uma constante só", "O Flutter exige"], 1,
 "Com tudo em blocos, a física se ajusta sozinha ao novo tamanho."),
("Ao trocar o tileset no Tiled, o que não muda sozinho?", ["As cores", "A posição em pixels dos objetos", "O nome das camadas"], 1,
 "Objetos ficam gravados em pixels; o script multiplica pelo fator."),
("Qual a ordem segura da migração?", ["Trocar para 48 e depois corrigir", "Converter para blocos com 16, testar, só então trocar para 48", "Redesenhar os mapas do zero"], 1,
 "Primeiro o código fica idêntico em 16; depois a troca é uma linha, com os testes vigiando."),
]
)
