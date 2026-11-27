from aulas_p1p2 import aula

# ---------------------------------------------------------------- PARTE 8 · LUTA 2D
aula(
id=30, parte=8, titulo="Anatomia de um jogo de luta",
resumo="Caramelo contra o gato numa arena: passo fixo de 60 quadros por segundo, máquina de estados do lutador e câmera que enquadra os dois.",
usa=["Aulas 3, 6 e 11", "Oficina Flutter 2 · máquina de estados"],
teoria=r"""
<p>O quarto jogo, <b>Caramelo Fighter</b>, é uma luta 1 contra 1 no estilo dos clássicos dos anos 90: dois lutadores, uma arena, barra de vida e rounds. Parece simples, mas é o gênero mais exigente em precisão. A diferença entre um golpe que acerta e um que erra é <b>um quadro</b>, 1/60 de segundo.</p>
<h4>Tudo em quadros, não em segundos</h4>
<p>Até aqui, o movimento usava <code>dt</code>: em um celular lento, o caramelo anda menos por quadro, e tudo bem. Num jogo de luta, não pode: um soco precisa durar <b>exatamente</b> os mesmos quadros em qualquer aparelho. A solução é o <b>passo fixo</b> (visto na Oficina 2 para replays): o jogo acumula o tempo real e roda a lógica em fatias de 1/60 s.</p>
<pre data-lang="dart">double _acumulado = 0;
static const passo = 1 / 60;

@override
void update(double dt) {
  super.update(dt);               // animações e efeitos continuam no tempo real
  _acumulado += dt;
  while (_acumulado >= passo) {
    _acumulado -= passo;
    quadroDeLuta();                 // lógica dos lutadores: sempre 1 quadro
  }
}</pre>
<h4>O lutador é uma máquina de estados</h4>
<table class="tab"><thead><tr><th>Estado</th><th>Entra quando</th><th>Sai quando</th></tr></thead><tbody>
<tr><td>Parado / andando</td><td>Nada acontecendo</td><td>Qualquer comando</td></tr>
<tr><td>Agachado</td><td>Segura para baixo</td><td>Solta</td></tr>
<tr><td>Pulando</td><td>Aperta para cima</td><td>Toca o chão</td></tr>
<tr><td>Atacando</td><td>Aperta um golpe</td><td>O golpe termina (contado em quadros)</td></tr>
<tr><td>Defendendo</td><td>Segura para trás quando é atacado</td><td>O ataque acaba</td></tr>
<tr><td>Atingido</td><td>Leva um golpe</td><td>Acaba o tempo de atordoamento</td></tr>
<tr><td>Caído / vitória</td><td>Vida chega a zero / ganhou o round</td><td>Próximo round</td></tr>
</tbody></table>
<p>Cada estado guarda há quantos quadros começou (<code>quadroNoEstado</code>). É esse número que decide a animação e quando um golpe acerta.</p>
<h4>Arena e câmera</h4>
<ul>
<li>Os lutadores <b>sempre se olham</b>: se o oponente passou para o outro lado, o lutador vira (só fora de ataques).</li>
<li>A câmera fica no <b>ponto médio</b> dos dois, e eles não podem se afastar mais que a largura da tela.</li>
<li>Os sprites são grandes, como nos clássicos: <b>96×96</b> (2 × 48), desenhados no Ateliê de Sprites.</li>
</ul>
<p class="nota">Animação e lógica ficam separadas: a lógica conta quadros fixos; o sprite só mostra o quadro de animação correspondente ao estado.</p>
""",
passos=[
"Crie o projeto <code>caramelo_fighter</code> ligado ao <code>core_game</code>, com resolução virtual 960×540.",
"No Ateliê de Sprites, crie dois personagens de 96×96 (caramelo e gato) com as animações da lista abaixo. Pode começar com versões simples e melhorar depois.",
"FAÇA: complete o passo fixo no <code>LutaGame</code>.",
"FAÇA: complete a máquina de estados do <code>Lutador</code> para parado, andando, agachado e pulando.",
"Faça os lutadores se olharem e a câmera seguir o ponto médio, com limite de distância entre os dois.",
"Controle o caramelo pelo teclado (A/D andam, W pula, S agacha) e deixe o gato parado por enquanto.",
],
arquivos=[("Lista de animações (96×96, olhando para a direita)", r"""parado 4 · andar 6 · agachar 1 · pulo 3 (subindo, no alto, caindo)
soco_fraco 3 · soco_forte 5 · chute 5 · chute_baixo 4 · especial 6
defesa 1 · defesa_baixa 1 · atingido 2 · caindo 4 · vitoria 4
"""), ("lib/luta_game.dart", r"""import 'package:core_game/core_game.dart';
import 'package:flame/components.dart';
import 'package:flame/game.dart';
import 'package:flame/input.dart';

import 'lutador.dart';

class LutaGame extends FlameGame with HasKeyboardHandlerComponents, Sensacao {
  LutaGame() : super(camera: CameraComponent.withFixedResolution(width: 960, height: 540));

  static const passo = 1 / 60;
  static const chaoY = 470.0;
  static const larguraArena = 1600.0;
  double _acumulado = 0;

  late Lutador p1, p2;

  @override
  Future<void> onLoad() async {
    p1 = Lutador(nome: 'caramelo', x: 600);
    p2 = Lutador(nome: 'gato', x: 1000);
    p1.oponente = p2;
    p2.oponente = p1;
    await world.addAll([p1, p2]);
    camera.viewfinder.anchor = Anchor.center;
  }

  @override
  void update(double dt) {
    super.update(dt);
    // FAÇA: passo fixo chamando quadroDeLuta()
    // FAÇA: câmera no ponto médio dos dois (x), y fixo em 300
  }

  void quadroDeLuta() {
    p1.quadro();
    p2.quadro();
    // Aula 31: verificar acertos aqui
  }
}
"""), ("lib/lutador.dart", r"""import 'package:flame/components.dart';
import 'package:flutter/services.dart';

import 'luta_game.dart';

enum EstadoLuta { parado, andando, agachado, pulando, atacando, defendendo, atingido, caido, vitoria }

class Lutador extends SpriteAnimationGroupComponent<EstadoLuta>
    with HasGameReference<LutaGame>, KeyboardHandler {
  Lutador({required this.nome, required double x})
      : super(size: Vector2.all(192), anchor: Anchor.bottomCenter, position: Vector2(x, LutaGame.chaoY));

  final String nome;
  late Lutador oponente;

  EstadoLuta estado = EstadoLuta.parado;
  int quadroNoEstado = 0;
  int vida = 1000;
  double vx = 0, vy = 0;
  bool olhaDireita = true;

  // comandos lidos do teclado (na Aula 32 vira um Controle com histórico)
  bool esq = false, dir = false, cima = false, baixo = false;

  @override
  Future<void> onLoad() async {
    // FAÇA: animations = cada EstadoLuta ligado a uma animação exportada do Ateliê de Sprites
    // (ex.: final a = await carregarCaramelo(); EstadoLuta.parado: a[EstadoCaramelo.parado]!, ...)
    // Antes de ter os sprites, use um RectangleComponent colorido como filho para testar.
  }

  void mudar(EstadoLuta novo) {
    if (novo == estado) return;
    estado = novo;
    quadroNoEstado = 0;
  }

  /// Um quadro de lógica (1/60 s). Nada de dt aqui.
  void quadro() {
    quadroNoEstado++;
    // FAÇA: virar para o oponente quando estiver parado, andando ou agachado
    // FAÇA: parado/andando/agachado conforme esq/dir/baixo (andar = 4 px por quadro)
    // FAÇA: pulo: vy = -22 ao pular, gravidade +1,1 por quadro, volta a parado ao tocar o chão
    position.x = position.x.clamp(60, LutaGame.larguraArena - 60);
  }

  @override
  bool onKeyEvent(KeyEvent event, Set<LogicalKeyboardKey> k) {
    if (nome != 'caramelo') return true;
    esq = k.contains(LogicalKeyboardKey.keyA);
    dir = k.contains(LogicalKeyboardKey.keyD);
    cima = k.contains(LogicalKeyboardKey.keyW);
    baixo = k.contains(LogicalKeyboardKey.keyS);
    return true;
  }
}
""")],
gabarito=[("LutaGame.update", r"""  @override
  void update(double dt) {
    super.update(dt);
    _acumulado += dt;
    while (_acumulado >= passo) {
      _acumulado -= passo;
      quadroDeLuta();
    }
    final meio = (p1.position.x + p2.position.x) / 2;
    camera.viewfinder.position = Vector2(meio.clamp(480, larguraArena - 480), 300);
  }"""), ("Lutador.quadro", r"""  void quadro() {
    quadroNoEstado++;
    final noChao = position.y >= LutaGame.chaoY;
    final livre = estado == EstadoLuta.parado || estado == EstadoLuta.andando || estado == EstadoLuta.agachado;

    if (livre) {
      final deveOlharDireita = oponente.position.x > position.x;
      if (deveOlharDireita != olhaDireita) {
        olhaDireita = deveOlharDireita;
        flipHorizontally();
      }
      if (cima && noChao) {
        vy = -22;
        vx = ((dir ? 1 : 0) - (esq ? 1 : 0)) * 5.0;
        mudar(EstadoLuta.pulando);
      } else if (baixo) {
        vx = 0;
        mudar(EstadoLuta.agachado);
      } else {
        vx = ((dir ? 1 : 0) - (esq ? 1 : 0)) * 4.0;
        mudar(vx == 0 ? EstadoLuta.parado : EstadoLuta.andando);
      }
    }

    if (!noChao || vy < 0) vy += 1.1;
    position.x += vx;
    position.y += vy;
    if (position.y >= LutaGame.chaoY) {
      position.y = LutaGame.chaoY;
      vy = 0;
      if (estado == EstadoLuta.pulando) mudar(EstadoLuta.parado);
    }
    // não deixa um se afastar mais que a tela
    final dist = (position.x - oponente.position.x).abs();
    if (dist > 880) position.x -= vx;
    position.x = position.x.clamp(60, LutaGame.larguraArena - 60);
    if (animations?.containsKey(estado) ?? false) current = estado;   // a animação acompanha o estado
  }""")],
pronto=["A lógica dos lutadores roda em passo fixo de 60 quadros por segundo", "O caramelo anda, agacha e pula com os mesmos quadros em qualquer aparelho", "Os dois sempre se olham e viram ao trocar de lado", "A câmera enquadra os dois e eles não saem da tela"],
quiz=[
("Por que usar passo fixo num jogo de luta?", ["Para gastar menos bateria", "Para um golpe durar exatamente os mesmos quadros em qualquer aparelho", "Porque a Flame exige"], 1,
 "Com dt variável, a duração dos golpes mudaria conforme o aparelho."),
("Onde fica a câmera numa luta 1 contra 1?", ["Seguindo o jogador 1", "No ponto médio entre os dois", "Fixa no centro da arena"], 1,
 "O ponto médio mantém os dois lutadores na tela."),
("Quando o lutador vira para o oponente?", ["A qualquer momento", "Só fora de ataques, quando está livre", "Nunca"], 1,
 "Virar no meio de um golpe mudaria o lado da área de golpe e confundiria o jogador."),
]
)

