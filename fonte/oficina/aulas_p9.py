from aulas_p1p2 import aula

# ---------------------------------------------------------------- PARTE 9 · BEAT 'EM UP
aula(
id=35, parte=9, titulo="Briga no Bairro: o chão em profundidade",
resumo="Andar para os lados e para o fundo da rua, pular com uma altura separada, ordenar o desenho pela profundidade e acertar só quem está na mesma faixa.",
usa=["Aulas 17, 25, 30 e 31"],
teoria=r"""
<p>O quinto jogo, <b>Briga no Bairro</b>, é um beat ’em up como os de fliperama: o caramelo atravessa a rua da esquerda para a direita, enfrentando bandos de gatos. Ele junta duas coisas que você já fez: a <b>luta</b> da Parte 8 (golpes com dados por quadro) e a <b>profundidade</b> do top-down (Aula 17).</p>
<h4>Três eixos num jogo 2D</h4>
<table class="tab"><thead><tr><th>Eixo</th><th>Significa</th><th>Na tela</th></tr></thead><tbody>
<tr><td>x</td><td>Avançar pela rua</td><td>Horizontal</td></tr>
<tr><td>p (profundidade)</td><td>Mais perto ou mais longe da calçada</td><td>Vertical, dentro da faixa de chão</td></tr>
<tr><td>z (altura)</td><td>Pulo, ser arremessado</td><td>Sobe na tela, mas a sombra fica no chão</td></tr>
</tbody></table>
<p>A posição desenhada é <code>(x, p − z)</code>. A <b>sombra</b> fica sempre em <code>(x, p)</code>: é ela que diz ao jogador onde o personagem está de verdade quando pula.</p>
<h4>Quem fica na frente</h4>
<p>Como no top-down, quem está mais perto da câmera (maior p) é desenhado por cima: <code>priority = p.toInt()</code>. A altura z <b>não</b> entra nessa conta; um gato pulando continua atrás de quem está mais perto.</p>
<h4>Acertar na mesma faixa</h4>
<p>As caixas de golpe e de dano da Aula 31 continuam valendo no plano x/altura. Agora há uma regra a mais: o golpe só acerta se a diferença de profundidade for pequena (cerca de 20 px). Sem isso, um soco na calçada acertaria um gato no meio da rua.</p>
<p class="nota">A faixa de chão tem limites (por exemplo, p entre 330 e 500 na tela de 540): o caramelo não sobe nas paredes nem sai pela parte de baixo.</p>
""",
passos=[
"Crie o projeto <code>briga_no_bairro</code> com o <code>core_game</code> e copie <code>golpes.dart</code> e <code>controle.dart</code> da Parte 8.",
"Monte a rua no Ateliê de Mapas: calçada, muros e fachadas no fundo, faixa de asfalto onde se anda, 6 telas de comprimento.",
"FAÇA: complete o <code>Brigao</code> com x, p e z, sombra e prioridade pela profundidade.",
"FAÇA: complete o pulo usando só o eixo z (gravidade em z, a profundidade não muda no ar).",
"Coloque 3 gatos parados em profundidades diferentes e confira que o caramelo passa na frente e atrás deles.",
"Ligue o soco fraco da Parte 8 e confira que ele só acerta gatos na mesma faixa.",
],
arquivos=[("lib/brigao.dart", r"""import 'dart:ui';

import 'package:flame/components.dart';

import 'controle.dart';
import 'golpes.dart';

/// Base do caramelo e dos inimigos. Posição real = (x, p) no chão + altura z.
class Brigao extends PositionComponent {
  Brigao({required double x, required double p})
      : chao = Vector2(x, p),
        super(size: Vector2(96, 150), anchor: Anchor.bottomCenter);

  static const pMin = 330.0, pMax = 500.0;
  static const faixa = 20.0;        // diferença de profundidade que ainda acerta

  final Vector2 chao;               // x e p
  double z = 0, vz = 0;
  bool olhaDireita = true;
  final controle = Controle();
  int vida = 100;

  bool get noAr => z > 0;

  /// Um quadro de lógica (passo fixo, como na luta).
  void quadro() {
    // FAÇA: andar em x (4 px) e p (2,5 px) pelo controle quando estiver no chão
    // FAÇA: pulo: vz = 14 ao apertar cima no chão; z += vz; vz -= 0.9; z mínimo 0
    chao.y = chao.y.clamp(pMin, pMax);
    // FAÇA: position = (x, p - z) e priority = p
  }

  /// Sombra no chão, mesmo durante o pulo.
  @override
  void render(Canvas canvas) {
    final escala = (1 - z / 200).clamp(0.5, 1.0);
    final c = Offset(size.x / 2, size.y + z);     // o pai já foi deslocado para cima em z
    canvas.drawOval(Rect.fromCenter(center: c, width: 70 * escala, height: 18 * escala),
        Paint()..color = Color.fromRGBO(0, 0, 0, 0.35 * escala));
    super.render(canvas);
  }

  /// Golpe acerta se as caixas se tocam no plano x/altura E estão na mesma faixa.
  bool acerta(Brigao alvo, Rect caixaGolpe, Rect caixaDano) {
    // FAÇA
    return false;
  }
}
""")],
gabarito=[("Brigao.quadro e acerta", r"""  void quadro() {
    final c = controle;
    if (!noAr) {
      final vx = ((c.dir ? 1 : 0) - (c.esq ? 1 : 0)) * 4.0;
      final vp = ((c.baixo ? 1 : 0) - (c.cima ? 1 : 0)) * 2.5;
      chao.x += vx;
      chao.y += vp;
      if (vx != 0 && (vx > 0) != olhaDireita) { olhaDireita = vx > 0; flipHorizontally(); }
      if (c.atual.chute && !noAr) vz = 14;        // pulo no botão de pulo (L na Briga)
    }
    if (noAr || vz > 0) {
      z += vz;
      vz -= 0.9;
      if (z <= 0) { z = 0; vz = 0; }
    }
    chao.y = chao.y.clamp(pMin, pMax);
    position.setValues(chao.x, chao.y - z);
    priority = chao.y.toInt();
  }

  bool acerta(Brigao alvo, Rect caixaGolpe, Rect caixaDano) {
    if ((chao.y - alvo.chao.y).abs() > faixa) return false;
    return caixaGolpe.overlaps(caixaDano);
  }
// Na Briga, cima/baixo andam em profundidade; o pulo vai para um botão (L).""")],
pronto=["O caramelo anda para os lados e para o fundo dentro da faixa de chão", "O pulo sobe em altura e a sombra fica no chão", "Quem está mais perto da câmera é desenhado na frente, mesmo pulando", "O soco só acerta gatos na mesma faixa de profundidade"],
quiz=[
("No pulo de um beat ’em up, o que fica parado no chão?", ["O sprite", "A sombra, na profundidade real", "A câmera"], 1,
 "A sombra mostra onde o personagem está de verdade quando está no ar."),
("A ordem de desenho depende de quê?", ["Da altura z", "Da profundidade p", "Do x"], 1,
 "Quem está mais perto da câmera (maior p) fica por cima, pule ou não."),
("Por que exigir a mesma faixa de profundidade para acertar?", ["Senão um soco na calçada acertaria quem está no meio da rua", "Para economizar processamento", "Porque a Flame exige"], 0,
 "As caixas só comparam x e altura; a profundidade precisa de uma checagem própria."),
]
)

