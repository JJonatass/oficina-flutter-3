from aulas_p1p2 import aula

# ---------------------------------------------------------------- PARTE 11 · CORRIDA
aula(
id=45, parte=11, titulo="Caramelo Kart: física de carro que dá gosto",
resumo="Um kart visto de cima com aceleração, freio, direção que depende da velocidade, derrapagem controlada e piso que muda a aderência, numa pista do Ateliê de Mapas.",
usa=["Aulas 11, 28 e 30"],
teoria=r"""
<p>O sétimo jogo, <b>Caramelo Kart</b>, é uma corrida de kart vista de cima: o caramelo e os vizinhos dão voltas numa pista do bairro. O segredo de um bom jogo de corrida não é a física real, e sim a física <b>gostosa</b>: previsível, com derrapagem que o jogador controla.</p>
<h4>Duas velocidades em vez de uma</h4>
<p>O truque clássico é dividir a velocidade do kart em duas partes, olhando para onde o kart aponta:</p>
<ul>
<li><b>Frontal:</b> na direção do nariz do kart. O acelerador aumenta, o freio diminui, o atrito do motor vai tirando aos poucos.</li>
<li><b>Lateral:</b> de lado, como quando o carro escorrega. Ela é <b>cortada</b> a cada quadro pela aderência dos pneus: muita aderência, o kart segue o nariz; pouca, ele derrapa.</li>
</ul>
<pre data-lang="dart">final frente = Vector2(cos(angulo), sin(angulo));
final lado = Vector2(-frente.y, frente.x);
var vFrente = velocidade.dot(frente);
var vLado = velocidade.dot(lado) * aderencia;   // 0,85 normal · 0,96 derrapando
velocidade = frente * vFrente + lado * vLado;</pre>
<h4>Direção que depende da velocidade</h4>
<p>Parado, o volante não gira o kart; em velocidade baixa, gira pouco; em alta, gira bem. De ré, gira ao contrário. Isso evita o kart "rodando no lugar" e dá sensação de peso.</p>
<h4>O piso conta</h4>
<p>A pista vem do Ateliê de Mapas, e o nome de cada bloco decide o piso: <code>asfalto</code> (normal), <code>grama</code> e <code>areia</code> (velocidade máxima menor e mais atrito), <code>gelo</code> (pouca aderência). Os blocos sólidos (muros, pneus) fazem o kart quicar.</p>
<h4>Derrapagem com propósito</h4>
<p>Segurar o botão de derrapar numa curva baixa a aderência e aumenta o giro: o kart entra de lado na curva. É controlável e, na Aula 49, vai carregar o turbo.</p>
<p class="nota">A lógica roda em passo fixo, como na luta (Aula 30). Na próxima aula, isso permite gravar a melhor volta quadro a quadro e reproduzir como fantasma.</p>
""",
passos=[
"Crie o projeto <code>caramelo_kart</code> com o <code>core_game</code> e o passo fixo da Aula 30.",
"No Ateliê de Sprites, desenhe o kart visto de cima (48×48, olhando para a direita) com o caramelo dentro.",
"No Ateliê de Mapas, monte uma pista em circuito com blocos nomeados asfalto, grama, areia e muro (sólido).",
"FAÇA: complete a física do <code>Kart</code>: frontal e lateral, direção pela velocidade, derrapagem.",
"FAÇA: leia o piso embaixo do kart pelo nome do bloco e aplique velocidade máxima e atrito de cada um.",
"Câmera seguindo o kart com um pouco de olhar à frente na direção da velocidade.",
],
arquivos=[("lib/kart.dart", r"""import 'dart:math';

import 'package:flame/components.dart';

class Piso {
  const Piso(this.velMax, this.atrito, this.aderencia);
  final double velMax, atrito, aderencia;
}

const pisos = {
  'asfalto': Piso(330, 0.6, 0.85),
  'grama': Piso(170, 2.2, 0.80),
  'areia': Piso(130, 3.0, 0.78),
  'gelo': Piso(330, 0.3, 0.97),
};

class Kart extends SpriteComponent {
  Kart({required super.position}) : super(size: Vector2.all(48), anchor: Anchor.center);

  double angulo = 0;                 // radianos; 0 = direita
  final velocidade = Vector2.zero();
  Piso piso = pisos['asfalto']!;

  static const aceleracao = 360.0, freio = 520.0, re = 110.0, giroMax = 2.8;

  /// Um passo de lógica (1/60 s).
  void passo({required bool acelera, required bool freia, required double volante, required bool derrapa}) {
    const dt = 1 / 60;
    final frente = Vector2(cos(angulo), sin(angulo));
    final lado = Vector2(-frente.y, frente.x);
    var vFrente = velocidade.dot(frente);
    var vLado = velocidade.dot(lado);

    // FAÇA: acelerar/frear/ré; atrito proporcional (vFrente *= 1 - piso.atrito * dt); limitar a piso.velMax
    // FAÇA: aderência: vLado *= derrapa ? 0.96 : piso.aderencia
    // FAÇA: girar: angulo += volante * giroMax * (|vFrente| / 330, até 1) * sinal(vFrente) * dt (× 1,4 derrapando)

    velocidade
      ..setFrom(frente * vFrente)
      ..addScaled(lado, vLado);
    position.addScaled(velocidade, dt);
    angle = angulo;
  }
}
""")],
gabarito=[("Kart.passo", r"""  void passo({required bool acelera, required bool freia, required double volante, required bool derrapa}) {
    const dt = 1 / 60;
    final frente = Vector2(cos(angulo), sin(angulo));
    final lado = Vector2(-frente.y, frente.x);
    var vFrente = velocidade.dot(frente);
    var vLado = velocidade.dot(lado);

    if (acelera) vFrente += aceleracao * dt;
    if (freia) vFrente -= (vFrente > 0 ? freio : re) * dt;
    vFrente *= 1 - piso.atrito * dt;
    vFrente = vFrente.clamp(-re, piso.velMax);

    vLado *= derrapa ? 0.96 : piso.aderencia;

    final fator = (vFrente.abs() / 330).clamp(0.0, 1.0);
    angulo += volante * giroMax * fator * vFrente.sign * (derrapa ? 1.4 : 1.0) * dt;

    velocidade
      ..setFrom(frente * vFrente)
      ..addScaled(lado, vLado);
    position.addScaled(velocidade, dt);
    angle = angulo;
  }

// Piso: a cada passo, pegue o bloco da camada 'fundo' embaixo do kart
// (x ~/ bloco, y ~/ bloco), leia o nome no tileset e escolha pisos[nome] ?? pisos['asfalto'].
// Muro (sólido): desfaça o movimento do passo e inverta a velocidade × 0,4 (quique).""")],
pronto=["O kart acelera, freia, dá ré e só gira quando está andando", "Nas curvas ele segue o nariz; derrapando, escorrega de lado sob controle", "Grama e areia deixam o kart lento; o muro faz quicar", "A câmera segue o kart olhando um pouco à frente"],
quiz=[
("O que a aderência faz na física do kart?", ["Aumenta a velocidade máxima", "Corta a velocidade lateral a cada quadro, para o kart seguir o nariz", "Liga o turbo"], 1,
 "Pouca aderência deixa sobrar velocidade de lado: é a derrapagem."),
("Por que o kart parado não gira?", ["Por um erro de física", "O giro é multiplicado pela velocidade frontal", "Por causa da câmera"], 1,
 "Com velocidade zero, o fator de giro é zero, como num carro de verdade."),
("De onde vem a informação de que um trecho é grama?", ["Do nome do bloco no tileset do Ateliê", "De uma cor da imagem", "De um shader"], 0,
 "O nome do bloco decide o piso, sem código especial por pista."),
]
)