aula(
id=31, parte=8, titulo="Dados por quadro: área de golpe e área de dano",
resumo="Cada golpe vira uma tabela de quadros (preparação, ativo, recuperação) com área de golpe, dano, atordoamento e empurrão, e o acerto é checado quadro a quadro.",
usa=["Aulas 11 e 30"],
teoria=r"""
<p>Nos jogos de luta profissionais, os golpes não são programados com <code>if</code> espalhados: são <b>dados</b>. Cada golpe tem uma ficha, e a ficha decide tudo.</p>
<h4>As três fases de um golpe</h4>
<table class="tab"><thead><tr><th>Fase</th><th>O que acontece</th><th>Soco fraco</th><th>Soco forte</th></tr></thead><tbody>
<tr><td>Preparação</td><td>O braço sobe; ainda não machuca</td><td>4 quadros</td><td>9 quadros</td></tr>
<tr><td>Ativo</td><td>A área de golpe existe e pode acertar</td><td>3 quadros</td><td>4 quadros</td></tr>
<tr><td>Recuperação</td><td>Voltando; o lutador fica vulnerável</td><td>7 quadros</td><td>18 quadros</td></tr>
</tbody></table>
<p>É isso que equilibra o jogo: o soco forte dá mais dano, mas demora para sair e deixa quem errou exposto.</p>
<h4>Duas caixas diferentes</h4>
<ul>
<li><b>Área de dano</b> (hurtbox): onde o lutador <b>pode ser atingido</b>. Muda com o estado: agachado, ela fica mais baixa.</li>
<li><b>Área de golpe</b> (hitbox): onde o golpe <b>machuca</b>. Só existe nos quadros ativos e fica na frente do lutador.</li>
</ul>
<p>Um golpe acerta quando a área de golpe de um encosta na área de dano do outro. Não usamos a colisão da Flame aqui: são poucos retângulos, testados no passo fixo, na ordem certa, para o resultado ser sempre o mesmo.</p>
<h4>O que acontece no acerto</h4>
<ul>
<li><b>Atordoamento</b> (hitstun): quadros em que quem apanhou não pode agir. Se for maior que a recuperação de quem bateu, sobra tempo para outro golpe: é assim que nascem os <b>combos</b>.</li>
<li><b>Defesa</b>: segurando para trás, toma só um arranhão (dano pequeno) e um atordoamento menor (blockstun). Golpes baixos só são defendidos agachado.</li>
<li><b>Parada de impacto</b>: os dois congelam alguns quadros (Aula 11). É o que dá "peso" ao soco.</li>
</ul>
<p class="nota">Ligue o modo depuração para desenhar as caixas: azul para a área de dano, vermelho para a de golpe. Todo jogo de luta profissional tem essa tela.</p>
""",
passos=[
"Crie <code>lib/golpes.dart</code> com a classe <code>Golpe</code> e a tabela de golpes.",
"FAÇA: complete a ficha do chute e do chute baixo (o baixo só é defendido agachado).",
"Ligue os botões: J soco fraco, K soco forte, L chute (com S segurado, L vira chute baixo).",
"FAÇA: complete <code>verificarAcerto</code> no jogo: hitbox ativa contra hurtbox, defesa, dano, atordoamento, empurrão e parada de impacto.",
"Desenhe as caixas no modo depuração e confira cada golpe quadro a quadro (deixe o jogo em câmera lenta com um multiplicador no passo).",
"Encontre um combo: um golpe cujo atordoamento seja maior que a recuperação do golpe seguinte.",
],
arquivos=[("lib/golpes.dart", r"""import 'dart:ui';

class Golpe {
  const Golpe({
    required this.preparacao,
    required this.ativo,
    required this.recuperacao,
    required this.dano,
    required this.atordoa,
    required this.atordoaDefesa,
    required this.empurrao,
    required this.caixa,          // relativa aos pés, olhando para a direita
    this.baixo = false,
  });

  final int preparacao, ativo, recuperacao;
  final int dano, atordoa, atordoaDefesa;
  final double empurrao;
  final Rect caixa;
  final bool baixo;

  int get total => preparacao + ativo + recuperacao;
  bool estaAtivo(int q) => q > preparacao && q <= preparacao + ativo;
}

const golpes = {
  'soco_fraco': Golpe(preparacao: 4, ativo: 3, recuperacao: 7, dano: 40, atordoa: 14, atordoaDefesa: 9,
      empurrao: 6, caixa: Rect.fromLTWH(30, -120, 70, 24)),
  'soco_forte': Golpe(preparacao: 9, ativo: 4, recuperacao: 18, dano: 110, atordoa: 22, atordoaDefesa: 14,
      empurrao: 12, caixa: Rect.fromLTWH(30, -128, 92, 30)),
  // FAÇA: 'chute' (médio, alcance maior) e 'chute_baixo' (caixa perto do chão, baixo: true)
};

/// Área de dano por estado (relativa aos pés, olhando para a direita).
Rect areaDeDano(bool agachado) =>
    agachado ? const Rect.fromLTWH(-40, -100, 80, 100) : const Rect.fromLTWH(-36, -170, 72, 170);
"""), ("lib/luta_game.dart (acertos)", r"""  int _congelado = 0;

  void quadroDeLuta() {
    if (_congelado > 0) { _congelado--; return; }   // parada de impacto
    p1.quadro();
    p2.quadro();
    verificarAcerto(p1, p2);
    verificarAcerto(p2, p1);
  }

  /// Retângulo de uma caixa local no mundo, espelhado se o lutador olha para a esquerda.
  Rect noMundo(Lutador l, Rect r) {
    final x = l.olhaDireita ? r.left : -r.right;
    return Rect.fromLTWH(l.position.x + x, l.position.y + r.top, r.width, r.height);
  }

  void verificarAcerto(Lutador a, Lutador d) {
    final g = a.golpeAtual;
    if (g == null || a.jaAcertou || !g.estaAtivo(a.quadroNoEstado)) return;
    // FAÇA: se noMundo(a, g.caixa) sobrepõe noMundo(d, areaDeDano(d.agachado)):
    //   - defendeu? (segurando para trás e, se g.baixo, agachado) -> blockstun + dano/8
    //   - senão -> dano, atordoa, empurrão, _congelado = 6, tremer()
    //   - a.jaAcertou = true
  }
""")],
gabarito=[("golpes.dart (chutes)", r"""  'chute': Golpe(preparacao: 7, ativo: 4, recuperacao: 14, dano: 80, atordoa: 18, atordoaDefesa: 12,
      empurrao: 10, caixa: Rect.fromLTWH(34, -96, 110, 26)),
  'chute_baixo': Golpe(preparacao: 6, ativo: 3, recuperacao: 13, dano: 60, atordoa: 16, atordoaDefesa: 10,
      empurrao: 8, caixa: Rect.fromLTWH(30, -30, 104, 26), baixo: true),"""), ("verificarAcerto", r"""  void verificarAcerto(Lutador a, Lutador d) {
    final g = a.golpeAtual;
    if (g == null || a.jaAcertou || !g.estaAtivo(a.quadroNoEstado)) return;
    if (!noMundo(a, g.caixa).overlaps(noMundo(d, areaDeDano(d.agachado)))) return;

    a.jaAcertou = true;
    final defendeu = d.segurandoParaTras && d.podeDefender && (!g.baixo || d.agachado);
    if (defendeu) {
      d.levar(dano: g.dano ~/ 8, atordoa: g.atordoaDefesa, empurrao: g.empurrao, defendeu: true);
      _congelado = 3;
    } else {
      d.levar(dano: g.dano, atordoa: g.atordoa, empurrao: g.empurrao, defendeu: false);
      _congelado = 6;
      tremer(forca: g.dano > 90 ? 6 : 3);
    }
  }

// No Lutador:
  String? golpeNome;
  Golpe? get golpeAtual => estado == EstadoLuta.atacando ? golpes[golpeNome] : null;
  bool jaAcertou = false;
  int atordoado = 0;
  bool get agachado => estado == EstadoLuta.agachado || (golpeNome == 'chute_baixo' && estado == EstadoLuta.atacando);
  bool get segurandoParaTras => olhaDireita ? esq : dir;
  bool get podeDefender => estado == EstadoLuta.parado || estado == EstadoLuta.andando ||
      estado == EstadoLuta.agachado || estado == EstadoLuta.defendendo;

  void atacar(String nome) {
    golpeNome = nome; jaAcertou = false; vx = 0;
    mudar(EstadoLuta.atacando);
  }

  void levar({required int dano, required int atordoa, required double empurrao, required bool defendeu}) {
    vida = (vida - dano).clamp(0, 1000);
    atordoado = atordoa;
    vx = (olhaDireita ? -1 : 1) * empurrao;
    mudar(defendeu ? EstadoLuta.defendendo : EstadoLuta.atingido);
  }

// No quadro(): atacando termina em g.total quadros; atingido/defendendo contam atordoado até 0;
// o empurrão perde força: vx *= 0.8 enquanto atingido ou defendendo.""")],
pronto=["Soco fraco, soco forte, chute e chute baixo seguem suas fichas de quadros", "As caixas aparecem no modo depuração e acertam só nos quadros ativos", "Defender em pé para golpes altos e agachado para o chute baixo funciona", "A turma achou pelo menos um combo de 2 golpes"],
quiz=[
("Em que fase do golpe a área de golpe existe?", ["Preparação", "Ativo", "Recuperação"], 1,
 "Só nos quadros ativos o golpe pode acertar."),
("Quando um combo de dois golpes é possível?", ["Quando o atordoamento do primeiro dura mais que o tempo até o segundo ficar ativo", "Sempre", "Só no ar"], 0,
 "Se quem apanhou ainda está atordoado quando o segundo golpe chega, ele não consegue defender."),
("Por que o soco forte tem recuperação longa?", ["Para a animação ficar bonita", "Para quem erra ficar exposto: mais dano tem mais risco", "Por limitação da Flame"], 1,
 "É o equilíbrio clássico entre recompensa e risco."),
]
)