aula(
id=36, parte=9, titulo="Cadeia de golpes, derrubar e arremessar",
resumo="Soco, soco, soco e finalizador apertando o mesmo botão, inimigos derrubados e invencíveis ao levantar, e agarrar para arremessar um gato em cima dos outros.",
usa=["Aulas 31, 32 e 35"],
teoria=r"""
<p>No beat ’em up, o jogador aperta pouco botão e tem que se sentir forte. O combate é feito para isso.</p>
<h4>Cadeia no mesmo botão</h4>
<p>Apertar soco várias vezes encadeia golpes diferentes: jab, jab, gancho, <b>finalizador</b>. Cada golpe da cadeia só vira o próximo se o anterior acertou e se o botão foi apertado dentro de uma janela (buffer da Aula 32). O finalizador derruba e empurra para longe.</p>
<pre data-lang="text">soco 1 (acertou) → soco 2 (acertou) → gancho (acertou) → finalizador: derruba
          errou em qualquer ponto → a cadeia volta ao começo</pre>
<h4>Derrubado e levantando</h4>
<ul>
<li>O inimigo derrubado voa em arco (z sobe e cai) e fica no chão alguns quadros.</li>
<li>Ao levantar, fica <b>invencível</b> por uns 30 quadros, piscando. Sem isso, dá para prender um inimigo no chão para sempre.</li>
</ul>
<h4>Agarrar e arremessar</h4>
<p>Andar contra um inimigo atordoado e encostar nele <b>agarra</b>. Soco agarrado dá joelhadas; para trás + soco <b>arremessa</b> o inimigo por cima do ombro. O corpo arremessado vira um projétil com área de golpe: derruba quem estiver no caminho, na mesma faixa.</p>
<h4>Contador de combo</h4>
<p>Cada acerto soma 1 ao contador; se passar 60 quadros sem acertar, ele zera. O número grande na tela ("12 GOLPES!") é recompensa pura e entra na pontuação da Aula 39.</p>
<p class="nota">Inimigos também apanham em grupo: um golpe acerta <b>todos</b> que estiverem na área e na faixa. Uma lista <code>jaAcertou</code> por golpe evita acertar o mesmo inimigo duas vezes no mesmo golpe.</p>
""",
passos=[
"Acrescente à tabela de golpes a cadeia <code>soco1</code>, <code>soco2</code>, <code>gancho</code> e <code>finalizador</code>.",
"FAÇA: complete a lógica da cadeia no <code>Caramelo</code> (só avança se acertou e o botão veio na janela).",
"FAÇA: estados derrubado e levantando no inimigo, com arco no ar e invencibilidade piscando.",
"Crie o agarrão e o arremesso; o corpo arremessado derruba outros gatos na mesma faixa.",
"Mostre o contador de combo grande no canto, sumindo depois de 1 segundo sem acertos.",
"Faça uma pessoa da turma jogar sem instruções e veja se ela descobre a cadeia sozinha.",
],
arquivos=[("lib/caramelo_briga.dart (cadeia)", r"""const cadeia = ['soco1', 'soco2', 'gancho', 'finalizador'];

class CarameloBriga extends Brigao {
  CarameloBriga({required super.x, required super.p});

  int _elo = 0;              // posição na cadeia
  bool _acertouElo = false;
  String? golpeNome;
  int quadroGolpe = 0;
  final jaAcertou = <Brigao>{};

  void apertouSoco() {
    final g = golpeNome == null ? null : golpes[golpeNome];
    // FAÇA:
    // - parado: começa em cadeia[0]
    // - no meio de um golpe que acertou, depois dos quadros ativos: vai para o próximo elo
    // - se errou ou já está no finalizador: ignora (o buffer da Aula 32 guarda o aperto)
  }

  void comecarGolpe(String nome) {
    golpeNome = nome;
    quadroGolpe = 0;
    _acertouElo = false;
    jaAcertou.clear();
  }

  void registrarAcerto(Brigao alvo) {
    jaAcertou.add(alvo);
    _acertouElo = true;
    // FAÇA: o finalizador derruba (alvo.derrubar(direcao)); os outros só atordoam
  }
}
""")],
gabarito=[("apertouSoco e registrarAcerto", r"""  void apertouSoco() {
    if (golpeNome == null) {
      _elo = 0;
      comecarGolpe(cadeia[0]);
      return;
    }
    final g = golpes[golpeNome]!;
    final depoisDoAtivo = quadroGolpe > g.preparacao + g.ativo;
    if (_acertouElo && depoisDoAtivo && _elo < cadeia.length - 1) {
      _elo++;
      comecarGolpe(cadeia[_elo]);
    }
  }

  void registrarAcerto(Brigao alvo) {
    jaAcertou.add(alvo);
    _acertouElo = true;
    combo.somar();
    if (golpeNome == 'finalizador') {
      alvo.derrubar(olhaDireita ? 1 : -1);
    } else {
      alvo.atordoar(16);
    }
  }

// No inimigo:
  void derrubar(int direcao) {
    estado = EstadoBrigao.derrubado;
    vz = 10; vx = 6.0 * direcao;      // arco: z sobe e cai
    quadroNoEstado = 0;
  }
// derrubado: quando z volta a 0, fica 40 quadros no chão; depois levantando: 30 quadros invencível, piscando.
// Ao fim do golpe (quadroGolpe > g.total) sem novo aperto: golpeNome = null e _elo = 0.""")],
pronto=["Apertar soco encadeia jab, jab, gancho e finalizador quando os golpes acertam", "Errar um golpe volta a cadeia ao começo", "Inimigos derrubados voam em arco e levantam invencíveis", "O arremesso derruba outros gatos e o contador de combo aparece"],
quiz=[
("Quando a cadeia avança para o próximo golpe?", ["A cada aperto, sempre", "Só se o golpe anterior acertou e o aperto veio na janela", "Só no finalizador"], 1,
 "Errar quebra a cadeia: o jogador precisa acertar para ganhar o golpe seguinte."),
("Por que o inimigo fica invencível ao levantar?", ["Para não dar para prendê-lo no chão para sempre", "Para economizar processamento", "Para a animação ficar bonita"], 0,
 "Sem essa janela, um jogador poderia bater num inimigo caído sem parar."),
("Para que serve a lista jaAcertou de cada golpe?", ["Contar a pontuação", "Não acertar o mesmo inimigo duas vezes no mesmo golpe", "Escolher o alvo da IA"], 1,
 "Um golpe acerta todos na área, mas cada um só uma vez."),
]
)

