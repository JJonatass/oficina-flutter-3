from aulas_p1p2 import aula

# ---------------------------------------------------------------- PARTE 13 · CARTAS
aula(
id=55, parte=13, titulo="As Cartas do Caramelo: baralho, mão e arrastar",
resumo="Um jogo inteiro em Flutter puro: pilha de compra, mão, descarte, embaralhar com semente, a mão em leque animada e arrastar a carta até o alvo.",
usa=["Aulas 7 e 20", "Oficina Flutter · widgets, gestos e animações"],
teoria=r"""
<p>O nono jogo, <b>As Cartas do Caramelo</b>, é um jogo de montar baralho no estilo Slay the Spire: o caramelo enfrenta gatos jogando cartas de ataque e defesa, e o baralho cresce a cada vitória. Quase não há Flame aqui. Cartas são <b>widgets</b>, e o Flutter faz isso melhor que qualquer motor de jogo.</p>
<h4>As quatro pilhas</h4>
<table class="tab"><thead><tr><th>Pilha</th><th>O que acontece</th></tr></thead><tbody>
<tr><td>Compra</td><td>No começo do turno, compra 5 cartas daqui. Se acabar, o descarte é embaralhado e volta.</td></tr>
<tr><td>Mão</td><td>As cartas que podem ser jogadas neste turno.</td></tr>
<tr><td>Descarte</td><td>Cartas jogadas e as que sobraram na mão no fim do turno.</td></tr>
<tr><td>Exílio</td><td>Cartas que somem pelo resto do combate (algumas cartas fortes "se exilam" ao serem jogadas).</td></tr>
</tbody></table>
<h4>Embaralhar direito</h4>
<p>O embaralhamento de Fisher-Yates troca cada posição com uma posição sorteada entre ela e o fim. É rápido e justo (toda ordem tem a mesma chance). Com <code>Random(semente)</code>, a mesma semente dá a mesma partida, como no roguelike da Parte 6.</p>
<h4>A mão em leque</h4>
<p>Cada carta da mão fica um pouco girada e deslocada, formando um leque. A posição depende do índice e de quantas cartas há: com 3 cartas o leque é estreito; com 8, as cartas se sobrepõem. Usando <code>AnimatedPositioned</code> e <code>AnimatedRotation</code>, cada carta desliza sozinha para o lugar novo quando a mão muda.</p>
<h4>Jogar arrastando</h4>
<p>A carta é um <code>Draggable</code>; o inimigo e a área do caramelo são <code>DragTarget</code>. Carta de ataque só é aceita por inimigos; de defesa, pela área do caramelo. Soltar fora devolve a carta à mão com animação. Ao passar o dedo, a carta sobe e cresce para ser lida.</p>
<p class="nota">A lógica (pilhas, energia, efeitos) fica num Cubit e em classes puras de Dart; os widgets só mostram o estado e mandam ações. Isso vai permitir simular partidas na Aula 59.</p>
""",
passos=[
"Crie o projeto <code>cartas_do_caramelo</code> só com Flutter e <code>flutter_bloc</code> (a Flame entra só para efeitos, se quiser).",
"Crie <code>lib/regras/pilhas.dart</code> com as quatro pilhas.",
"FAÇA: complete o embaralhamento de Fisher-Yates e a compra que reembaralha o descarte.",
"FAÇA: complete o widget <code>Mao</code> com o leque animado.",
"Faça as cartas serem arrastáveis e o inimigo e o caramelo aceitarem só o tipo certo.",
"Desenhe a carta: custo no canto, nome, arte (sprite do Ateliê), texto do efeito e borda pela raridade.",
],
arquivos=[("lib/regras/pilhas.dart", r"""import 'dart:math';

import 'carta.dart';

class Pilhas {
  Pilhas(List<Carta> baralho, this.rnd) : compra = [...baralho] {
    embaralhar(compra);
  }

  final Random rnd;
  final List<Carta> compra;
  final mao = <Carta>[], descarte = <Carta>[], exilio = <Carta>[];

  /// Fisher-Yates: troca cada posição i com uma sorteada entre i e o fim.
  void embaralhar(List<Carta> l) {
    // FAÇA
  }

  /// Compra [n] cartas; se a pilha de compra acabar, o descarte é embaralhado e vira compra.
  void comprar(int n) {
    // FAÇA (limite de 10 cartas na mão)
  }

  void fimDoTurno() {
    descarte.addAll(mao);
    mao.clear();
  }
}
"""), ("lib/ui/mao.dart", r"""import 'dart:math';

import 'package:material_ui/material_ui.dart';

import '../regras/carta.dart';
import 'carta_widget.dart';

class Mao extends StatelessWidget {
  const Mao({super.key, required this.cartas, required this.largura});
  final List<Carta> cartas;
  final double largura;

  @override
  Widget build(BuildContext context) {
    final n = cartas.length;
    return SizedBox(
      height: 220,
      child: Stack(clipBehavior: Clip.none, children: [
        for (var i = 0; i < n; i++)
          // FAÇA: AnimatedPositioned + AnimatedRotation para cada carta
          //  - t = n == 1 ? 0 : i / (n - 1) - 0.5        (de -0,5 a 0,5)
          //  - espaço entre cartas = min(130, (largura - 160) / max(n - 1, 1))
          //  - left = centro + (i - (n - 1) / 2) * espaço - 70
          //  - giro = t * 0.35 (radianos)  e  top = 20 + (t * t) * 80 (arco)
          Positioned(left: i * 40.0, top: 20, child: CartaArrastavel(carta: cartas[i])),
      ]),
    );
  }
}
""")],
gabarito=[("embaralhar e comprar", r"""  void embaralhar(List<Carta> l) {
    for (var i = 0; i < l.length - 1; i++) {
      final j = i + rnd.nextInt(l.length - i);
      final t = l[i];
      l[i] = l[j];
      l[j] = t;
    }
  }

  void comprar(int n) {
    for (var k = 0; k < n; k++) {
      if (mao.length >= 10) return;
      if (compra.isEmpty) {
        if (descarte.isEmpty) return;
        compra.addAll(descarte);
        descarte.clear();
        embaralhar(compra);
      }
      mao.add(compra.removeLast());
    }
  }"""), ("Mao.build (leque)", r"""        for (var i = 0; i < n; i++)
          Builder(builder: (context) {
            final t = n == 1 ? 0.0 : i / (n - 1) - 0.5;
            final espaco = min(130.0, (largura - 160) / max(n - 1, 1));
            final centro = largura / 2;
            return AnimatedPositioned(
              key: ValueKey(cartas[i].id),        // cada carta tem um id único
              duration: const Duration(milliseconds: 250),
              curve: Curves.easeOutCubic,
              left: centro + (i - (n - 1) / 2) * espaco - 70,
              top: 20 + t * t * 80,
              child: AnimatedRotation(
                turns: t * 0.35 / (2 * pi),
                duration: const Duration(milliseconds: 250),
                child: CartaArrastavel(carta: cartas[i]),
              ),
            );
          }),

// CartaArrastavel: Draggable<Carta>(data: carta, feedback: CartaWidget(carta, escala: 1.15),
//   childWhenDragging: Opacity(opacity: 0.25, child: CartaWidget(carta)), child: CartaWidget(carta))
// Inimigo: DragTarget<Carta>(onWillAcceptWithDetails: (d) => d.data.alvo == AlvoCarta.inimigo, onAcceptWithDetails: ...)""")],
pronto=["Comprar 5, descartar no fim do turno e reembaralhar quando a compra acaba funcionam", "A mesma semente gera a mesma ordem de cartas", "A mão se abre em leque e se rearruma animando", "Arrastar uma carta de ataque só funciona sobre um inimigo, e soltar fora a devolve"],
quiz=[
("O que acontece quando a pilha de compra acaba?", ["O jogo termina", "O descarte é embaralhado e vira a nova pilha de compra", "Compra-se do exílio"], 1,
 "É o ciclo do baralho: as cartas voltam a ser compradas."),
("Por que usar Fisher-Yates para embaralhar?", ["É rápido e toda ordem tem a mesma chance", "É o único que funciona em Dart", "Porque usa menos memória"], 0,
 "Trocar cada posição com uma sorteada até o fim dá um embaralhamento justo."),
("Qual widget deixa a carta deslizar sozinha para a nova posição na mão?", ["Container", "AnimatedPositioned", "Draggable"], 1,
 "Ao mudar left e top, o AnimatedPositioned anima a transição."),
]
)