aula(
id=32, parte=8, titulo="Comandos especiais e combos",
resumo="Histórico de comandos dos últimos quadros, leitura de meia-lua (↓↘→ + soco), corrida com dois toques, cancelamento de golpes e o Latido Sônico como projétil.",
usa=["Aulas 21 e 31"],
teoria=r"""
<p>O golpe especial é a assinatura dos jogos de luta: uma sequência de direções seguida de um botão. O caramelo ganha o <b>Latido Sônico</b>, uma onda que atravessa a arena, com o comando <b>↓ ↘ → + soco</b> (a "meia-lua").</p>
<h4>A notação numérica</h4>
<p>Jogadores de luta escrevem direções com os números do teclado numérico, sempre do ponto de vista de quem <b>olha para a direita</b>:</p>
<pre data-lang="text">7 8 9      ↖ ↑ ↗
4 5 6      ← · →        meia-lua para a frente = 2 3 6 + P
1 2 3      ↙ ↓ ↘        corrida = 6 6</pre>
<p>Se o lutador olha para a esquerda, a direção é espelhada antes de ir para o histórico: assim o mesmo comando funciona dos dois lados.</p>
<h4>O histórico de comandos</h4>
<p>A cada quadro, o <code>Controle</code> guarda a direção atual (1 a 9) e os botões apertados naquele quadro numa fila dos últimos 30 quadros. Para reconhecer a meia-lua, procura-se de trás para frente: um 6, antes dele um 3, antes um 2, tudo dentro de uns 15 quadros, e um soco nos últimos 4. Essa folga é o que torna o comando possível para gente de verdade.</p>
<h4>Cancelamento</h4>
<p>Alguns golpes podem ser <b>cancelados</b> em outro durante os quadros ativos, se acertaram. Soco fraco cancelado no Latido Sônico vira o combo clássico: o fraco atordoa, e o especial sai antes de o oponente se recuperar.</p>
<h4>Pequenas regras que fazem diferença</h4>
<ul>
<li><b>Buffer de botão:</b> um golpe apertado alguns quadros antes do fim do anterior é guardado e sai assim que der.</li>
<li><b>Prioridade:</b> se a leitura achar um especial e um golpe normal no mesmo quadro, o especial vence.</li>
<li><b>Toque:</b> no celular, um botão "especial" faz o comando direto, e a meia-lua desenhada no direcional também vale.</li>
</ul>
""",
passos=[
"Crie <code>lib/controle.dart</code> com o histórico de 30 quadros.",
"FAÇA: complete <code>leuMeiaLua</code> e <code>leuCorrida</code>.",
"Troque os booleanos do lutador pelo <code>Controle</code>, alimentado pelo teclado (P1) ou pela IA (Aula 34).",
"Crie o <code>LatidoSonico</code> com o pool da Aula 21: anda 9 px por quadro, some ao acertar ou sair da arena, só um por vez na tela.",
"FAÇA: permita cancelar o soco fraco no Latido Sônico quando ele acertar.",
"Teste o combo soco fraco → Latido Sônico até sair 5 vezes seguidas.",
],
arquivos=[("lib/controle.dart", r"""import 'dart:collection';

class Entrada {
  Entrada(this.direcao, this.socoFraco, this.socoForte, this.chute);
  final int direcao;            // 1 a 9, já espelhada para quem olha à direita
  final bool socoFraco, socoForte, chute;   // apertados NESTE quadro
  bool get algumSoco => socoFraco || socoForte;
}

class Controle {
  bool esq = false, dir = false, cima = false, baixo = false;
  bool _sf = false, _sF = false, _ch = false;   // apertos pendentes
  final historico = ListQueue<Entrada>();

  void apertar({bool socoFraco = false, bool socoForte = false, bool chute = false}) {
    _sf |= socoFraco; _sF |= socoForte; _ch |= chute;
  }

  /// Chamado 1 vez por quadro pelo lutador.
  void registrar(bool olhaDireita) {
    final h = (dir ? 1 : 0) - (esq ? 1 : 0);
    final frente = olhaDireita ? h : -h;
    final v = (cima ? 1 : 0) - (baixo ? 1 : 0);
    final d = 5 + frente + v * 3;            // notação numérica
    historico.addLast(Entrada(d, _sf, _sF, _ch));
    if (historico.length > 30) historico.removeFirst();
    _sf = _sF = _ch = false;
  }

  Entrada get atual => historico.last;

  /// ↓ ↘ → + soco: 2, 3, 6 nessa ordem nos últimos 15 quadros e um soco nos últimos 4.
  bool leuMeiaLua() {
    // FAÇA
    return false;
  }

  /// → → : frente, solta, frente de novo em até 12 quadros.
  bool leuCorrida() {
    // FAÇA
    return false;
  }
}
""")],
gabarito=[("leuMeiaLua e leuCorrida", r"""  bool leuMeiaLua() {
    final h = historico.toList();
    final n = h.length;
    final soco = h.skip((n - 4).clamp(0, n)).any((e) => e.algumSoco);
    if (!soco) return false;
    var procurando = 6;
    for (var i = n - 1; i >= 0 && i >= n - 15; i--) {
      final d = h[i].direcao;
      if (d == procurando) {
        if (procurando == 6) {
          procurando = 3;
        } else if (procurando == 3) {
          procurando = 2;
        } else {
          return true;     // achou 2 → 3 → 6
        }
      }
    }
    return false;
  }

  bool leuCorrida() {
    final h = historico.toList();
    final n = h.length;
    if (n < 3 || h[n - 1].direcao != 6 || h[n - 2].direcao == 6) return false;  // acabou de apertar
    var soltou = false;
    for (var i = n - 2; i >= 0 && i >= n - 12; i--) {
      if (h[i].direcao != 6) {
        soltou = true;
      } else if (soltou) {
        return true;
      }
    }
    return false;
  }"""), ("Cancelamento no Lutador.quadro", r"""    if (estado == EstadoLuta.atacando && golpeNome == 'soco_fraco' && jaAcertou &&
        controle.leuMeiaLua() && !game.latidoNaTela(this)) {
      atacar('especial');          // ficha do especial: preparação 10, solta o latido no quadro 11
    }
    if (estado == EstadoLuta.atacando && golpeNome == 'especial' && quadroNoEstado == 11) {
      game.soltarLatido(this);
    }""")],
pronto=["↓↘→ + soco solta o Latido Sônico dos dois lados da arena", "Dois toques para a frente fazem o caramelo correr", "Soco fraco cancelado no especial vira combo", "Só um latido por vez na tela, reaproveitado pelo pool"],
quiz=[
("Na notação numérica, o que é 2 3 6?", ["Pulo para trás", "Meia-lua para a frente: baixo, baixo-frente, frente", "Defesa"], 1,
 "2 é baixo, 3 é baixo-frente e 6 é frente, para quem olha à direita."),
("Por que espelhar a direção antes de guardar no histórico?", ["Para o mesmo comando funcionar dos dois lados da arena", "Para economizar memória", "Por causa do toque"], 0,
 "Assim 'frente' sempre é 6, para qualquer lado que o lutador olhe."),
("Por que procurar o comando nos últimos 15 quadros, e não exatamente em 3?", ["Ninguém aperta 3 direções em 3 quadros seguidos: a folga torna o comando possível", "Porque é mais rápido", "Para dificultar"], 0,
 "Jogos de luta dão uma janela de tolerância para os comandos."),
]
)