aula(
id=37, parte=9, titulo="Bando de inimigos: cercar e atacar na vez",
resumo="Só dois inimigos atacam ao mesmo tempo (tickets de ataque), os outros cercam em posições em volta do caramelo, e cada tipo de inimigo tem seu jeito de brigar.",
usa=["Aulas 22, 34 e 36"],
teoria=r"""
<p>Com seis gatos na tela, se todos atacarem juntos, o jogador perde sem entender por quê. Os beat ’em ups clássicos resolvem isso com uma regra simples: <b>poucos atacam por vez</b>, e os outros fazem cena.</p>
<h4>Tickets de ataque</h4>
<p>Um componente <code>Diretor</code> distribui no máximo <b>2 tickets</b> por jogador. O inimigo só ataca se tiver um ticket; quando o ataque acaba ou ele apanha, devolve. Quem não tem ticket fica rondando, ameaça, recua. O jogador sente um bando perigoso, mas sempre consegue reagir.</p>
<h4>Cercar em vagas</h4>
<p>Em volta do caramelo existem <b>vagas</b>: duas na frente e duas atrás, a uns 140 px, em profundidades um pouco diferentes. Cada inimigo sem ticket vai para a vaga livre mais perto. Isso espalha o bando e evita o "trem de gatos" todos na mesma linha.</p>
<pre data-lang="text">        vaga 3        vaga 1
            \          /
   vaga 4 — CARAMELO — vaga 2      (a frente muda com o lado para onde ele olha)</pre>
<h4>Tipos de inimigo</h4>
<table class="tab"><thead><tr><th>Inimigo</th><th>Jeito</th><th>Vida</th></tr></thead><tbody>
<tr><td>Gato de rua</td><td>Arranhão rápido, foge depois de bater</td><td>40</td></tr>
<tr><td>Gato grandão</td><td>Lento, golpe forte, não é derrubado por golpe fraco</td><td>120</td></tr>
<tr><td>Pombo</td><td>Fica no ar (z alto) e mergulha em linha reta</td><td>20</td></tr>
<tr><td>Gata líder</td><td>Chama reforços com metade da vida</td><td>90</td></tr>
</tbody></table>
<p>Todos usam a mesma base <code>Brigao</code> e o mesmo <code>Controle</code>, como a IA da Aula 34: o tipo muda só os pesos das decisões e a ficha dos golpes.</p>
<p class="nota">Teste com 8 inimigos na tela. Se o jogador apanha de vários ao mesmo tempo, o diretor está distribuindo tickets demais.</p>
""",
passos=[
"Crie <code>lib/ia/diretor.dart</code> e <code>lib/ia/inimigo_briga.dart</code>.",
"FAÇA: complete o <code>Diretor</code> com no máximo 2 tickets por jogador.",
"FAÇA: complete a escolha de vaga livre mais próxima.",
"Faça o inimigo sem ticket rondar a vaga (pequenos passos e pausas) e o com ticket se aproximar e atacar.",
"Crie os quatro tipos da tabela mudando só vida, pesos e golpes.",
"Coloque 8 inimigos e jogue: ajuste até que o bando pareça perigoso sem ser injusto.",
],
arquivos=[("lib/ia/diretor.dart", r"""import 'package:flame/components.dart';

import '../brigao.dart';

class Diretor extends Component {
  Diretor({this.maxTickets = 2});
  final int maxTickets;
  final _tickets = <Brigao, Set<Brigao>>{};   // jogador -> inimigos com ticket

  bool pedir(Brigao inimigo, Brigao jogador) {
    // FAÇA: dá o ticket se o jogador tem menos de maxTickets atacantes
    return false;
  }

  void devolver(Brigao inimigo) {
    for (final s in _tickets.values) {
      s.remove(inimigo);
    }
  }

  /// Vagas em volta do jogador: frente perto/longe e trás perto/longe.
  List<Vector2> vagas(Brigao j) {
    final f = j.olhaDireita ? 1.0 : -1.0;
    return [
      Vector2(j.chao.x + 140 * f, j.chao.y - 25),
      Vector2(j.chao.x + 140 * f, j.chao.y + 25),
      Vector2(j.chao.x - 140 * f, j.chao.y - 25),
      Vector2(j.chao.x - 140 * f, j.chao.y + 25),
    ];
  }

  Vector2 vagaPara(Brigao inimigo, Brigao jogador, Iterable<Brigao> outros) {
    // FAÇA: vaga mais perto do inimigo que nenhum outro inimigo esteja usando (a menos de 40 px)
    return vagas(jogador).first;
  }
}
""")],
gabarito=[("pedir e vagaPara", r"""  bool pedir(Brigao inimigo, Brigao jogador) {
    final s = _tickets.putIfAbsent(jogador, () => <Brigao>{});
    if (s.contains(inimigo)) return true;
    if (s.length >= maxTickets) return false;
    s.add(inimigo);
    return true;
  }

  Vector2 vagaPara(Brigao inimigo, Brigao jogador, Iterable<Brigao> outros) {
    final livres = vagas(jogador).where((v) => outros
        .where((o) => o != inimigo)
        .every((o) => o.chao.distanceTo(v) > 40)).toList();
    final lista = livres.isEmpty ? vagas(jogador) : livres;
    lista.sort((a, b) => a.distanceTo(inimigo.chao).compareTo(b.distanceTo(inimigo.chao)));
    return lista.first;
  }

// No inimigo, a cada 20 quadros:
//   temTicket = diretor.pedir(this, alvo);
//   alvoDoPasso = temTicket ? alvo.chao (encostar e atacar) : diretor.vagaPara(this, alvo, bando);
// Ao terminar o ataque ou apanhar: diretor.devolver(this).""")],
pronto=["Nunca mais de 2 inimigos atacam o mesmo jogador ao mesmo tempo", "Os outros se espalham nas vagas em volta, sem fila", "Os quatro tipos brigam de jeitos diferentes", "Com 8 inimigos o bando assusta, mas dá para vencer"],
quiz=[
("Para que servem os tickets de ataque?", ["Limitar quantos inimigos atacam ao mesmo tempo", "Contar os pontos", "Escolher a música"], 0,
 "Com poucos atacando por vez, o jogador sempre consegue reagir."),
("Por que mandar os inimigos sem ticket para vagas em volta do caramelo?", ["Para eles não formarem uma fila na mesma linha", "Para ficarem invencíveis", "Para economizar memória"], 0,
 "As vagas espalham o bando pela tela, como nos clássicos."),
("Como criar o gato grandão sem escrever uma IA nova?", ["Mudando só vida, pesos das decisões e fichas dos golpes", "Copiando o jogo inteiro", "Usando Forge2D"], 0,
 "A base é a mesma; cada tipo muda só os dados."),
]
)