aula(
id=56, parte=13, titulo="Cartas como dados e a fila de efeitos",
resumo="Custo de energia, efeitos combináveis (dano, bloqueio, comprar, aplicar estado) e uma fila que resolve um efeito por vez, com animação, na ordem certa.",
usa=["Aulas 31, 52 e 55"],
teoria=r"""
<p>Como as habilidades do RPG (Aula 52), cada carta é uma <b>ficha de dados</b>: custo, alvo e uma lista de efeitos. Uma carta nova é uma linha; centenas de cartas cabem num arquivo.</p>
<table class="tab"><thead><tr><th>Carta</th><th>Custo</th><th>Efeitos</th></tr></thead><tbody>
<tr><td>Mordida</td><td>1</td><td>6 de dano</td></tr>
<tr><td>Rolar no Chão</td><td>1</td><td>5 de bloqueio</td></tr>
<tr><td>Latido Assustador</td><td>1</td><td>aplica 2 de Fraco · compra 1</td></tr>
<tr><td>Abocanhada Dupla</td><td>2</td><td>5 de dano · 5 de dano</td></tr>
<tr><td>Uivo da Lua</td><td>2</td><td>ganha 2 de Força · exila</td></tr>
</tbody></table>
<h4>Energia e bloqueio</h4>
<ul>
<li><b>Energia:</b> 3 por turno. Cada carta custa energia; sem energia, só sobra encerrar o turno. Escolher o que jogar com 3 de energia é o coração do jogo.</li>
<li><b>Bloqueio:</b> absorve dano antes da vida e <b>some no começo do seu próximo turno</b>. Defender é sempre para o turno do inimigo que vem.</li>
</ul>
<h4>A fila de efeitos</h4>
<p>Jogar "Abocanhada Dupla" não aplica 10 de dano de uma vez: são dois golpes de 5, cada um com animação e número. E alguns efeitos disparam outros (uma relíquia que dá bloqueio ao comprar uma carta, por exemplo). Por isso os efeitos entram numa <b>fila</b>:</p>
<ol>
<li>jogar a carta põe os efeitos dela no fim da fila;</li>
<li>o motor tira o primeiro efeito, aplica, espera a animação e avisa quem reage (relíquias, estados);</li>
<li>reações entram na fila também, e o motor continua até a fila esvaziar.</li>
</ol>
<p>Com a fila, a ordem é sempre previsível, e ninguém joga outra carta no meio da resolução.</p>
<p class="nota">As palavras-chave dos textos (Fraco, Força, Exila) aparecem em negrito, e ao segurar o dedo nelas surge uma explicação curta. O jogador aprende as regras pela própria carta.</p>
""",
passos=[
"Crie <code>lib/regras/carta.dart</code> com a ficha da carta e os tipos de efeito.",
"Escreva o baralho inicial: 5 Mordidas, 4 Rolar no Chão e 1 Latido Assustador.",
"FAÇA: complete o <code>Motor</code> com a fila de efeitos e a espera da animação de cada um.",
"FAÇA: complete o dano com bloqueio e a energia por turno.",
"Gere o texto da carta a partir dos efeitos (\"6 de dano\", \"compra 1\") com as palavras-chave em negrito.",
"Mostre a energia (3/3), o bloqueio sobre a vida e um botão Encerrar turno.",
],
arquivos=[("lib/regras/carta.dart", r"""enum AlvoCarta { inimigo, proprio, todos }
enum TipoEfeito { dano, bloqueio, comprar, aplicar, forca }

class Efeito {
  const Efeito(this.tipo, this.valor, {this.estado});
  final TipoEfeito tipo;
  final int valor;
  final String? estado;       // 'fraco', 'vulneravel' para TipoEfeito.aplicar
}

class Carta {
  Carta(this.nome, this.custo, this.alvo, this.efeitos, {this.exila = false, this.raridade = 0})
      : id = _proximo++;
  static int _proximo = 0;
  final int id;
  final String nome;
  final int custo;
  final AlvoCarta alvo;
  final List<Efeito> efeitos;
  final bool exila;
  final int raridade;         // 0 comum, 1 incomum, 2 rara
}

Carta mordida() => Carta('Mordida', 1, AlvoCarta.inimigo, const [Efeito(TipoEfeito.dano, 6)]);
Carta rolar() => Carta('Rolar no Chão', 1, AlvoCarta.proprio, const [Efeito(TipoEfeito.bloqueio, 5)]);
// FAÇA: latidoAssustador(), abocanhadaDupla(), uivoDaLua()
"""), ("lib/regras/motor.dart", r"""import 'dart:collection';

import 'carta.dart';
import 'combatente.dart';

class EfeitoNaFila {
  EfeitoNaFila(this.efeito, this.autor, this.alvo);
  final Efeito efeito;
  final Combatente autor, alvo;
}

class Motor {
  Motor({required this.animar});
  final Future<void> Function(EfeitoNaFila e, int resultado) animar;   // a tela anima e completa
  final fila = Queue<EfeitoNaFila>();
  bool resolvendo = false;

  Future<void> jogar(Carta c, Combatente caramelo, Combatente alvo) async {
    // FAÇA: se resolvendo, ignora; põe todos os efeitos de c na fila; resolve
  }

  Future<void> resolver() async {
    // FAÇA: enquanto a fila tiver efeitos: tira o primeiro, aplica (dano passa pelo bloqueio,
    //       força soma no dano, fraco tira 25%), await animar(e, resultado)
  }
}
""")],
gabarito=[("Motor.jogar e resolver", r"""  Future<void> jogar(Carta c, Combatente caramelo, Combatente alvo) async {
    if (resolvendo || caramelo.energia < c.custo) return;
    caramelo.energia -= c.custo;
    for (final e in c.efeitos) {
      fila.add(EfeitoNaFila(e, caramelo, e.tipo == TipoEfeito.bloqueio || e.tipo == TipoEfeito.forca ? caramelo : alvo));
    }
    await resolver();
  }

  Future<void> resolver() async {
    resolvendo = true;
    while (fila.isNotEmpty) {
      final f = fila.removeFirst();
      var resultado = f.efeito.valor;
      switch (f.efeito.tipo) {
        case TipoEfeito.dano:
          var d = f.efeito.valor + f.autor.forca;
          if (f.autor.temEstado('fraco')) d = (d * 0.75).floor();
          if (f.alvo.temEstado('vulneravel')) d = (d * 1.5).floor();
          final absorvido = d.clamp(0, f.alvo.bloqueio);
          f.alvo.bloqueio -= absorvido;
          f.alvo.vida -= d - absorvido;
          resultado = d - absorvido;
        case TipoEfeito.bloqueio:
          f.alvo.bloqueio += f.efeito.valor;
        case TipoEfeito.comprar:
          f.autor.comprar?.call(f.efeito.valor);
        case TipoEfeito.aplicar:
          f.alvo.aplicar(f.efeito.estado!, f.efeito.valor);
        case TipoEfeito.forca:
          f.alvo.forca += f.efeito.valor;
      }
      await animar(f, resultado);
    }
    resolvendo = false;
  }
// Começo do turno do caramelo: energia = 3; bloqueio = 0; comprar(5).""")],
pronto=["As cartas iniciais funcionam como dados, sem código especial por carta", "Os efeitos resolvem um por vez, com animação, na ordem da fila", "Bloqueio absorve dano e some no começo do próximo turno", "Energia limita as cartas e o texto da carta é gerado pelos efeitos"],
quiz=[
("Por que resolver os efeitos numa fila?", ["Para a ordem ser previsível e cada efeito ter sua animação", "Para gastar menos memória", "Porque o Flutter exige"], 0,
 "Um efeito por vez, inclusive as reações, sem atropelos."),
("Quando o bloqueio some?", ["No fim do combate", "No começo do próximo turno de quem tem o bloqueio", "Nunca"], 1,
 "Bloquear protege durante o turno do inimigo que vem logo depois."),
("Com 6 de dano, 2 de Força e o atacante Fraco (−25%), quanto sai?", ["6", "8", "4"], 0,
 "(6 + 2) × 0,75 = 6."),
]
)