aula(
id=46, parte=11, titulo="Voltas, checkpoints e o fantasma",
resumo="Checkpoints em ordem para impedir atalhos, contagem de voltas, cronômetro com melhor volta, posição na corrida e o fantasma da melhor volta gravado quadro a quadro.",
usa=["Aulas 15, 30 e 45", "Oficina Flutter 2 · replay e fantasma com passo fixo"],
teoria=r"""
<p>Correr em volta da pista não basta: o jogo precisa saber se a volta valeu, quanto tempo levou e quem está na frente.</p>
<h4>Checkpoints em ordem</h4>
<p>Linhas invisíveis atravessam a pista em vários pontos (objetos no Ateliê de Mapas, numerados 0, 1, 2...). O kart só avança de checkpoint se passar pelo <b>próximo</b> da lista. Cruzar a linha de chegada só conta volta se todos os checkpoints foram passados. Assim, cortar pela grama até a chegada não vale.</p>
<h4>Posição na corrida</h4>
<p>Para ordenar os karts, cada um ganha um número de <b>progresso</b>:</p>
<pre data-lang="text">progresso = voltas × total_de_checkpoints + último_checkpoint + (1 − distância_ao_próximo / distância_entre_os_dois)</pre>
<p>Ordenando pelo progresso, sai a posição de cada um (1º, 2º...) a cada quadro, sem nenhuma conta complicada.</p>
<h4>Cronômetro</h4>
<p>Como a lógica roda em passo fixo, o tempo é <b>quadros ÷ 60</b>: exato e igual em qualquer aparelho. Mostre o tempo da volta atual, a melhor volta e a diferença ("−0,42") ao cruzar cada checkpoint.</p>
<h4>O fantasma</h4>
<p>Na Oficina 2 você fez replay com passo fixo. Aqui ele vira o <b>fantasma</b>: a cada quadro, guarde a posição e o ângulo do kart numa lista. Se a volta for a melhor, essa lista vira o fantasma da próxima volta: um kart semitransparente que repete o percurso, quadro a quadro. Correr contra a própria melhor volta é viciante.</p>
<p class="nota">Salve o fantasma da melhor volta de cada pista no aparelho (Aula 15): uma volta de 60 s são 3.600 quadros de 3 números, pouco espaço.</p>
""",
passos=[
"No Ateliê de Mapas, ponha checkpoints numerados ao longo da pista e marque a linha de chegada.",
"FAÇA: complete <code>Voltas.passou</code>: só aceita o próximo checkpoint e conta a volta na chegada.",
"Mostre volta atual (1/3), tempo da volta, melhor volta e diferença em cada checkpoint.",
"FAÇA: grave a volta quadro a quadro e reproduza a melhor como fantasma semitransparente.",
"Salve a melhor volta e o fantasma de cada pista.",
"Calcule o progresso e mostre a posição (com um segundo kart parado, por enquanto).",
],
arquivos=[("lib/corrida/voltas.dart", r"""import 'package:flame/components.dart';

class Voltas {
  Voltas(this.totalCheckpoints);
  final int totalCheckpoints;

  int volta = 0;
  int ultimo = -1;               // último checkpoint válido (-1 = largada)
  int quadros = 0;               // quadros da volta atual
  int? melhor;                   // melhor volta em quadros
  final gravacao = <List<double>>[];      // [x, y, angulo] por quadro
  List<List<double>> fantasma = [];

  void passo(Vector2 pos, double angulo) {
    quadros++;
    gravacao.add([pos.x, pos.y, angulo]);
  }

  /// Chamado quando o kart cruza o checkpoint [n] (a chegada é o checkpoint 0).
  void passou(int n) {
    // FAÇA:
    // - se n é o próximo (ultimo + 1), aceita: ultimo = n
    // - se n == 0 e ultimo == totalCheckpoints - 1: volta completa
    //     volta++; se quadros < melhor (ou não havia melhor): melhor = quadros e fantasma = cópia da gravação
    //     zera quadros, gravacao e ultimo = 0
  }

  static String tempo(int q) {
    final s = q / 60;
    return '${(s ~/ 60)}:${(s % 60).toStringAsFixed(2).padLeft(5, '0')}';
  }
}
""")],
gabarito=[("Voltas.passou e fantasma", r"""  void passou(int n) {
    if (n == ultimo + 1 && n < totalCheckpoints) {
      ultimo = n;
      return;
    }
    if (n == 0 && ultimo == totalCheckpoints - 1) {
      volta++;
      if (melhor == null || quadros < melhor!) {
        melhor = quadros;
        fantasma = List.of(gravacao);
      }
      quadros = 0;
      gravacao.clear();
      ultimo = 0;
    }
  }

// Fantasma: um SpriteComponent com opacity 0.4.
// A cada passo da corrida: final i = voltas.quadros; se i < fantasma.length,
//   fantasmaComp.position.setValues(fantasma[i][0], fantasma[i][1]); fantasmaComp.angle = fantasma[i][2];
// Na largada, a chegada conta como checkpoint 0 já passado: ultimo começa em 0 depois da primeira passagem.""")],
pronto=["Cortar caminho pela grama não conta volta", "Voltas, tempo, melhor volta e diferença aparecem na tela", "O fantasma repete a melhor volta exatamente", "Melhor volta e fantasma ficam salvos por pista"],
quiz=[
("Por que os checkpoints precisam ser passados em ordem?", ["Para impedir atalhos que pulam parte da pista", "Para a câmera", "Para salvar o jogo"], 0,
 "Só conta volta quem passou por todos, na sequência."),
("Por que o tempo é calculado em quadros ÷ 60?", ["Com passo fixo, o tempo fica exato e igual em qualquer aparelho", "Porque o relógio do celular é ruim", "Para economizar memória"], 0,
 "O passo fixo garante que 60 quadros são sempre 1 segundo de corrida."),
("O que o fantasma guarda?", ["Os comandos do jogador", "Posição e ângulo do kart em cada quadro da melhor volta", "Só o tempo final"], 1,
 "Reproduzir posição e ângulo quadro a quadro recria a volta exatamente."),
]
)