aula(
id=33, parte=8, titulo="Vida, rounds e a tela de luta",
resumo="Barra de vida com dano atrasado, relógio de 99, melhor de 3 rounds, anúncios de ROUND e LUTE!, câmera lenta no nocaute e a interface em Flutter.",
usa=["Aulas 6, 7, 10 e 31"],
teoria=r"""
<p>A tela de luta tem uma linguagem visual que todo jogador conhece. Seguir essa linguagem faz o jogo parecer profissional na hora.</p>
<h4>A barra de vida que "derrete"</h4>
<p>Quando o lutador apanha, a barra amarela cai na hora, mas um pedaço vermelho atrás dela demora meio segundo para acompanhar. O jogador vê <b>quanto</b> o golpe tirou. São dois valores: <code>vida</code> e <code>vidaMostrada</code>, que desce devagar até alcançar a outra.</p>
<h4>Rounds no estado</h4>
<p>O <code>LutaCubit</code> guarda vidas, relógio, rounds ganhos e a <b>fase</b> da luta:</p>
<pre data-lang="text">apresentando ("ROUND 1") → lutando → nocaute ou tempo esgotado → fim do round
→ próximo round ou fim da luta (melhor de 3)</pre>
<p>Só na fase <b>lutando</b> os comandos valem e o relógio anda. Isso evita golpe depois do KO e luta começando antes do "LUTE!".</p>
<h4>O nocaute</h4>
<ul>
<li><b>Câmera lenta:</b> por 1 segundo, o passo fixo roda a um quarto da velocidade (multiplicador no acumulado).</li>
<li><b>Tela branca de 2 quadros</b> e o tremor mais forte (Aulas 9 e 11).</li>
<li>Quem venceu faz a animação de vitória; o perdedor fica caído.</li>
</ul>
<h4>Interface em Flutter</h4>
<p>A barra, o relógio, os rounds e os anúncios são um overlay Flutter com <code>BlocBuilder</code> (Aula 7). Os anúncios usam animação de escala e opacidade do próprio Flutter, sem tocar no jogo.</p>
<p class="nota">Tempo esgotado: vence quem tem mais vida. Empate de vida dá round para os dois; empate na luta toda pede um round extra.</p>
""",
passos=[
"Crie o <code>LutaCubit</code> com vidas, relógio, rounds e fase.",
"FAÇA: complete <code>fimDoRound</code> com melhor de 3 e as regras de tempo esgotado.",
"Crie o overlay <code>TelaLuta</code>: duas barras espelhadas com dano atrasado, relógio no meio e bolinhas de rounds.",
"Mostre ROUND 1 e LUTE! antes de liberar os comandos, e K.O. no nocaute.",
"FAÇA: câmera lenta de 1 segundo no nocaute.",
"Ao fim da luta, mostre vencedor, botão Revanche e botão Menu.",
],
arquivos=[("lib/estado/luta_cubit.dart", r"""import 'package:flutter_bloc/flutter_bloc.dart';

enum FaseLuta { apresentando, lutando, fimDoRound, fimDaLuta }

class EstadoDaLuta {
  const EstadoDaLuta({this.vida1 = 1000, this.vida2 = 1000, this.relogio = 99,
      this.rounds1 = 0, this.rounds2 = 0, this.round = 1, this.fase = FaseLuta.apresentando});
  final int vida1, vida2, relogio, rounds1, rounds2, round;
  final FaseLuta fase;

  EstadoDaLuta copyWith({int? vida1, int? vida2, int? relogio, int? rounds1, int? rounds2, int? round, FaseLuta? fase}) =>
      EstadoDaLuta(vida1: vida1 ?? this.vida1, vida2: vida2 ?? this.vida2, relogio: relogio ?? this.relogio,
          rounds1: rounds1 ?? this.rounds1, rounds2: rounds2 ?? this.rounds2, round: round ?? this.round,
          fase: fase ?? this.fase);
}

class LutaCubit extends Cubit<EstadoDaLuta> {
  LutaCubit() : super(const EstadoDaLuta());

  void comecar() => emit(state.copyWith(fase: FaseLuta.lutando));
  void vidas(int v1, int v2) => emit(state.copyWith(vida1: v1, vida2: v2));
  void segundo() {
    if (state.fase != FaseLuta.lutando) return;
    emit(state.copyWith(relogio: state.relogio - 1));
    if (state.relogio <= 0) fimDoRound();
  }

  void fimDoRound() {
    // FAÇA: decidir quem ganhou o round (vida 0 ou mais vida no fim do tempo; empate dá ponto aos dois)
    // FAÇA: com 2 rounds, fimDaLuta; senão fimDoRound (o jogo chama proximoRound depois do anúncio)
  }

  void proximoRound() => emit(EstadoDaLuta(rounds1: state.rounds1, rounds2: state.rounds2, round: state.round + 1));
  void revanche() => emit(const EstadoDaLuta());
}
""")],
gabarito=[("fimDoRound", r"""  void fimDoRound() {
    if (state.fase != FaseLuta.lutando) return;
    var r1 = state.rounds1, r2 = state.rounds2;
    if (state.vida1 > state.vida2) {
      r1++;
    } else if (state.vida2 > state.vida1) {
      r2++;
    } else {
      r1++;
      r2++;
    }
    final acabou = (r1 >= 2 || r2 >= 2) && r1 != r2;
    emit(state.copyWith(rounds1: r1, rounds2: r2, fase: acabou ? FaseLuta.fimDaLuta : FaseLuta.fimDoRound));
  }"""), ("Câmera lenta no LutaGame", r"""  double _lento = 0;       // segundos restantes de câmera lenta

  void nocaute() { _lento = 1.0; tremer(forca: 10); }

  @override
  void update(double dt) {
    super.update(dt);
    final escala = _lento > 0 ? 0.25 : 1.0;
    _lento = (_lento - dt).clamp(0, 1);
    _acumulado += dt * escala;
    while (_acumulado >= passo) { _acumulado -= passo; quadroDeLuta(); }
    // ...
  }"""), ("Barra com dano atrasado (widget)", r"""class BarraVida extends StatefulWidget {
  const BarraVida({super.key, required this.vida, this.espelhada = false});
  final int vida;
  final bool espelhada;
  @override
  State<BarraVida> createState() => _BarraVidaState();
}

class _BarraVidaState extends State<BarraVida> with SingleTickerProviderStateMixin {
  late double _mostrada = widget.vida.toDouble();
  late final Ticker _t = createTicker((_) {
    if (_mostrada > widget.vida) setState(() => _mostrada = (_mostrada - 8).clamp(widget.vida.toDouble(), 1000));
  })..start();

  @override
  void dispose() { _t.dispose(); super.dispose(); }

  @override
  Widget build(BuildContext context) {
    Widget barra(double v, Color c) => FractionallySizedBox(
        alignment: widget.espelhada ? Alignment.centerRight : Alignment.centerLeft,
        widthFactor: v / 1000, child: Container(color: c));
    return Container(
      height: 26,
      decoration: BoxDecoration(color: Colors.black54, border: Border.all(color: Colors.white, width: 3)),
      child: Stack(fit: StackFit.expand, children: [
        barra(_mostrada, Colors.red.shade700),
        barra(widget.vida.toDouble(), Colors.amber),
      ]),
    );
  }
}
// import 'package:flutter/scheduler.dart' para o Ticker.""")],
pronto=["A barra amarela cai na hora e a vermelha acompanha depois", "ROUND e LUTE! aparecem antes dos comandos valerem", "Relógio, tempo esgotado e melhor de 3 funcionam, inclusive empates", "O nocaute tem câmera lenta, tremor e animação de vitória"],
quiz=[
("Para que serve o pedaço vermelho atrás da barra de vida?", ["Enfeite", "Mostrar quanto o último golpe tirou", "Indicar defesa"], 1,
 "O dano atrasado deixa o jogador ver o tamanho de cada golpe."),
("Por que os comandos só valem na fase 'lutando'?", ["Para evitar golpe antes do LUTE! ou depois do K.O.", "Para economizar processamento", "Por causa do relógio"], 0,
 "A fase da luta no cubit decide quando o jogo escuta os comandos."),
("Tempo esgotado, P1 com 300 de vida e P2 com 450. Quem leva o round?", ["P1", "P2", "Ninguém"], 1,
 "No tempo esgotado vence quem tem mais vida."),
]
)