aula(
id=57, parte=13, titulo="Inimigos com intenções",
resumo="O inimigo mostra o que vai fazer no próximo turno, segue padrões próprios, usa estados como Fraco e Vulnerável, e o combate fecha com vitória ou derrota.",
usa=["Aulas 38, 53 e 56"],
teoria=r"""
<p>No jogo de cartas, o inimigo <b>avisa</b> o que vai fazer: um ícone sobre a cabeça dele mostra "vai atacar com 12", "vai se defender" ou "vai ficar mais forte". Isso transforma cada turno num problema de lógica: dá para matar antes? preciso bloquear 12? posso ignorar e atacar?</p>
<h4>Intenções</h4>
<table class="tab"><thead><tr><th>Intenção</th><th>Ícone</th><th>Exemplo</th></tr></thead><tbody>
<tr><td>Ataque</td><td>garra com número</td><td>12 (ou 4 × 3)</td></tr>
<tr><td>Defesa</td><td>escudo</td><td>ganha 10 de bloqueio</td></tr>
<tr><td>Fortalecer</td><td>seta para cima</td><td>ganha 2 de Força</td></tr>
<tr><td>Atrapalhar</td><td>espiral</td><td>aplica Fraco ou põe cartas ruins no seu baralho</td></tr>
</tbody></table>
<p>O número do ataque mostrado já inclui a Força do inimigo e o seu estado Vulnerável: o que o jogador vê é o que vai levar.</p>
<h4>Padrões de cada inimigo</h4>
<ul>
<li><b>Gato de rua:</b> alterna arranhão (7) e arranhão duplo (4 × 2).</li>
<li><b>Gato grandão:</b> defende, depois dá uma patada de 16; nunca usa a mesma intenção três vezes seguidas.</li>
<li><b>Pomba fofoqueira:</b> aplica Fraco no primeiro turno, depois bica (5) com chance de repetir.</li>
<li><b>Chefe, o Rei dos Gatos:</b> a cada 3 turnos fica mais forte; abaixo de metade da vida, chama dois gatos de rua.</li>
</ul>
<p>Um padrão pode ser uma lista em ciclo ou regras com sorteio (Aula 53). O importante é ser <b>legível</b>: o jogador aprende o padrão e se prepara.</p>
<h4>Estados com contagem</h4>
<p><b>Fraco</b> (causa 25% menos dano) e <b>Vulnerável</b> (recebe 50% mais) têm um número de turnos que diminui no fim do turno de quem os tem. <b>Força</b> soma ao dano de cada golpe e não acaba.</p>
<h4>Fim do combate</h4>
<p>Vitória: todos os inimigos com vida 0, e o jogo segue para a recompensa (Aula 58). Derrota: o caramelo cai, a partida acaba e vem a tela de resumo, como no roguelike da Parte 6.</p>
<p class="nota">O turno do inimigo também passa pela fila de efeitos da Aula 56: as mesmas regras de dano, bloqueio e estados valem para os dois lados.</p>
""",
passos=[
"Crie <code>lib/regras/inimigo.dart</code> com intenção, padrão e estados.",
"FAÇA: complete o padrão em ciclo e o padrão com regra de \"não repetir três vezes\".",
"FAÇA: mostre a intenção sobre o inimigo com o número já ajustado por Força e Vulnerável.",
"Faça o turno do inimigo executar a intenção pela fila de efeitos e escolher a próxima.",
"Conte e mostre os turnos restantes de Fraco e Vulnerável nos ícones de estado.",
"Feche o combate com vitória e derrota, e monte um combate com 2 inimigos ao mesmo tempo.",
],
arquivos=[("lib/regras/inimigo.dart", r"""import 'dart:math';

import 'combatente.dart';

enum TipoIntencao { ataque, defesa, fortalecer, atrapalhar }

class Intencao {
  const Intencao(this.tipo, {this.valor = 0, this.vezes = 1, this.estado});
  final TipoIntencao tipo;
  final int valor, vezes;
  final String? estado;
}

class Inimigo extends Combatente {
  Inimigo(super.nome, {required super.vidaMax, required this.padrao, required this.rnd});
  final List<Intencao> padrao;
  final Random rnd;
  int _i = 0;
  final _ultimas = <TipoIntencao>[];
  late Intencao proxima = padrao.first;

  /// Escolhe a próxima intenção: segue o ciclo, mas nunca a mesma três vezes seguidas.
  void escolherProxima() {
    // FAÇA
  }

  /// Valor mostrado no ícone: inclui a Força do inimigo e o Vulnerável/Fraco envolvidos.
  int valorMostrado(Combatente alvo) {
    // FAÇA
    return proxima.valor;
  }
}
""")],
gabarito=[("escolherProxima e valorMostrado", r"""  void escolherProxima() {
    _i = (_i + 1) % padrao.length;
    var candidata = padrao[_i];
    final repetiu = _ultimas.length >= 2 &&
        _ultimas[_ultimas.length - 1] == candidata.tipo &&
        _ultimas[_ultimas.length - 2] == candidata.tipo;
    if (repetiu) {
      final outras = padrao.where((p) => p.tipo != candidata.tipo).toList();
      if (outras.isNotEmpty) candidata = outras[rnd.nextInt(outras.length)];
    }
    _ultimas.add(candidata.tipo);
    if (_ultimas.length > 3) _ultimas.removeAt(0);
    proxima = candidata;
  }

  int valorMostrado(Combatente alvo) {
    if (proxima.tipo != TipoIntencao.ataque) return proxima.valor;
    var d = proxima.valor + forca;
    if (temEstado('fraco')) d = (d * 0.75).floor();
    if (alvo.temEstado('vulneravel')) d = (d * 1.5).floor();
    return d;
  }
// Ícone: proxima.vezes > 1 mostra '${valorMostrado(c)} × ${proxima.vezes}'.""")],
pronto=["Cada inimigo mostra a intenção do próximo turno com o número correto", "Os padrões são legíveis e o grandão nunca repete três vezes", "Fraco e Vulnerável contam turnos e mudam o dano dos dois lados", "Combates com dois inimigos terminam em vitória ou derrota corretamente"],
quiz=[
("Por que o inimigo mostra a intenção?", ["Para cada turno virar um problema de decisão: bloquear, atacar ou se fortalecer", "Para facilitar demais o jogo", "Por limitação técnica"], 0,
 "Saber o próximo golpe transforma o combate em quebra-cabeça."),
("O número mostrado no ícone de ataque deve incluir o quê?", ["Só o valor base", "A Força do inimigo e os estados que mudam o dano", "Nada, é só decorativo"], 1,
 "O jogador planeja com o dano que vai realmente receber."),
("Um padrão de inimigo bom é...", ["Totalmente aleatório", "Legível, para o jogador aprender e se preparar", "Igual para todos os inimigos"], 1,
 "Padrões que dá para aprender recompensam quem presta atenção."),
]
)