aula(
id=47, parte=11, titulo="Adversários que pilotam",
resumo="Karts controlados pelo computador seguindo a linha ideal por pontos da pista, freando antes das curvas, com personalidades, colisão entre karts e um elástico discreto.",
usa=["Aulas 22, 34 e 45"],
teoria=r"""
<p>Os adversários usam <b>o mesmo kart</b> do jogador, com a mesma física. A IA só decide os comandos: acelerar, frear, volante, derrapar. Como a IA da luta (Aula 34), ela não trapaceia na física.</p>
<h4>A linha ideal</h4>
<p>No Ateliê de Mapas, uma sequência de pontos marca a <b>linha ideal</b> da pista: aberta antes da curva, encostando por dentro no meio, abrindo de novo na saída. O kart mira o próximo ponto e, ao chegar perto, passa a mirar o seguinte.</p>
<h4>Volante: o ângulo até o ponto</h4>
<p>Calcule o ângulo entre o nariz do kart e a direção do ponto. Volante = esse ângulo, limitado entre −1 e 1. Simples e eficiente.</p>
<h4>Frear antes da curva</h4>
<p>Olhe dois ou três pontos à frente: se a pista dobra muito lá (ângulo grande entre os trechos), a curva está chegando. Se a velocidade for maior que a segura para aquela curva, solta o acelerador ou freia. É isso que faz a IA parecer piloto, e não um ímã.</p>
<h4>Personalidades</h4>
<table class="tab"><thead><tr><th>Piloto</th><th>Velocidade máx.</th><th>Freia na curva</th><th>Erros</th></tr></thead><tbody>
<tr><td>Gato apressado</td><td>100%</td><td>tarde</td><td>às vezes erra a curva</td></tr>
<tr><td>Pombo cuidadoso</td><td>92%</td><td>cedo</td><td>quase nunca</td></tr>
<tr><td>Vizinho Totó</td><td>96%</td><td>na hora</td><td>raros</td></tr>
</tbody></table>
<p>Cada piloto também desvia um pouco da linha ideal (um deslocamento lateral próprio), para os karts não andarem em fila indiana.</p>
<h4>Elástico (com moderação)</h4>
<p>Se a IA está muito à frente do jogador, ela perde um pouco de velocidade máxima; muito atrás, ganha um pouco. Mantém a corrida disputada. Use no máximo uns 8% para cada lado: elástico forte é percebido e irrita.</p>
<p class="nota">Colisão entre karts: dois círculos que se encostam se empurram na direção oposta, na metade da sobreposição cada um. Batidas viram parte da corrida.</p>
""",
passos=[
"Marque no Ateliê de Mapas os pontos da linha ideal, numerados, com objetos.",
"Crie <code>lib/corrida/piloto_ia.dart</code>.",
"FAÇA: complete o volante pelo ângulo até o ponto e a troca de ponto ao chegar perto.",
"FAÇA: complete o freio antes das curvas olhando pontos à frente.",
"Crie 3 personalidades e um deslocamento lateral próprio para cada uma.",
"Ponha colisão entre karts, o elástico de até 8% e corra contra 3 adversários.",
],
arquivos=[("lib/corrida/piloto_ia.dart", r"""import 'dart:math';

import 'package:flame/components.dart';

import '../kart.dart';

class Personalidade {
  const Personalidade(this.nome, this.velocidade, this.antecedencia, this.desvio);
  final String nome;
  final double velocidade;     // fração da velocidade máxima
  final int antecedencia;      // quantos pontos olha à frente para frear
  final double desvio;         // deslocamento lateral da linha ideal (px)
}

class PilotoIa {
  PilotoIa(this.kart, this.linha, this.p);
  final Kart kart;
  final List<Vector2> linha;
  final Personalidade p;
  int alvo = 0;

  /// Devolve os comandos deste quadro.
  ({bool acelera, bool freia, double volante, bool derrapa}) decidir(double elastico) {
    final ponto = linha[alvo];
    // FAÇA: se o kart está a menos de 70 px do ponto, alvo = próximo (com volta ao 0)
    // FAÇA: volante = ângulo entre o nariz do kart e a direção do ponto, limitado a [-1, 1]
    // FAÇA: curva à frente: ângulo entre os trechos (alvo -> alvo+a) e (alvo+a -> alvo+a+1);
    //       velocidade segura = 330 × (1 - ângulo/π × 0,9) × p.velocidade × elastico
    return (acelera: true, freia: false, volante: 0, derrapa: false);
  }
}
""")],
gabarito=[("PilotoIa.decidir", r"""  ({bool acelera, bool freia, double volante, bool derrapa}) decidir(double elastico) {
    if (kart.position.distanceTo(linha[alvo]) < 70) alvo = (alvo + 1) % linha.length;
    final ponto = linha[alvo];

    final desejado = atan2(ponto.y - kart.position.y, ponto.x - kart.position.x);
    var dif = desejado - kart.angulo;
    while (dif > pi) dif -= 2 * pi;
    while (dif < -pi) dif += 2 * pi;
    final volante = (dif * 2).clamp(-1.0, 1.0);

    Vector2 pt(int k) => linha[(alvo + k) % linha.length];
    final a = p.antecedencia;
    final t1 = pt(a) - pt(a - 1), t2 = pt(a + 1) - pt(a);
    final curva = acos((t1.normalized().dot(t2.normalized())).clamp(-1.0, 1.0));   // 0 = reta
    final segura = 330 * (1 - curva / pi * 0.9) * p.velocidade * elastico;
    final v = kart.velocidade.length;

    return (
      acelera: v < segura,
      freia: v > segura + 40,
      volante: volante,
      derrapa: curva > 0.9 && v > 200,
    );
  }
// O desvio lateral: some p.desvio × (perpendicular do trecho) ao ponto mirado.
// Elástico: 1,08 se a IA está muito atrás do jogador no progresso, 0,92 se muito à frente, 1 no meio.""")],
pronto=["Os adversários completam voltas sozinhos, freando antes das curvas", "As três personalidades andam e erram de jeitos diferentes", "Os karts não andam em fila e batem entre si", "A corrida fica disputada sem o elástico ser percebido"],
quiz=[
("Por que a IA usa o mesmo kart e a mesma física do jogador?", ["Para não trapacear: ela só decide os comandos", "Porque é mais fácil de desenhar", "Por limitação da Flame"], 0,
 "Com a mesma física, a IA vence ou perde pelas decisões, como uma pessoa."),
("Como a IA percebe que uma curva está chegando?", ["Olhando o ângulo entre os trechos de pontos à frente", "Pelo som", "Pelo tempo de volta"], 0,
 "Um ângulo grande entre os trechos à frente quer dizer curva fechada."),
("Por que limitar o elástico a uns 8%?", ["Elástico forte é percebido e irrita o jogador", "Por causa do passo fixo", "Para economizar processamento"], 0,
 "Ajuda discreta mantém a disputa; ajuda óbvia parece trapaça."),
]
)