aula(
id=34, parte=8, titulo="Oponente controlado pelo computador e versus",
resumo="Uma IA que enxerga com atraso, escolhe ações por distância e situação e tem três níveis de dificuldade, além do modo de dois jogadores.",
usa=["Aulas 18, 32 e 33"],
teoria=r"""
<p>Uma IA de luta que reage no mesmo quadro é imbatível e chata: defende tudo, pune tudo. A IA boa é a que joga <b>como gente</b>: demora para reagir, erra às vezes e tem estilo.</p>
<h4>A IA aperta botões</h4>
<p>A regra mais importante: a IA <b>não move o lutador direto</b>. Ela preenche o mesmo <code>Controle</code> da Aula 32, como se fosse um jogador. Assim a IA obedece às mesmas regras de quadros, e o mesmo lutador funciona para pessoa, computador ou um segundo jogador.</p>
<h4>Enxergar com atraso</h4>
<p>A IA guarda o que viu numa fila e só "percebe" o estado do oponente de N quadros atrás. Com 24 quadros de atraso, ela é lenta; com 8, é rápida como um jogador experiente. Esse número sozinho já faz boa parte da dificuldade.</p>
<h4>Decidir por situação</h4>
<table class="tab"><thead><tr><th>Situação percebida</th><th>Opções (com peso)</th></tr></thead><tbody>
<tr><td>Longe</td><td>andar para a frente 50 · Latido Sônico 25 · esperar 25</td></tr>
<tr><td>Perto</td><td>soco fraco 30 · chute baixo 25 · soco forte 15 · recuar 15 · andar para a frente 15</td></tr>
<tr><td>Oponente atacando</td><td>defender (chance do nível) · senão, continua o que fazia</td></tr>
<tr><td>Oponente errou e está se recuperando</td><td>punir com soco forte (chance do nível)</td></tr>
<tr><td>Latido vindo</td><td>pular por cima 40 · defender 60</td></tr>
</tbody></table>
<p>É o sorteio com peso da Aula 22. Cada lutador pode ter pesos diferentes: um gato agressivo e um caramelo que prefere distância.</p>
<h4>Níveis de dificuldade</h4>
<table class="tab"><thead><tr><th>Nível</th><th>Atraso</th><th>Chance de defender</th><th>Chance de punir</th></tr></thead><tbody>
<tr><td>Fácil</td><td>24 quadros</td><td>20%</td><td>10%</td></tr>
<tr><td>Médio</td><td>16 quadros</td><td>50%</td><td>40%</td></tr>
<tr><td>Difícil</td><td>8 quadros</td><td>80%</td><td>75%</td></tr>
</tbody></table>
<h4>Versus local</h4>
<p>Com o <code>Controle</code>, dois jogadores no mesmo teclado é só trocar a fonte: P1 em WASD + J/K/L, P2 nas setas + 1/2/3 do teclado numérico. Controles de videogame também funcionam pelo pacote <code>gamepads</code>.</p>
<p class="nota">Teste a IA contra ela mesma: duas IAs no difícil devem ter lutas parelhas; se uma vence sempre, os pesos ou os golpes estão desequilibrados.</p>
""",
passos=[
"Crie <code>lib/ia/ia_luta.dart</code> e <code>niveis.dart</code>.",
"FAÇA: complete a fila de percepção com o atraso do nível.",
"FAÇA: complete <code>decidir</code> com as situações da tabela, usando o sorteio com peso.",
"Faça a IA manter uma ação por alguns quadros (andar por 20 quadros, por exemplo) antes de decidir de novo: decisão a cada quadro parece robô.",
"Crie a tela de seleção: 1 jogador (com o nível) ou 2 jogadores, e o lutador de cada um.",
"Rode 10 lutas IA contra IA no difícil, anote o placar e ajuste os pesos até ficar parelho.",
],
arquivos=[("lib/ia/ia_luta.dart", r"""import 'dart:collection';
import 'dart:math';

import '../controle.dart';
import '../lutador.dart';
import 'niveis.dart';

class Percepcao {
  Percepcao(this.distancia, this.oponenteAtacando, this.oponenteRecuperando, this.latidoVindo);
  final double distancia;
  final bool oponenteAtacando, oponenteRecuperando, latidoVindo;
}

class IaLuta {
  IaLuta({required this.eu, required this.nivel, int semente = 0}) : rnd = Random(semente);

  final Lutador eu;
  final Nivel nivel;
  final Random rnd;
  final _vista = ListQueue<Percepcao>();
  String _acao = 'esperar';
  int _restante = 0;

  Controle get c => eu.controle;

  /// Chamado 1 vez por quadro, antes de eu.quadro().
  void quadro() {
    final o = eu.oponente;
    _vista.addLast(Percepcao((o.position.x - eu.position.x).abs(), o.estaAtacando,
        o.estaRecuperando, eu.game.latidoVindoPara(eu)));
    // FAÇA: só use a percepção de nivel.atraso quadros atrás (descarte as mais velhas)
    // FAÇA: se _restante > 0, continue a ação; senão decidir(percepcao)
    // FAÇA: traduza _acao em c.esq/dir/cima/baixo e c.apertar(...)
  }

  void decidir(Percepcao p) {
    // FAÇA: tabela de situações com sorteio com peso
  }
}
"""), ("lib/ia/niveis.dart", r"""class Nivel {
  const Nivel(this.nome, this.atraso, this.defesa, this.punicao);
  final String nome;
  final int atraso;          // quadros
  final double defesa, punicao;
}

const niveis = [
  Nivel('Fácil', 24, 0.2, 0.1),
  Nivel('Médio', 16, 0.5, 0.4),
  Nivel('Difícil', 8, 0.8, 0.75),
];
""")],
gabarito=[("IaLuta.quadro e decidir", r"""  void quadro() {
    final o = eu.oponente;
    _vista.addLast(Percepcao((o.position.x - eu.position.x).abs(), o.estaAtacando,
        o.estaRecuperando, eu.game.latidoVindoPara(eu)));
    if (_vista.length <= nivel.atraso) return;          // ainda não "viu" nada
    final p = _vista.removeFirst();

    if (_restante <= 0) decidir(p);
    _restante--;

    final frente = eu.olhaDireita;
    c.esq = c.dir = c.cima = c.baixo = false;
    switch (_acao) {
      case 'frente': if (frente) c.dir = true; else c.esq = true;
      case 'recuar': if (frente) c.esq = true; else c.dir = true;
      case 'defender': if (frente) c.esq = true; else c.dir = true;
      case 'defender_baixo': c.baixo = true; if (frente) c.esq = true; else c.dir = true;
      case 'pular': c.cima = true; if (frente) c.dir = true; else c.esq = true;
      case 'soco_fraco': c.apertar(socoFraco: true); _acao = 'esperar';
      case 'soco_forte': c.apertar(socoForte: true); _acao = 'esperar';
      case 'chute_baixo': c.baixo = true; c.apertar(chute: true); _acao = 'esperar';
      case 'latido': _meiaLua();
    }
  }

  int _passoLatido = 0;
  void _meiaLua() {        // 2, 3, 6 + soco em quadros seguidos
    final f = eu.olhaDireita;
    switch (_passoLatido++) {
      case 0: c.baixo = true;
      case 1: c.baixo = true; if (f) c.dir = true; else c.esq = true;
      case 2: if (f) c.dir = true; else c.esq = true; c.apertar(socoFraco: true);
      default: _acao = 'esperar'; _passoLatido = 0;
    }
  }

  String _sortear(Map<String, int> pesos) {
    final total = pesos.values.reduce((a, b) => a + b);
    var r = rnd.nextInt(total);
    for (final e in pesos.entries) {
      if (r < e.value) return e.key;
      r -= e.value;
    }
    return pesos.keys.last;
  }

  void decidir(Percepcao p) {
    _passoLatido = 0;
    if (p.latidoVindo) {
      _acao = rnd.nextDouble() < 0.4 ? 'pular' : 'defender'; _restante = 20; return;
    }
    if (p.oponenteAtacando && rnd.nextDouble() < nivel.defesa) {
      _acao = 'defender'; _restante = 14; return;
    }
    if (p.oponenteRecuperando && p.distancia < 170 && rnd.nextDouble() < nivel.punicao) {
      _acao = 'soco_forte'; _restante = 1; return;
    }
    if (p.distancia > 320) {
      _acao = _sortear({'frente': 50, 'latido': 25, 'esperar': 25});
      _restante = _acao == 'latido' ? 4 : 20;
    } else {
      _acao = _sortear({'soco_fraco': 30, 'chute_baixo': 25, 'soco_forte': 15, 'recuar': 15, 'frente': 15});
      _restante = (_acao == 'recuar' || _acao == 'frente') ? 12 : 1;
    }
  }
// No Lutador: estaAtacando = atacando e ainda antes do fim dos quadros ativos;
// estaRecuperando = atacando e já na recuperação. No jogo: latidoVindoPara(l) = existe latido do oponente indo na direção de l.""")],
pronto=["A IA aperta os mesmos comandos que um jogador, sem mover o lutador direto", "Os três níveis são perceptivelmente diferentes", "A IA defende, pune erros, pula latidos e solta o especial", "O modo 2 jogadores funciona no mesmo teclado", "10 lutas IA contra IA no difícil ficaram parelhas"],
quiz=[
("Por que a IA preenche o Controle em vez de mover o lutador?", ["Para obedecer às mesmas regras de quadros que um jogador", "Porque é mais rápido", "Para usar menos memória"], 0,
 "Com o mesmo Controle, a IA não trapaceia e o lutador serve para qualquer fonte de comandos."),
("O que mais muda a dificuldade da IA?", ["A cor do lutador", "O atraso com que ela percebe o oponente", "O tamanho da arena"], 1,
 "Reagir em 8 ou em 24 quadros é a diferença entre um jogador experiente e um iniciante."),
("Por que a IA mantém uma ação por alguns quadros?", ["Decidir a cada quadro deixa o movimento tremido, como um robô", "Para economizar bateria", "Por limitação do Random"], 0,
 "Manter a decisão por um tempo deixa o lutador com cara de gente."),
]
)