aula(
id=58, parte=13, titulo="Montar o baralho: recompensas, relíquias e mapa",
resumo="Escolher 1 entre 3 cartas depois de cada vitória, melhorar e remover cartas, relíquias com efeitos permanentes e um mapa de caminhos gerado com semente.",
usa=["Aulas 20, 22, 23 e 57"],
teoria=r"""
<p>O que torna o jogo de montar baralho viciante é que <b>cada partida monta um baralho diferente</b>. As decisões entre os combates pesam tanto quanto as do combate.</p>
<h4>Recompensa: 1 entre 3</h4>
<p>Depois de cada vitória, aparecem 3 cartas sorteadas; o jogador pega uma ou pula. A raridade sai por pesos (Aula 22): comum 60, incomum 32, rara 8. Pular é uma escolha válida: baralho pequeno compra as melhores cartas mais vezes.</p>
<h4>Melhorar e remover</h4>
<ul>
<li><b>Melhorar</b> (nas fogueiras de descanso): a carta ganha um "+": Mordida+ dá 9 em vez de 6. A ficha guarda a versão melhorada.</li>
<li><b>Remover</b> (na loja): tirar uma Mordida inicial fraca deixa o baralho mais consistente.</li>
</ul>
<h4>Relíquias</h4>
<p>Itens permanentes da partida que reagem a <b>gatilhos</b>: começo do combate, começo do turno, ao jogar uma carta, ao sofrer dano. Elas entram na fila de efeitos da Aula 56 como reações.</p>
<table class="tab"><thead><tr><th>Relíquia</th><th>Gatilho</th><th>Efeito</th></tr></thead><tbody>
<tr><td>Coleira de Couro</td><td>começo do combate</td><td>8 de bloqueio</td></tr>
<tr><td>Osso da Sorte</td><td>começo do turno</td><td>a cada 3 turnos, +1 energia</td></tr>
<tr><td>Rabo Nervoso</td><td>ao jogar 3 ataques no turno</td><td>compra 1</td></tr>
</tbody></table>
<h4>O mapa de caminhos</h4>
<p>A partida é um mapa de nós em andares (15 andares até o chefe). Cada nó é um combate, um combate de elite (mais difícil, dá relíquia), uma loja, uma fogueira ou um evento. Os caminhos se cruzam e o jogador escolhe a rota. Gerado com semente, permite o desafio diário da Aula 23: todos com o mesmo mapa.</p>
<pre data-lang="text">andar 15:            CHEFE
andar 14:   fogueira  fogueira  fogueira
   ...         \    /   \    /
andar 2:   combate  loja   combate
andar 1:   combate  combate  combate</pre>
<p class="nota">Regras simples deixam o mapa justo: o andar 1 só tem combates comuns, há sempre uma fogueira antes do chefe, e não há duas lojas seguidas no mesmo caminho.</p>
""",
passos=[
"FAÇA: complete o sorteio de 3 cartas diferentes com pesos por raridade, e a tela de escolha com o botão Pular.",
"Acrescente a versão melhorada a cada carta e a fogueira (descansar cura 30% ou melhorar uma carta).",
"Crie a loja: cartas, uma relíquia e o serviço de remover carta, pagos com ossos dourados ganhos nos combates.",
"Crie 3 relíquias com gatilhos que entram na fila de efeitos.",
"FAÇA: gere o mapa em andares com semente e as regras da nota.",
"Desenhe o mapa em Flutter (CustomPainter para as linhas, botões para os nós) e marque o caminho percorrido.",
],
arquivos=[("lib/partida/mapa.dart", r"""import 'dart:math';

enum TipoNo { combate, elite, loja, fogueira, evento, chefe }

class No {
  No(this.andar, this.coluna, this.tipo);
  final int andar, coluna;
  TipoNo tipo;
  final ligacoes = <No>[];      // nós do andar de cima alcançáveis
}

/// 15 andares, 3 colunas por andar, chefe no topo. Mesma semente, mesmo mapa.
List<List<No>> gerarMapa(int semente) {
  final rnd = Random(semente);
  final andares = <List<No>>[];
  for (var a = 0; a < 15; a++) {
    andares.add([for (var c = 0; c < 3; c++) No(a, c, TipoNo.combate)]);
  }
  // FAÇA: tipos por andar com pesos (combate 50, evento 20, elite 12, loja 8, fogueira 10),
  //       andar 0 só combate, andar 13 só fogueira, sem loja ligada a loja
  // FAÇA: ligações: cada nó liga ao da mesma coluna e, às vezes, a uma vizinha (sem cruzar)
  // FAÇA: andar 14 vira um único nó de chefe ligado aos três do andar 13
  return andares;
}
""")],
gabarito=[("gerarMapa (trechos)", r"""  const pesos = {TipoNo.combate: 50, TipoNo.evento: 20, TipoNo.elite: 12, TipoNo.loja: 8, TipoNo.fogueira: 10};
  TipoNo sortear() {
    var r = rnd.nextInt(100);
    for (final e in pesos.entries) {
      if (r < e.value) return e.key;
      r -= e.value;
    }
    return TipoNo.combate;
  }

  for (var a = 1; a < 13; a++) {
    for (final n in andares[a]) {
      n.tipo = sortear();
    }
  }
  for (final n in andares[13]) {
    n.tipo = TipoNo.fogueira;
  }
  andares[14] = [No(14, 1, TipoNo.chefe)];

  for (var a = 0; a < 13; a++) {
    for (final n in andares[a]) {
      n.ligacoes.add(andares[a + 1][n.coluna]);
      if (rnd.nextDouble() < 0.35) {
        final viz = (n.coluna + (rnd.nextBool() ? 1 : -1)).clamp(0, 2);
        final alvo = andares[a + 1][viz];
        if (!n.ligacoes.contains(alvo)) n.ligacoes.add(alvo);
      }
      for (final l in n.ligacoes) {
        if (n.tipo == TipoNo.loja && l.tipo == TipoNo.loja) l.tipo = TipoNo.combate;
      }
    }
  }
  for (final n in andares[13]) {
    n.ligacoes.add(andares[14].first);
  }
// Cruzamentos: ligar a coluna vizinha só quando o vizinho daquele lado não ligou de volta para cá,
// para as linhas não se cruzarem no desenho."""), ("Sorteio de recompensa", r"""List<Carta> sortearRecompensa(List<Carta Function()> todas, Random rnd) {
  const peso = [60, 32, 8];                     // comum, incomum, rara
  final escolhidas = <Carta>[];
  final nomes = <String>{};
  while (escolhidas.length < 3) {
    final raridade = () { var r = rnd.nextInt(100); for (var i = 0; i < 3; i++) { if (r < peso[i]) return i; r -= peso[i]; } return 0; }();
    final opcoes = todas.map((f) => f()).where((c) => c.raridade == raridade && !nomes.contains(c.nome)).toList();
    if (opcoes.isEmpty) continue;
    final c = opcoes[rnd.nextInt(opcoes.length)];
    nomes.add(c.nome);
    escolhidas.add(c);
  }
  return escolhidas;
}""")],
pronto=["Toda vitória oferece 3 cartas diferentes, com raridade por pesos, e dá para pular", "Fogueira, loja, melhorar e remover cartas funcionam", "As relíquias reagem aos gatilhos pela fila de efeitos", "O mapa de 15 andares segue as regras e a mesma semente gera o mesmo mapa"],
quiz=[
("Por que pular a recompensa pode ser uma boa escolha?", ["Baralho menor compra as melhores cartas com mais frequência", "Dá mais pontos", "Deixa o jogo mais rápido"], 0,
 "Cada carta fraca a mais dilui as boas."),
("Como as relíquias entram no combate?", ["Como reações a gatilhos, na mesma fila de efeitos", "Mudando as regras do Flutter", "Só no fim do combate"], 0,
 "Começo do turno, ao jogar carta, ao sofrer dano: tudo vira efeito na fila."),
("O que garante que todos tenham o mesmo mapa no desafio diário?", ["Gerar o mapa com a mesma semente", "Baixar o mapa da internet", "Usar só combates"], 0,
 "Mesma semente, mesmo mapa, como na masmorra da Parte 6."),
]
)