aula(
id=48, parte=11, titulo="Pista falsa em 3D, como nos anos 80",
resumo="A estrada vista de trás do kart, desenhada só com faixas 2D: segmentos projetados, curvas, subidas e descidas e objetos na beira da pista que crescem ao se aproximar.",
usa=["Aulas 9 e 45"],
teoria=r"""
<p>Antes do 3D de verdade, os fliperamas faziam corridas vistas de trás do carro com um truque: a estrada é desenhada como <b>faixas horizontais</b> que ficam mais estreitas para o fundo. Não há modelo 3D nenhum, só projeção e 2D. É um ótimo exercício de matemática aplicada, e roda leve em qualquer celular.</p>
<h4>A estrada em segmentos</h4>
<p>A pista é uma lista de <b>segmentos</b> curtos (por exemplo, 200 unidades de comprimento cada). Cada segmento tem:</p>
<ul>
<li><b>curva:</b> quanto a estrada dobra para os lados ali (0 = reta);</li>
<li><b>altura:</b> o y do segmento (para subidas e descidas);</li>
<li><b>cor:</b> alterna claro e escuro a cada 3 segmentos, o que cria a sensação de velocidade.</li>
</ul>
<h4>Projeção</h4>
<p>Para cada segmento à frente da câmera, calcule onde ele aparece na tela. Quanto mais longe (z maior), menor a escala:</p>
<pre data-lang="text">escala = profundidadeDaCamera / (z_do_segmento − z_da_camera)
x_tela = centro + escala × (x_mundo − x_camera) × metade_da_largura
y_tela = horizonte − escala × (y_mundo − y_camera) × metade_da_altura
largura_da_estrada = escala × largura_da_pista × metade_da_largura</pre>
<p>Desenhe do fundo para a frente: cada segmento vira um trapézio de grama, a zebra e o asfalto entre a linha dele e a do próximo.</p>
<h4>Curvas e colinas</h4>
<ul>
<li><b>Curva:</b> ao percorrer os segmentos à frente, acumule a curva de cada um num deslocamento x. A estrada "vira" sozinha na tela. Em curva, o carro é empurrado para fora (força centrífuga falsa) e o jogador precisa compensar.</li>
<li><b>Colina:</b> a altura dos segmentos sobe e desce; com a projeção, o horizonte parece subir e a estrada some atrás do topo do morro.</li>
</ul>
<h4>Objetos na beira</h4>
<p>Placas, árvores e postes são sprites presos a um segmento, desenhados com a escala dele: crescem conforme se aproximam. Os adversários usam o mesmo truque.</p>
<p class="nota">Tudo é desenhado num único componente com <code>render(Canvas)</code>: polígonos para a estrada e <code>drawImageRect</code> para os sprites. O shader de tela da Aula 9 dá o acabamento.</p>
""",
passos=[
"Crie o modo <code>Estrada</code> no Caramelo Kart com um componente <code>PistaFalsa3D</code>.",
"Gere 500 segmentos: retas, curvas suaves para os dois lados e duas colinas.",
"FAÇA: complete a projeção e o desenho dos trapézios do fundo para a frente.",
"FAÇA: acumule a curva dos segmentos e empurre o carro para fora nas curvas.",
"Ponha árvores e placas presas a segmentos, escaladas pela projeção.",
"Desenhe o kart visto de trás (sprite novo no Ateliê) no centro de baixo da tela.",
],
arquivos=[("lib/estrada/pista_falsa_3d.dart", r"""import 'dart:ui';

import 'package:flame/components.dart';

class Segmento {
  Segmento(this.z, this.curva, this.y, this.escuro);
  final double z, curva, y;
  final bool escuro;
}

class PistaFalsa3D extends PositionComponent {
  PistaFalsa3D(this.segmentos, {required super.size});

  final List<Segmento> segmentos;
  static const compSegmento = 200.0, larguraPista = 2000.0, alturaCamera = 1000.0;
  static const profundidade = 0.84;      // ~ campo de visão de 100°
  static const distanciaVisao = 300;      // segmentos desenhados

  double posicao = 0;                    // z do carro na pista
  double xJogador = 0;                   // -1 (esquerda) a 1 (direita)

  @override
  void render(Canvas canvas) {
    final w = size.x, h = size.y, base = (posicao ~/ compSegmento) % segmentos.length;
    double dx = 0, x = 0;                 // deslocamento acumulado das curvas
    double? xAnt, yAnt, wAnt;
    for (var n = distanciaVisao; n >= 1; n--) {
      // FAÇA (do fundo para a frente):
      // 1. segmento s = segmentos[(base + n) % length]; zRel = s.z - posicao (some o comprimento da pista se der volta)
      // 2. escala = profundidade / (zRel / 1000)          (medidas do mundo em milhares)
      // 3. xTela = w/2 + escala * (x - xJogador * larguraPista) / 1000 * w/2
      //    yTela = h/2 - escala * (s.y - alturaCamera) / 1000 * h/2
      // 4. larguraTela = escala * larguraPista / 1000 * w/2
      // 5. se há linha anterior: desenhe grama (retângulo da linha), zebra e asfalto (trapézios)
      // 6. acumule a curva: x += dx; dx += s.curva
    }
  }
}
""")],
gabarito=[("render (trecho principal)", r"""  void trapezio(Canvas c, Color cor, double x1, double y1, double w1, double x2, double y2, double w2) {
    c.drawPath(Path()
      ..moveTo(x1 - w1, y1)..lineTo(x2 - w2, y2)..lineTo(x2 + w2, y2)..lineTo(x1 + w1, y1)..close(),
      Paint()..color = cor);
  }

  @override
  void render(Canvas canvas) {
    final w = size.x, h = size.y, total = segmentos.length * compSegmento;
    final base = (posicao ~/ compSegmento) % segmentos.length;
    // calcula as linhas da frente para o fundo (para acumular a curva) e desenha do fundo para a frente
    final linhas = <List<double>>[];
    double x = 0, dx = 0;
    for (var n = 1; n <= distanciaVisao; n++) {
      final s = segmentos[(base + n) % segmentos.length];
      var zRel = s.z - posicao;
      if (zRel <= 0) zRel += total;
      final esc = profundidade / (zRel / 1000);
      linhas.add([
        w / 2 + esc * (x - xJogador * larguraPista) / 1000 * w / 2,
        h / 2 - esc * (s.y - alturaCamera) / 1000 * h / 2,
        esc * larguraPista / 1000 * w / 2,
        s.escuro ? 1 : 0,
      ]);
      x += dx;
      dx += s.curva;
    }
    for (var i = linhas.length - 1; i > 0; i--) {
      final perto = linhas[i - 1], longe = linhas[i];
      if (perto[1] <= longe[1]) continue;              // escondido atrás de uma colina
      final escuro = perto[3] == 1;
      canvas.drawRect(Rect.fromLTRB(0, longe[1], w, perto[1]),
          Paint()..color = escuro ? const Color(0xFF3E8E3A) : const Color(0xFF4FA845));
      trapezio(canvas, escuro ? const Color(0xFFC0392B) : const Color(0xFFF2F2F2),
          perto[0], perto[1], perto[2] * 1.12, longe[0], longe[1], longe[2] * 1.12);
      trapezio(canvas, escuro ? const Color(0xFF6B6B6B) : const Color(0xFF737373),
          perto[0], perto[1], perto[2], longe[0], longe[1], longe[2]);
    }
  }
// Força centrífuga falsa: xJogador -= curvaDoSegmentoAtual × velocidade/velMax × 0,02 a cada passo.""")],
pronto=["A estrada aparece em perspectiva, com faixas alternando e sensação de velocidade", "Curvas viram a estrada e empurram o carro para fora", "Colinas escondem a estrada atrás do topo", "Árvores e placas crescem ao se aproximar"],
quiz=[
("Como a pista falsa em 3D cria profundidade sem modelo 3D?", ["Faixas horizontais mais estreitas no fundo, pela projeção com a distância", "Com um motor 3D escondido", "Com fotos da estrada"], 0,
 "Escala = profundidade ÷ distância: longe fica pequeno."),
("Por que desenhar os segmentos do fundo para a frente?", ["Para o que está perto cobrir o que está longe", "Para gastar menos memória", "Porque o Canvas exige"], 0,
 "É a ordem do pintor: o mais próximo é pintado por último."),
("O que faz a estrada parecer curvar?", ["Acumular a curva dos segmentos num deslocamento horizontal", "Girar a tela", "Um shader de distorção"], 0,
 "Cada segmento soma um pouco de deslocamento; a estrada vira sozinha."),
]
)