aula(
id=38, parte=9, titulo="Trechos, trava de câmera e chefe",
resumo="A rua dividida em trechos que travam a câmera até o bando cair, caixas e latas com itens, e um chefe com golpes avisados e fases de vida.",
usa=["Aulas 28, 33 e 37"],
teoria=r"""
<p>O ritmo de um beat ’em up vem de uma alternância simples: <b>andar, parar e brigar, andar de novo</b>. Quem controla isso é a câmera.</p>
<h4>Trava de câmera</h4>
<p>A fase é dividida em <b>trechos</b>, marcados no Ateliê de Mapas com objetos (ou numa lista no código). Quando o caramelo chega ao fim de um trecho:</p>
<ol>
<li>a câmera para de avançar e o caramelo não passa da borda da tela;</li>
<li>as ondas do trecho entram pelos dois lados;</li>
<li>com a última onda derrotada, aparece a seta <b>SIGA →</b> e a câmera volta a seguir.</li>
</ol>
<p>A câmera só anda para a frente, nunca volta: o jogador não pode recuar para fugir da briga.</p>
<h4>Objetos quebráveis</h4>
<p>Latas de lixo e caixas apanham como inimigos (área de dano, vida pequena) e soltam um item: osso cura um pouco, osso dourado cura muito, moeda dá pontos. Eles também servem para dar respiro ao jogador entre ondas.</p>
<h4>O chefe</h4>
<ul>
<li><b>Golpe avisado:</b> antes de cada ataque forte, o chefe pisca ou se agacha por uns 25 quadros. O jogador precisa ter chance de ver e reagir.</li>
<li><b>Padrões:</b> investida que atravessa a tela, pisão que atinge uma área em volta, arranhão em sequência. Ele alterna os padrões em ordem com um pouco de sorteio.</li>
<li><b>Fases de vida:</b> com metade da vida, fica mais rápido e chama dois gatos de reforço. Muda a barra de vida de cor para o jogador perceber.</li>
<li><b>Resistência a combo:</b> depois de 4 golpes seguidos, ele se solta com um empurrão em volta. Sem isso, o chefe morre preso numa cadeia infinita.</li>
</ul>
<p class="nota">O chefe tem barra de vida própria, grande, no topo da tela, com o nome. É um detalhe pequeno que muda a sensação da luta.</p>
""",
passos=[
"Marque 4 trechos na rua do Ateliê de Mapas com objetos de chegada (ou uma lista de x no código), cada um com 2 ou 3 ondas.",
"FAÇA: complete o <code>Trechos</code>: trava, ondas, SIGA → e câmera que só avança.",
"Espalhe latas e caixas quebráveis com itens.",
"FAÇA: complete o chefe com aviso antes do golpe, os três padrões e a fase de metade da vida.",
"Faça o chefe se soltar depois de 4 golpes seguidos.",
"Jogue a fase inteira e marque o tempo: entre 4 e 7 minutos é um bom tamanho.",
],
arquivos=[("lib/fase/trechos.dart", r"""import 'package:flame/components.dart';

import '../briga_game.dart';

class Trecho {
  Trecho(this.fimX, this.ondas);
  final double fimX;                     // onde a câmera trava
  final List<List<String>> ondas;        // tipos de inimigo de cada onda
}

class Trechos extends Component with HasGameReference<BrigaGame> {
  Trechos(this.lista);
  final List<Trecho> lista;
  int atual = 0, onda = 0;
  bool travado = false;
  double cameraX = 480;

  @override
  void update(double dt) {
    final g = game;
    final x = g.jogadoresX;              // x do jogador mais à frente
    // FAÇA:
    // - sem trava: cameraX = max(cameraX, x - 200), limitada ao fimX do trecho atual - 480
    // - ao chegar no fimX: travar e soltar a primeira onda (g.soltarOnda(tipos))
    // - travado e g.semInimigos: próxima onda ou, se acabou, destrava, mostra SIGA → e avança o trecho
    g.camera.viewfinder.position = Vector2(cameraX, 270);
  }
}
""")],
gabarito=[("Trechos.update", r"""  @override
  void update(double dt) {
    final g = game;
    if (atual >= lista.length) return;
    final t = lista[atual];
    if (!travado) {
      cameraX = (g.jogadoresX - 200).clamp(cameraX, t.fimX - 480);   // só avança
      if (cameraX >= t.fimX - 480 - 1) {
        travado = true;
        onda = 0;
        g.soltarOnda(t.ondas[0]);
      }
    } else if (g.semInimigos) {
      onda++;
      if (onda < t.ondas.length) {
        g.soltarOnda(t.ondas[onda]);
      } else {
        travado = false;
        atual++;
        g.overlays.add('siga');           // some sozinho depois de 2 s
      }
    }
    g.camera.viewfinder.position = Vector2(cameraX, 270);
  }
// Os jogadores ficam presos à tela: chao.x entre cameraX - 450 e cameraX + 450."""), ("Chefe: aviso e padrões", r"""enum PadraoChefe { investida, pisao, arranhoes }

int _aviso = 0;
PadraoChefe? _proximo;

void escolherAtaque() {
  final opcoes = metadeVida
      ? [PadraoChefe.investida, PadraoChefe.pisao, PadraoChefe.arranhoes, PadraoChefe.investida]
      : [PadraoChefe.arranhoes, PadraoChefe.pisao, PadraoChefe.investida];
  _proximo = opcoes[rnd.nextInt(opcoes.length)];
  _aviso = metadeVida ? 18 : 25;           // quadros piscando antes do golpe
}

// no quadro(): enquanto _aviso > 0 -> pisca (opacity alterna) e _aviso--;
// quando chega a 0 -> executa _proximo.
// Ao cair para metade da vida pela primeira vez: metadeVida = true; chamar 2 gatos; barra muda de cor.""")],
pronto=["A câmera trava em cada trecho, solta as ondas e libera com SIGA →", "A câmera nunca anda para trás", "Latas e caixas quebram e soltam itens", "O chefe avisa antes dos golpes, muda na metade da vida e se solta de combos longos"],
quiz=[
("Por que a câmera de um beat ’em up só anda para a frente?", ["Para o jogador não fugir da briga voltando", "Por limitação da Flame", "Para economizar memória"], 0,
 "A câmera que não volta mantém o ritmo e impede fugir das ondas."),
("Para que serve o aviso antes do golpe forte do chefe?", ["Enfeite", "Dar tempo ao jogador de ver e reagir", "Carregar a animação"], 1,
 "Golpe forte sem aviso parece injusto; com aviso, vira desafio."),
("Por que o chefe se solta depois de alguns golpes seguidos?", ["Para não morrer preso numa cadeia infinita", "Para dar pontos extras", "Por causa da câmera"], 0,
 "A resistência a combo obriga o jogador a variar e se defender."),
]
)