aula(
id=59, parte=13, titulo="Equilíbrio, partida salva e acabamento",
resumo="Simular milhares de combates para achar cartas fortes ou fracas demais, salvar a partida no meio, e o acabamento de interface que faz um jogo de cartas parecer profissional.",
usa=["Aulas 15, 23, 54 e 58"],
teoria=r"""
<p>Num jogo de cartas, uma carta forte demais estraga tudo: ela vira a resposta para qualquer situação. Como no RPG (Aula 54), a lógica pura permite simular.</p>
<h4>Um jogador automático simples</h4>
<p>Para simular, basta uma IA modesta: no turno, se o dano mostrado pelos inimigos for maior que o bloqueio, joga as cartas de defesa mais baratas até cobrir; com a energia que sobra, joga os ataques que dão mais dano por energia. Não precisa jogar bem; precisa jogar <b>igual</b> em todas as simulações.</p>
<h4>A estatística por carta</h4>
<p>Rode milhares de combates com baralhos sorteados. Para cada carta, compare a taxa de vitória dos baralhos que <b>têm</b> a carta com a dos que <b>não têm</b>:</p>
<table class="tab"><thead><tr><th>Carta</th><th>Vitórias com</th><th>Vitórias sem</th><th>Diferença</th></tr></thead><tbody>
<tr><td>Abocanhada Dupla</td><td>71%</td><td>64%</td><td>+7</td></tr>
<tr><td>Uivo da Lua</td><td>83%</td><td>62%</td><td>+21 (forte demais?)</td></tr>
<tr><td>Rolar no Chão</td><td>65%</td><td>66%</td><td>−1</td></tr>
</tbody></table>
<p class="nota">Valores de exemplo, só para mostrar o formato. Os de verdade saem do simulador da turma. Diferença muito grande pede ajuste: custo maior, efeito menor ou "exila".</p>
<h4>Salvar no meio da partida</h4>
<p>Fechar o app no andar 9 e voltar no mesmo lugar: salve semente, andar e caminho no mapa, baralho (com cartas melhoradas), relíquias, vida e ossos dourados. O combate em andamento não precisa ser salvo: reabrir volta ao começo dele com a mesma semente, então a mesma sequência de cartas.</p>
<h4>Acabamento</h4>
<ul>
<li><b>Carta sob o dedo:</b> sobe, cresce e fica por cima das outras.</li>
<li><b>Palavras-chave:</b> segurar mostra a explicação (Fraco, Vulnerável, Exila).</li>
<li><b>Pilhas tocáveis:</b> tocar na compra ou no descarte mostra as cartas que estão lá (em ordem embaralhada, para não entregar a próxima).</li>
<li><b>Números que contam:</b> vida e bloqueio animam de um valor para o outro, em vez de pular.</li>
<li><b>Som:</b> cada tipo de carta tem um som (Aula 10); comprar cartas faz um "frrr" de baralho.</li>
</ul>
""",
passos=[
"Crie <code>lib/simulacao/jogador_auto.dart</code> com a IA simples da aula.",
"FAÇA: complete o simulador que roda N combates com baralhos sorteados e devolve a vitória com e sem cada carta.",
"Rode 5.000 combates, monte a tabela e ajuste as 2 cartas mais desequilibradas.",
"FAÇA: salve e carregue a partida no mapa (semente, andar, caminho, baralho, relíquias, vida, ossos).",
"Acrescente o acabamento da lista: carta sob o dedo, palavras-chave, pilhas tocáveis, números animados e sons.",
"Monte o desafio diário com a semente do dia e um ranking da turma por andar alcançado.",
],
arquivos=[("lib/simulacao/estatistica.dart", r"""class Linha {
  Linha(this.carta, this.vitoriasCom, this.vitoriasSem);
  final String carta;
  final double vitoriasCom, vitoriasSem;
  double get diferenca => (vitoriasCom - vitoriasSem) * 100;
}

/// [resultados]: para cada combate simulado, os nomes das cartas no baralho e se venceu.
List<Linha> porCarta(List<({Set<String> baralho, bool venceu})> resultados, Set<String> todas) {
  final linhas = <Linha>[];
  for (final c in todas) {
    // FAÇA: taxa de vitória entre os combates que têm a carta e entre os que não têm
  }
  linhas.sort((a, b) => b.diferenca.compareTo(a.diferenca));
  return linhas;
}
""")],
gabarito=[("porCarta", r"""  for (final c in todas) {
    final com = resultados.where((r) => r.baralho.contains(c)).toList();
    final sem = resultados.where((r) => !r.baralho.contains(c)).toList();
    if (com.isEmpty || sem.isEmpty) continue;
    double taxa(List<({Set<String> baralho, bool venceu})> l) => l.where((r) => r.venceu).length / l.length;
    linhas.add(Linha(c, taxa(com), taxa(sem)));
  }"""), ("Jogador automático (turno)", r"""Future<void> jogarTurno(Combate c) async {
  final perigo = c.inimigos.where((i) => i.vivo).fold<int>(0, (s, i) => s + i.valorMostrado(c.caramelo) * i.proxima.vezes);
  final mao = [...c.pilhas.mao];
  // 1. defesa barata até cobrir o perigo
  for (final carta in mao.where((x) => x.efeitos.any((e) => e.tipo == TipoEfeito.bloqueio)).toList()
    ..sort((a, b) => a.custo.compareTo(b.custo))) {
    if (c.caramelo.bloqueio >= perigo || c.caramelo.energia < carta.custo) break;
    await c.jogar(carta, c.caramelo);
  }
  // 2. ataques com mais dano por energia
  double danoPorEnergia(Carta x) => x.efeitos.where((e) => e.tipo == TipoEfeito.dano).fold<int>(0, (s, e) => s + e.valor) / max(1, x.custo);
  for (final carta in c.pilhas.mao.where((x) => x.alvo == AlvoCarta.inimigo).toList()
    ..sort((a, b) => danoPorEnergia(b).compareTo(danoPorEnergia(a)))) {
    if (c.caramelo.energia < carta.custo) continue;
    final alvo = c.inimigos.where((i) => i.vivo).reduce((a, b) => a.vida < b.vida ? a : b);
    await c.jogar(carta, alvo);
  }
  await c.encerrarTurno();
}""")],
pronto=["O simulador roda milhares de combates sem tela e gera a tabela por carta", "As cartas mais desequilibradas foram ajustadas e a tabela melhorou", "Fechar e abrir o app no meio da partida volta ao mesmo andar com o mesmo baralho", "O acabamento da lista está no jogo e o desafio diário funciona"],
quiz=[
("Como descobrir se uma carta está forte demais?", ["Pela opinião de um jogador", "Comparando a taxa de vitória dos baralhos com e sem a carta em muitas simulações", "Pelo custo dela"], 1,
 "Uma diferença grande na taxa de vitória indica desequilíbrio."),
("Por que a IA da simulação precisa jogar sempre igual, e não bem?", ["Para as diferenças nos resultados virem das cartas, não da IA", "Para rodar mais rápido", "Porque IA boa é impossível"], 0,
 "Uma IA consistente isola o efeito de cada carta."),
("Por que não precisa salvar o combate em andamento?", ["Reabrir volta ao começo dele com a mesma semente e a mesma sequência de cartas", "Porque combates são curtos", "Porque o Flutter salva sozinho"], 0,
 "A semente reconstrói o combate exatamente como era."),
]
)