aula(
id=49, parte=11, titulo="Turbo, itens e campeonato",
resumo="Derrapagem que carrega o turbo, caixas de itens sorteados conforme a posição, um campeonato de 4 pistas com pontos e o pódio no fim.",
usa=["Aulas 21, 22, 46 e 47"],
teoria=r"""
<p>O que transforma uma corrida em kart é o caos divertido: turbo, itens e a chance de virar o jogo na última volta.</p>
<h4>Turbo da derrapagem</h4>
<p>Derrapando por bastante tempo numa curva, o turbo carrega em níveis: faísca azul (0,7 s derrapando), laranja (1,4 s). Ao soltar o botão, o kart ganha um impulso curto, maior no nível laranja. Isso recompensa quem domina a derrapagem da Aula 45, sem punir quem não usa.</p>
<h4>Caixas de itens</h4>
<table class="tab"><thead><tr><th>Item</th><th>Efeito</th></tr></thead><tbody>
<tr><td>Osso turbo</td><td>Impulso de 1 s</td></tr>
<tr><td>Poça de lama</td><td>Deixa uma poça atrás; quem passa derrapa</td></tr>
<tr><td>Latido sônico</td><td>Onda para a frente que faz o primeiro kart atingido rodar</td></tr>
<tr><td>Coleira dourada</td><td>3 s invencível e mais rápido</td></tr>
</tbody></table>
<h4>Sorteio pela posição</h4>
<p>O item sai do sorteio com peso da Aula 22, mas os pesos mudam com a posição: quem lidera ganha quase só poça de lama; quem está em último tem chance alta de coleira dourada. É isso que mantém todos na disputa até o fim, inclusive os adversários da IA, que também usam itens.</p>
<pre data-lang="text">            osso turbo   poça   latido   coleira
1º lugar        10        60      30        0
meio            35        25      30       10
último          40         5      20       35</pre>
<h4>Campeonato</h4>
<ul>
<li>4 pistas em sequência, 3 voltas cada.</li>
<li>Pontos por chegada: 10, 8, 6, 4, 3, 2, 1, 0.</li>
<li>Tabela de classificação entre as pistas e o <b>pódio</b> no fim, com os três primeiros e a animação de vitória do Ateliê.</li>
<li>O resultado vai para o recorde e, opcionalmente, para o ranking da turma (Aula 15).</li>
</ul>
<p class="nota">Itens no chão (poças) e projéteis usam o pool da Aula 21. Mesmo com 8 karts disputando, a corrida continua leve.</p>
""",
passos=[
"FAÇA: complete o turbo da derrapagem com os dois níveis e faíscas da cor do nível.",
"Espalhe caixas de itens na pista que reaparecem 3 s depois de pegas.",
"FAÇA: complete o sorteio de itens com pesos pela posição.",
"Crie os 4 itens, usando o pool para poças e latidos, e deixe a IA usar itens também.",
"Monte o campeonato: 4 pistas, pontos, tabela entre as pistas e o pódio.",
"Jogue um campeonato inteiro em turma e veja se o último colocado ainda tem chance.",
],
arquivos=[("lib/corrida/turbo_itens.dart", r"""import 'dart:math';

class Turbo {
  int derrapando = 0;       // quadros seguidos derrapando com velocidade
  int impulso = 0;          // quadros restantes de turbo

  int get nivel => derrapando >= 84 ? 2 : (derrapando >= 42 ? 1 : 0);

  /// A cada quadro. Devolve o multiplicador de velocidade máxima.
  double passo({required bool derrapa, required double velocidade}) {
    // FAÇA:
    // - derrapando com velocidade > 150: derrapando++
    // - soltou a derrapagem: impulso = nivel 1 -> 30 quadros, nivel 2 -> 55; derrapando = 0
    // - durante o impulso: impulso-- e devolve 1.35; senão 1.0
    return 1.0;
  }
}

enum Item { ossoTurbo, poca, latido, coleira }

/// Pesos por posição: 0 = primeiro, 1 = último (posição / (karts - 1)).
Item sortearItem(double posicaoRelativa, Random rnd) {
  // FAÇA: interpole os pesos entre as linhas 1º, meio e último da tabela e sorteie
  return Item.ossoTurbo;
}
""")],
gabarito=[("Turbo.passo e sortearItem", r"""  double passo({required bool derrapa, required double velocidade}) {
    if (derrapa && velocidade > 150) {
      derrapando++;
    } else if (derrapando > 0) {
      impulso = switch (nivel) { 2 => 55, 1 => 30, _ => 0 };
      derrapando = 0;
    }
    if (impulso > 0) {
      impulso--;
      return 1.35;
    }
    return 1.0;
  }

Item sortearItem(double posicaoRelativa, Random rnd) {
  const primeiro = [10, 60, 30, 0], meio = [35, 25, 30, 10], ultimo = [40, 5, 20, 35];
  final t = posicaoRelativa.clamp(0.0, 1.0);
  final pesos = List.generate(4, (i) => t < 0.5
      ? primeiro[i] + (meio[i] - primeiro[i]) * (t / 0.5)
      : meio[i] + (ultimo[i] - meio[i]) * ((t - 0.5) / 0.5));
  var r = rnd.nextDouble() * pesos.reduce((a, b) => a + b);
  for (var i = 0; i < 4; i++) {
    if (r < pesos[i]) return Item.values[i];
    r -= pesos[i];
  }
  return Item.ossoTurbo;
}""")],
pronto=["Derrapar carrega o turbo em dois níveis, com faíscas azuis e laranjas", "Caixas de itens reaparecem e o sorteio muda com a posição", "A IA também pega e usa itens", "O campeonato de 4 pistas termina no pódio com a tabela de pontos"],
quiz=[
("Por que o turbo da derrapagem tem níveis?", ["Para recompensar quem derrapa mais tempo e com controle", "Para gastar menos memória", "Por causa da câmera"], 0,
 "Quanto mais longa a derrapagem controlada, maior o impulso."),
("Por que quem está em último ganha itens melhores?", ["Para manter todos na disputa até o fim", "Por sorte pura", "Para punir quem lidera"], 0,
 "Os pesos pela posição equilibram a corrida sem tirar o mérito de quem lidera."),
("Quantos pontos faz o 3º colocado na tabela 10, 8, 6, 4...?", ["8", "6", "4"], 1,
 "1º faz 10, 2º faz 8, 3º faz 6."),
]
)