aula(
id=39, parte=9, titulo="Dois jogadores e pontuação",
resumo="Cooperativo na mesma tela, com câmera para os dois, inimigos dividindo a atenção, golpe de desespero que gasta vida, pontuação e ranking da turma.",
usa=["Aulas 15, 23, 34 e 38"],
teoria=r"""
<p>Beat 'em up é o gênero cooperativo por excelência: duas pessoas lado a lado no fliperama. Com a base que você já tem, o segundo jogador custa pouco.</p>
<h4>O segundo jogador</h4>
<ul>
<li><b>Mesmo personagem, outra cor:</b> o caramelo do P2 é o mesmo sprite com a paleta trocada (um vira-lata preto). No Ateliê, basta exportar uma cópia com as cores trocadas.</li>
<li><b>Controles:</b> P1 em WASD + J/K/L, P2 nas setas + 1/2/3, ou dois controles de videogame.</li>
<li><b>Câmera:</b> segue o jogador mais à frente, mas nenhum dos dois pode sair pela esquerda: quem fica para trás é empurrado pela borda.</li>
<li><b>Inimigos:</b> cada um escolhe o jogador mais perto, e o diretor da Aula 37 dá 2 tickets <b>por jogador</b>.</li>
<li><b>Mais inimigos com dois:</b> as ondas ganham 50% a mais de gatos quando há P2.</li>
</ul>
<h4>Golpe de desespero</h4>
<p>Soco + pulo juntos: o caramelo gira e derruba todos em volta, mas <b>gasta um pouco da própria vida</b>. É a saída de emergência quando o bando cerca. O custo impede que vire o único golpe usado.</p>
<h4>Pontuação</h4>
<table class="tab"><thead><tr><th>Ação</th><th>Pontos</th></tr></thead><tbody>
<tr><td>Cada acerto</td><td>10 × tamanho do combo atual (até ×10)</td></tr>
<tr><td>Inimigo derrotado</td><td>100 a 500, conforme o tipo</td></tr>
<tr><td>Chefe</td><td>5.000</td></tr>
<tr><td>Fase sem perder vida</td><td>+2.000</td></tr>
</tbody></table>
<p>No fim, a tela de resultado mostra os pontos de cada jogador, o maior combo e o tempo. O recorde fica no aparelho (Aula 15), e o ranking da turma pode ir para o Supabase da Oficina 2, com apelido.</p>
<p class="nota">Ponha "fogo amigo" como opção desligada por padrão: com ele ligado, o golpe de um jogador também acerta o outro. Turmas competitivas adoram.</p>
""",
passos=[
"Crie o segundo caramelo com outra paleta no Ateliê de Sprites e exporte.",
"FAÇA: ligue o P2 ao teclado (setas + 1/2/3) e à tela de seleção (1 ou 2 jogadores).",
"FAÇA: câmera pelo jogador mais à frente, com a borda esquerda empurrando quem ficou para trás.",
"Faça os inimigos escolherem o jogador mais perto e as ondas crescerem 50% com dois jogadores.",
"Crie o golpe de desespero (soco + pulo) que gasta vida.",
"Monte a pontuação, a tela de resultado e o recorde salvo; opcional: ranking da turma no Supabase.",
],
arquivos=[("lib/pontos.dart", r"""class Pontuacao {
  int pontos = 0;
  int combo = 0;
  int maiorCombo = 0;
  int _semAcertar = 0;      // quadros desde o último acerto

  void acerto() {
    // FAÇA: soma o combo, guarda o maior e soma 10 × combo (até ×10)
  }

  void derrotou(String tipo) {
    pontos += switch (tipo) {
      'gato' => 100,
      'grandao' => 300,
      'pombo' => 150,
      'lider' => 500,
      'chefe' => 5000,
      _ => 100,
    };
  }

  /// Chamado a cada quadro de lógica.
  void quadro() {
    // FAÇA: depois de 60 quadros sem acertar, o combo volta a 0
  }
}
""")],
gabarito=[("Pontuacao", r"""  void acerto() {
    combo++;
    _semAcertar = 0;
    if (combo > maiorCombo) maiorCombo = combo;
    pontos += 10 * combo.clamp(1, 10);
  }

  void quadro() {
    if (combo == 0) return;
    _semAcertar++;
    if (_semAcertar > 60) combo = 0;
  }"""), ("Câmera e borda com dois jogadores", r"""double get jogadoresX => jogadores.map((j) => j.chao.x).reduce(max);

// depois de mover a câmera (Trechos), segura os dois na tela:
for (final j in jogadores) {
  j.chao.x = j.chao.x.clamp(trechos.cameraX - 450, trechos.cameraX + 450);
}

// inimigo escolhe o alvo mais perto:
Brigao alvoMaisPerto(Brigao inimigo) => jogadores.where((j) => j.vida > 0)
    .reduce((a, b) => a.chao.distanceTo(inimigo.chao) < b.chao.distanceTo(inimigo.chao) ? a : b);""")],
pronto=["Dois jogadores jogam juntos na mesma tela, com a câmera respeitando os dois", "Os inimigos dividem a atenção e as ondas crescem com dois jogadores", "O golpe de desespero salva do cerco, mas custa vida", "A tela de resultado mostra pontos, maior combo e tempo, e o recorde fica salvo"],
quiz=[
("No cooperativo, quem decide para onde a câmera vai?", ["O jogador 1", "O jogador mais à frente, com a borda empurrando quem ficou atrás", "Uma câmera fixa"], 1,
 "A câmera acompanha o progresso e não deixa ninguém sair pela esquerda."),
("Por que o golpe de desespero gasta vida?", ["Para não virar o único golpe usado", "Para ficar mais fácil", "Por limitação técnica"], 0,
 "O custo faz dele uma saída de emergência, não a solução para tudo."),
("Como os tickets funcionam com dois jogadores?", ["2 tickets no total", "2 tickets por jogador", "Sem limite"], 1,
 "Cada jogador enfrenta no máximo dois atacantes por vez."),
]
)
