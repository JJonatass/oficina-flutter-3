from aulas_p1p2 import aula

# ---------------------------------------------------------------- PARTE 10 · METROIDVANIA
aula(
id=40, parte=10, titulo="Um mundo de salas interligadas",
resumo="O subsolo do caramelo como um conjunto de salas, cada uma num arquivo do Ateliê de Mapas, ligadas por portas, com transição suave e câmera presa à sala atual.",
usa=["Aulas 4, 16 e 28"],
teoria=r"""
<p>O sexto jogo, <b>Caramelo nos Túneis</b>, é um metroidvania: um mundo grande e contínuo, explorado de volta e de novo, em que cada habilidade nova abre partes que antes eram inalcançáveis. O nome junta dois clássicos que definiram o gênero. A base é o caramelo de plataforma das Partes 1 a 4; o que muda é a <b>estrutura do mundo</b>.</p>
<h4>O mundo é um grafo de salas</h4>
<p>Em vez de uma fase longa, o mundo é feito de <b>salas</b> (uma tela ou um pouco mais), cada uma montada no Ateliê de Mapas e salva num <code>.tmx</code> próprio. As salas se ligam por <b>portas</b>: objetos com o nome da sala de destino e o nome da porta de chegada. Isso é um grafo, como na Oficina de Grafos: salas são vértices, portas são arestas.</p>
<pre data-lang="text">entrada ── corredor ── poço ── galeria
               │                  │
            cisterna ─────────── forja</pre>
<h4>Carregar só a sala atual</h4>
<p>O jogo mantém na memória só a sala em que o caramelo está. Ao passar por uma porta:</p>
<ol>
<li>a tela escurece (fade de 0,2 s) e a lógica pausa;</li>
<li>a sala atual sai do world e a nova é carregada com <code>montarFase</code> (Aula 28);</li>
<li>o caramelo aparece na porta de chegada, e a câmera ganha os limites da nova sala;</li>
<li>a tela clareia e a lógica volta.</li>
</ol>
<h4>Câmera por sala</h4>
<p>Cada sala define os próprios limites (Aula 4). Numa sala do tamanho da tela, a câmera fica parada; numa sala comprida, ela segue o caramelo até as bordas. Essa câmera que "trava" em cada sala é uma marca do gênero.</p>
<p class="nota">Salas pequenas carregam rápido e são fáceis de dividir pela turma: cada grupo monta algumas salas no Ateliê de Mapas, e a lista de portas junta tudo num mundo só.</p>
""",
passos=[
"Crie o projeto <code>caramelo_nos_tuneis</code> a partir do caramelo de plataforma, ligado ao <code>core_game</code>.",
"No Ateliê de Mapas, monte 5 salas (entrada, corredor, poço, cisterna, galeria) com o mesmo tileset. Marque as portas como objetos de chegada com o nome da sala de destino.",
"Crie <code>lib/mundo/salas.dart</code> com a lista de salas e portas.",
"FAÇA: complete <code>entrarNaSala</code>: fade, troca da sala, caramelo na porta de chegada e limites da câmera.",
"Faça a porta disparar a troca quando o caramelo encostar nela.",
"Atravesse o mundo de ponta a ponta e confira que nenhuma porta leva a lugar errado.",
],
arquivos=[("lib/mundo/salas.dart", r"""class Porta {
  const Porta(this.nome, this.destino, this.chegada);
  final String nome;       // nome desta porta (objeto no mapa)
  final String destino;    // sala para onde leva
  final String chegada;    // porta onde o caramelo aparece na outra sala
}

class Sala {
  const Sala(this.nome, this.arquivo, this.portas);
  final String nome;
  final String arquivo;    // .tmx exportado pelo Ateliê de Mapas
  final List<Porta> portas;
}

const salas = {
  'entrada': Sala('entrada', 'entrada.tmx', [Porta('leste', 'corredor', 'oeste')]),
  'corredor': Sala('corredor', 'corredor.tmx', [
    Porta('oeste', 'entrada', 'leste'),
    Porta('leste', 'poco', 'oeste'),
    Porta('baixo', 'cisterna', 'cima'),
  ]),
  // FAÇA: poco, cisterna e galeria
};
"""), ("lib/tuneis_game.dart (troca de sala)", r"""  String salaAtual = 'entrada';
  TiledComponent? _mapa;
  bool trocando = false;

  Future<void> entrarNaSala(String nome, String portaChegada) async {
    if (trocando) return;
    trocando = true;
    // FAÇA:
    // 1. escurecer (overlay 'fade' ou um RectangleComponent preto no viewport com OpacityEffect)
    // 2. remover _mapa e os objetos da sala anterior do world
    // 3. _mapa = await montarFase(world, arquivo: salas[nome]!.arquivo, parede: ..., objeto: ...)
    //    no objeto 'fim' com props/nome igual a portaChegada, posicione o caramelo
    // 4. camera.setBounds(Rectangle.fromLTWH(0, 0, _mapa!.width, _mapa!.height), considerViewport: true)
    // 5. clarear
    salaAtual = nome;
    trocando = false;
  }
""")],
gabarito=[("entrarNaSala", r"""  Future<void> entrarNaSala(String nome, String portaChegada) async {
    if (trocando) return;
    trocando = true;
    await escurecer();                       // OpacityEffect de 0,2 s num retângulo preto do viewport
    pauseLogica = true;

    _mapa?.removeFromParent();
    world.children.whereType<ObjetoDaSala>().forEach((o) => o.removeFromParent());

    final sala = salas[nome]!;
    _mapa = await montarFase(
      world,
      arquivo: sala.arquivo,
      parede: (pos, tam) => Plataforma(position: pos, size: tam),
      objeto: (tipo, pos, props) {
        if (tipo == 'fim') {
          final porta = props['porta'] as String? ?? '';
          world.add(PortaDaSala(position: pos, porta: porta, sala: sala));
          if (porta == portaChegada) caramelo.position.setFrom(pos + Vector2(0, bloco * 2));
        }
        // ossos, inimigos e itens como nas outras partes
      },
    );
    camera.setBounds(Rectangle.fromLTWH(0, 0, _mapa!.width, _mapa!.height), considerViewport: true);
    camera.viewfinder.position = caramelo.position.clone();

    salaAtual = nome;
    pauseLogica = false;
    await clarear();
    trocando = false;
  }
// No Ateliê de Mapas, dê a cada objeto Chegada uma propriedade "porta" (ex.: leste) no código exportado,
// ou use o nome do arquivo e a posição: o importante é a porta saber seu nome.""")],
pronto=["O mundo tem pelo menos 5 salas ligadas por portas", "A troca de sala tem fade e o caramelo aparece na porta certa", "A câmera fica presa aos limites de cada sala", "Atravessar o mundo de ponta a ponta e voltar funciona sem erro"],
quiz=[
("Como o mundo de um metroidvania pode ser representado?", ["Como uma lista de fases em ordem", "Como um grafo: salas são vértices e portas são arestas", "Como uma única imagem grande"], 1,
 "O grafo permite caminhos de ida e volta e atalhos."),
("Por que carregar só a sala atual?", ["Menos memória e carregamento rápido, mesmo com um mundo grande", "Porque o Tiled exige", "Para a câmera funcionar"], 0,
 "Cada sala é pequena; o mundo inteiro pode ser enorme."),
("O que dá a cada sala a sua câmera própria?", ["Os limites da câmera definidos ao entrar na sala", "Um shader", "O tamanho do sprite"], 0,
 "Ao trocar de sala, a câmera recebe os limites da nova sala."),
]
)

aula(
id=41, parte=10, titulo="Habilidades que abrem caminhos",
resumo="Pulo duplo, corrida rápida, escalar paredes e latido que quebra rochas: cada habilidade é uma chave, cada obstáculo é uma fechadura, e um algoritmo confere que o mundo dá para terminar.",
usa=["Aulas 3, 11 e 40", "Oficina de Grafos · busca em largura"],
teoria=r"""
<p>O coração do metroidvania é a sensação de "agora eu consigo!": aquela borda alta que era impossível no começo vira trivial com o pulo duplo. Isso é desenho de mundo com <b>chaves e fechaduras</b>.</p>
<table class="tab"><thead><tr><th>Habilidade (chave)</th><th>Obstáculo que abre (fechadura)</th><th>Como funciona</th></tr></thead><tbody>
<tr><td>Pulo duplo</td><td>Bordas altas, buracos largos</td><td>Um segundo pulo no ar</td></tr>
<tr><td>Corrida rápida (dash)</td><td>Vãos longos, portas que se fecham</td><td>Arrancada curta e horizontal, sem gravidade por 10 quadros</td></tr>
<tr><td>Escalar paredes</td><td>Poços verticais</td><td>Encostar na parede escorrega devagar; pular dela impulsiona para o outro lado</td></tr>
<tr><td>Latido forte</td><td>Rochas rachadas</td><td>O Latido Sônico da Parte 8 quebra blocos marcados como "rachado"</td></tr>
</tbody></table>
<p>No Ateliê de Sprites, os blocos-fechadura ganham nome e propriedade (por exemplo, <code>rachado</code>). O jogo lê esse nome do tileset e decide o que cada habilidade faz.</p>
<h4>O mundo dá para terminar?</h4>
<p>Com muitas salas e habilidades, é fácil criar um mundo impossível: a habilidade que abre a sala B está atrás de uma porta que só abre com ela. Dá para verificar isso com uma <b>busca em largura</b> sobre o grafo de salas, carregando um conjunto de habilidades:</p>
<ol>
<li>comece na entrada, sem habilidades;</li>
<li>visite todas as salas alcançáveis com as habilidades atuais (cada porta diz o que exige);</li>
<li>pegue as habilidades encontradas nessas salas e repita;</li>
<li>se a sala final foi alcançada, o mundo é completável. Se a busca parou antes, mostre quais salas ficaram fora.</li>
</ol>
<p class="nota">Esse verificador vira um teste automático (Aula 8): sempre que a turma mexer nas salas, o <code>flutter test</code> avisa se o mundo quebrou.</p>
""",
passos=[
"Acrescente ao caramelo o conjunto <code>habilidades</code>, vindo do estado salvo.",
"FAÇA: complete o pulo duplo e a corrida rápida, usando as constantes em blocos da Aula 29.",
"Crie o escalar paredes: escorregar devagar encostado e pular da parede para o lado oposto.",
"Marque blocos <code>rachado</code> no tileset e faça o Latido Sônico quebrá-los.",
"Escreva a exigência de cada porta (<code>exige: 'pulo_duplo'</code>) e onde fica cada habilidade.",
"FAÇA: complete o verificador <code>mundoCompletavel</code> e transforme-o num teste.",
],
arquivos=[("lib/mundo/verificador.dart", r"""import 'dart:collection';

class Ligacao {
  const Ligacao(this.de, this.para, {this.exige});
  final String de, para;
  final String? exige;          // habilidade necessária, ou null
}

class Resultado {
  Resultado(this.completavel, this.alcancadas);
  final bool completavel;
  final Set<String> alcancadas;
}

/// Busca em largura repetida: a cada rodada, as habilidades achadas abrem novas portas.
Resultado mundoCompletavel({
  required String inicio,
  required String fim,
  required List<Ligacao> ligacoes,
  required Map<String, String> habilidadeNaSala,   // sala -> habilidade que se pega lá
}) {
  final habilidades = <String>{};
  var alcancadas = <String>{};
  while (true) {
    // FAÇA: BFS a partir de 'inicio' usando só ligações cuja exigência está em 'habilidades'
    // FAÇA: junte as habilidades das salas alcançadas; se nada novo apareceu, pare
    break;
  }
  return Resultado(alcancadas.contains(fim), alcancadas);
}
"""), ("test/mundo_test.dart", r"""import 'package:caramelo_nos_tuneis/mundo/verificador.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('o mundo dá para terminar', () {
    final r = mundoCompletavel(
      inicio: 'entrada',
      fim: 'trono',
      ligacoes: const [
        Ligacao('entrada', 'corredor'),
        Ligacao('corredor', 'poco'),
        Ligacao('poco', 'galeria', exige: 'pulo_duplo'),
        Ligacao('corredor', 'cisterna'),
        Ligacao('galeria', 'trono', exige: 'latido_forte'),
      ],
      habilidadeNaSala: const {'cisterna': 'pulo_duplo', 'galeria': 'latido_forte'},
    );
    expect(r.completavel, isTrue);
  });

  test('detecta habilidade trancada atrás dela mesma', () {
    // FAÇA: ponha o pulo duplo numa sala que exige pulo duplo e espere completavel == false
  });
}
""")],
gabarito=[("mundoCompletavel", r"""  while (true) {
    final visitadas = <String>{inicio};
    final fila = Queue<String>()..add(inicio);
    while (fila.isNotEmpty) {
      final s = fila.removeFirst();
      for (final l in ligacoes) {
        // portas funcionam nos dois sentidos com a mesma exigência
        final outra = l.de == s ? l.para : (l.para == s ? l.de : null);
        if (outra == null || visitadas.contains(outra)) continue;
        if (l.exige != null && !habilidades.contains(l.exige)) continue;
        visitadas.add(outra);
        fila.add(outra);
      }
    }
    alcancadas = visitadas;
    final novas = alcancadas.map((s) => habilidadeNaSala[s]).whereType<String>().toSet()
        .difference(habilidades);
    if (novas.isEmpty) break;
    habilidades.addAll(novas);
  }"""), ("Pulo duplo e corrida rápida", r"""int _pulosNoAr = 0;
int _dash = 0;               // quadros restantes da corrida rápida
int _recargaDash = 0;

// no update, depois do pulo normal:
if (noChao) _pulosNoAr = 0;
if (querPularDeNovo && !noChao && habilidades.contains('pulo_duplo') && _pulosNoAr == 0) {
  velocidade.y = -b(14);
  _pulosNoAr = 1;
}
if (apertouDash && habilidades.contains('dash') && _recargaDash <= 0) {
  _dash = 10;                           // ~0,17 s
  _recargaDash = 40;
}
if (_dash > 0) {
  _dash--;
  velocidade.setValues(scale.x.sign * b(16), 0);   // reto, sem gravidade
} else {
  velocidade.y += gravidade * dt;
}
_recargaDash--;""")],
pronto=["Pulo duplo, corrida rápida, escalar paredes e latido forte funcionam", "Cada habilidade abre obstáculos que antes eram impossíveis", "O verificador acha o caminho e detecta mundos impossíveis", "O teste do mundo roda no flutter test"],
quiz=[
("No desenho de metroidvania, o que é a 'fechadura'?", ["O baú do tesouro", "O obstáculo que só passa com uma habilidade", "A tela de pausa"], 1,
 "Habilidade é a chave; borda alta, rocha rachada e poço são fechaduras."),
("Como verificar se o mundo dá para terminar?", ["Jogando uma vez", "Busca em largura repetida, juntando as habilidades achadas a cada rodada", "Contando as salas"], 1,
 "Cada rodada abre as portas permitidas pelas habilidades encontradas até ali."),
("Por que a corrida rápida desliga a gravidade por alguns quadros?", ["Para a arrancada ser reta e previsível", "Para economizar processamento", "Por causa do Tiled"], 0,
 "Uma arrancada reta permite atravessar vãos de forma confiável."),
]
)

aula(
id=42, parte=10, titulo="Mapa do mundo e minimapa",
resumo="O mapa que se revela conforme o caramelo explora, com a sala atual piscando, portas, itens e marcadores do jogador, e um minimapa no canto.",
usa=["Aulas 7, 19 e 40"],
teoria=r"""
<p>Num mundo de dezenas de salas, o jogador se perde sem mapa. E o mapa é mais que orientação: <b>ver o espaço em branco</b> é o que dá vontade de explorar.</p>
<h4>Salas na grade do mapa</h4>
<p>Cada sala ganha uma posição e um tamanho numa grade de mapa (por exemplo, cada célula = uma tela de 20×11 blocos). Uma sala comprida ocupa 2 ou 3 células. Esses dados ficam junto da lista de salas.</p>
<h4>O que o mapa mostra</h4>
<table class="tab"><thead><tr><th>Elemento</th><th>Quando aparece</th></tr></thead><tbody>
<tr><td>Sala</td><td>Depois de visitada (ou comprada num mapa de área, como em muitos jogos do gênero)</td></tr>
<tr><td>Porta</td><td>Traço na borda entre salas; cor diferente se exige habilidade que o caramelo ainda não tem</td></tr>
<tr><td>Item não pego</td><td>Ponto na sala, depois que ela foi vista</td></tr>
<tr><td>Ponto de salvamento</td><td>Ícone fixo</td></tr>
<tr><td>Caramelo</td><td>A sala atual pisca</td></tr>
<tr><td>Marcadores</td><td>O jogador toca no mapa para marcar "voltar aqui depois"</td></tr>
</tbody></table>
<h4>Duas versões</h4>
<ul>
<li><b>Minimapa:</b> 5×3 células em volta da sala atual, no canto da tela (overlay Flutter).</li>
<li><b>Mapa completo:</b> tela de pausa com o mundo todo, arrastar para mover e pinça ou botões para zoom.</li>
</ul>
<p>Os dois desenham com um <code>CustomPainter</code> do Flutter a partir do mesmo estado: salas visitadas, itens pegos e marcadores, guardados no cubit do mundo e salvos com o jogo (Aula 43).</p>
<p class="nota">A porta com cor de "exige habilidade" é uma promessa: o jogador lembra dela quando ganhar o pulo duplo. É o mapa ensinando a voltar.</p>
""",
passos=[
"Acrescente a cada <code>Sala</code> a posição e o tamanho na grade do mapa.",
"Crie o <code>MundoCubit</code> com salas visitadas, itens pegos e marcadores.",
"FAÇA: complete o <code>PintorMapa</code>, que desenha salas visitadas, portas e itens.",
"Mostre o minimapa no canto e o mapa completo na pausa.",
"FAÇA: marque visitada a sala ao entrar e faça a sala atual piscar.",
"Deixe o jogador pôr marcadores tocando no mapa completo.",
],
arquivos=[("lib/mapa/pintor_mapa.dart", r"""import 'package:material_ui/material_ui.dart';

import '../mundo/salas.dart';

class PintorMapa extends CustomPainter {
  PintorMapa({required this.salas, required this.visitadas, required this.atual,
      required this.piscando, this.celula = 28});

  final Map<String, SalaNoMapa> salas;   // nome -> retângulo na grade (x, y, largura, altura em células)
  final Set<String> visitadas;
  final String atual;
  final bool piscando;
  final double celula;

  @override
  void paint(Canvas canvas, Size size) {
    for (final e in salas.entries) {
      if (!visitadas.contains(e.key)) continue;
      // FAÇA: retângulo da sala (fundo escuro, borda clara); a atual em amarelo quando piscando
      // FAÇA: traços nas portas (cor de alerta se a porta exige habilidade que falta)
    }
  }

  @override
  bool shouldRepaint(PintorMapa old) =>
      old.visitadas.length != visitadas.length || old.atual != atual || old.piscando != piscando;
}

class SalaNoMapa {
  const SalaNoMapa(this.x, this.y, this.largura, this.altura);
  final int x, y, largura, altura;
}
""")],
gabarito=[("PintorMapa.paint", r"""  @override
  void paint(Canvas canvas, Size size) {
    final fundo = Paint()..color = const Color(0xFF243246);
    final borda = Paint()
      ..color = const Color(0xFFB8C6D8)
      ..style = PaintingStyle.stroke
      ..strokeWidth = 2;
    final destaque = Paint()..color = const Color(0xFFFFD24A);
    for (final e in salas.entries) {
      if (!visitadas.contains(e.key)) continue;
      final s = e.value;
      final r = Rect.fromLTWH(s.x * celula, s.y * celula, s.largura * celula, s.altura * celula).deflate(2);
      canvas.drawRect(r, e.key == atual && piscando ? destaque : fundo);
      canvas.drawRect(r, borda);
    }
  }
// Portas: para cada Ligacao entre duas salas visitadas, um traço curto no meio da borda comum;
// vermelho se l.exige != null e o caramelo ainda não tem a habilidade.
// O piscar vem de um Timer.periodic de 400 ms no widget que usa o pintor.""")],
pronto=["As salas aparecem no mapa só depois de visitadas", "A sala atual pisca e o minimapa acompanha o caramelo", "Portas que exigem habilidade aparecem de outra cor", "O jogador consegue pôr marcadores no mapa completo"],
quiz=[
("Por que o mapa mostra só as salas visitadas?", ["Para o espaço em branco dar vontade de explorar", "Para gastar menos memória", "Porque o Tiled não sabe o resto"], 0,
 "O vazio no mapa é um convite para explorar."),
("O que a porta de outra cor no mapa comunica?", ["Que está quebrada", "Que exige uma habilidade que o caramelo ainda não tem", "Que é a saída"], 1,
 "É uma promessa: o jogador volta ali quando ganhar a habilidade."),
("Qual ferramenta do Flutter desenha o mapa?", ["Um Sprite da Flame", "Um CustomPainter", "Um shader"], 1,
 "O CustomPainter desenha retângulos e traços a partir do estado do mundo."),
]
)

aula(
id=43, parte=10, titulo="Salvamento, morte e atalhos",
resumo="Pontos de salvamento que guardam o mundo inteiro, morte que volta ao último ponto, e atalhos de mão única que tornam a volta pelo mundo rápida.",
usa=["Aulas 15, 19, 40 e 42"],
teoria=r"""
<p>Num metroidvania, o jogador passa horas no mesmo mundo. O salvamento precisa guardar <b>tudo</b> que mudou, e a morte precisa custar algo sem jogar fora uma hora de jogo.</p>
<h4>O que é salvo</h4>
<table class="tab"><thead><tr><th>Estado</th><th>Exemplo</th></tr></thead><tbody>
<tr><td>Onde o caramelo está</td><td>Sala e ponto de salvamento</td></tr>
<tr><td>Habilidades</td><td>{pulo_duplo, dash}</td></tr>
<tr><td>Vida máxima</td><td>5 corações</td></tr>
<tr><td>Itens pegos</td><td>{"poco:osso_dourado_1", "forja:coracao_2"}</td></tr>
<tr><td>Mudanças no mundo</td><td>Rochas quebradas, atalhos abertos, chefes derrotados</td></tr>
<tr><td>Exploração</td><td>Salas visitadas e marcadores do mapa</td></tr>
</tbody></table>
<p>Cada item e cada mudança tem um <b>identificador estável</b> (sala + nome), para o jogo saber, ao carregar uma sala, o que não deve reaparecer. Tudo vira JSON no <code>shared_preferences</code>, como o inventário da Aula 19, em espaços de save separados.</p>
<h4>A morte</h4>
<p>Morrer volta ao último ponto de salvamento com a vida cheia. As habilidades e os itens pegos <b>antes</b> do salvamento ficam; os pegos depois, não. Isso faz o jogador valorizar o próximo banco sem perder horas.</p>
<h4>Atalhos de mão única</h4>
<p>Uma porta que só abre por um lado (uma alavanca do outro lado, uma grade que cai) é a grande ferramenta para a volta pelo mundo: o jogador dá uma volta longa, abre o atalho e nunca mais precisa fazer o caminho comprido. O atalho aberto vai para as "mudanças no mundo" e fica salvo.</p>
<p class="nota">Ponha um ponto de salvamento antes de cada chefe e no máximo a 2 ou 3 minutos de qualquer lugar do mundo. Perder 10 minutos por uma morte faz o jogador desistir.</p>
""",
passos=[
"Crie o <code>SaveDoMundo</code> com tudo da tabela, com <code>toJson</code>/<code>fromJson</code> e 3 espaços de save.",
"FAÇA: complete <code>salvar</code> e <code>carregar</code>.",
"Crie o ponto de salvamento: encostar e apertar para cima salva, enche a vida e mostra um aviso.",
"FAÇA: ao carregar uma sala, não crie itens já pegos nem rochas já quebradas.",
"Faça a morte voltar ao último ponto de salvamento, descartando o que foi pego depois.",
"Crie um atalho de mão única com alavanca e confira que ele continua aberto depois de salvar e fechar o jogo.",
],
arquivos=[("lib/mundo/save.dart", r"""import 'dart:convert';

import 'package:shared_preferences/shared_preferences.dart';

class SaveDoMundo {
  SaveDoMundo({
    this.sala = 'entrada',
    this.banco = 'banco_entrada',
    Set<String>? habilidades,
    this.vidaMax = 3,
    Set<String>? pegos,
    Set<String>? mudancas,
    Set<String>? visitadas,
  })  : habilidades = habilidades ?? {},
        pegos = pegos ?? {},
        mudancas = mudancas ?? {},
        visitadas = visitadas ?? {'entrada'};

  String sala, banco;
  int vidaMax;
  final Set<String> habilidades, pegos, mudancas, visitadas;

  Map<String, dynamic> toJson() => {
        'sala': sala, 'banco': banco, 'vidaMax': vidaMax,
        'habilidades': habilidades.toList(), 'pegos': pegos.toList(),
        'mudancas': mudancas.toList(), 'visitadas': visitadas.toList(),
      };

  factory SaveDoMundo.fromJson(Map<String, dynamic> j) => SaveDoMundo(
        sala: j['sala'] ?? 'entrada',
        banco: j['banco'] ?? 'banco_entrada',
        vidaMax: j['vidaMax'] ?? 3,
        habilidades: Set<String>.from(j['habilidades'] ?? const []),
        pegos: Set<String>.from(j['pegos'] ?? const []),
        mudancas: Set<String>.from(j['mudancas'] ?? const []),
        visitadas: Set<String>.from(j['visitadas'] ?? const ['entrada']),
      );

  static String chave(int espaco) => 'tuneis.save.$espaco';

  Future<void> salvar(int espaco) async {
    // FAÇA
  }

  static Future<SaveDoMundo?> carregar(int espaco) async {
    // FAÇA: null se o espaço estiver vazio
    return null;
  }
}
""")],
gabarito=[("salvar e carregar", r"""  Future<void> salvar(int espaco) async {
    final p = await SharedPreferences.getInstance();
    await p.setString(chave(espaco), jsonEncode(toJson()));
  }

  static Future<SaveDoMundo?> carregar(int espaco) async {
    final p = await SharedPreferences.getInstance();
    final t = p.getString(chave(espaco));
    return t == null ? null : SaveDoMundo.fromJson(jsonDecode(t));
  }

  /// Cópia independente, para a morte voltar ao estado do último banco.
  SaveDoMundo copia() => SaveDoMundo.fromJson(jsonDecode(jsonEncode(toJson())));"""), ("Itens já pegos e morte", r"""// ao montar a sala, no callback objeto:
final id = '$nomeSala:${props['id'] ?? '$tipo@${pos.x.toInt()},${pos.y.toInt()}'}';
if (save.pegos.contains(id)) return;           // já foi pego: não cria
world.add(ItemDoMundo(id: id, tipo: tipo, position: pos));

// ao pegar: save.pegos.add(id) (só fica de vez quando o jogador salvar)

// no banco:
ultimoBanco = save.copia();
await save.salvar(espacoAtual);

// na morte:
save = ultimoBanco.copia();
await entrarNaSala(save.sala, save.banco);""")],
pronto=["Salvar guarda sala, habilidades, vida, itens, mudanças e exploração", "Itens pegos e rochas quebradas não voltam ao reentrar na sala", "A morte volta ao último banco e descarta o que foi pego depois", "Um atalho aberto continua aberto depois de fechar e abrir o jogo"],
quiz=[
("Por que cada item precisa de um identificador estável?", ["Para o jogo saber, ao carregar a sala, que ele já foi pego", "Para a animação", "Para o shader"], 0,
 "Sala + nome identificam o item em qualquer momento."),
("O que um atalho de mão única resolve?", ["A volta pelo mundo fica rápida depois de aberto", "Deixa o jogo mais difícil", "Economiza memória"], 0,
 "Depois de abrir o atalho, o caminho longo não precisa ser repetido."),
("Ao morrer, o que acontece com um item pego depois do último salvamento?", ["Fica com o jogador", "Volta para o lugar, porque o jogo retorna ao estado do último banco", "Some do jogo"], 1,
 "A morte devolve o mundo ao último salvamento."),
]
)

aula(
id=44, parte=10, titulo="Segredos, melhorias e chefes de área",
resumo="Paredes falsas e salas escondidas, pedaços de coração que aumentam a vida, chefes que guardam habilidades e a porcentagem de exploração.",
usa=["Aulas 38, 41, 42 e 43"],
teoria=r"""
<p>O que faz um metroidvania ser lembrado são os segredos: a parede que parecia sólida e escondia uma sala inteira. Esta aula fecha o jogo com o que recompensa quem explora.</p>
<h4>Segredos</h4>
<ul>
<li><b>Parede falsa:</b> um bloco igual aos outros, marcado como <code>falso</code> no tileset. Some quando o caramelo encosta ou late nele. Uma pista discreta (uma rachadura de 1 pixel, um som oco) é o que separa segredo de pegadinha.</li>
<li><b>Sala escondida:</b> não aparece no mapa até ser visitada, nem como borda.</li>
<li><b>Caminho fora de ordem:</b> jogadores habilidosos às vezes alcançam áreas antes da hora com um pulo preciso. Muitos jogos do gênero deixam isso de propósito, para quem rejoga.</li>
</ul>
<h4>Melhorias espalhadas</h4>
<table class="tab"><thead><tr><th>Coletável</th><th>Efeito</th><th>Quantos no mundo</th></tr></thead><tbody>
<tr><td>Pedaço de coração</td><td>4 pedaços = +1 coração de vida máxima</td><td>12 (3 corações extras)</td></tr>
<tr><td>Osso dourado</td><td>Moeda para a loja do banco central</td><td>30</td></tr>
<tr><td>Coleira nova</td><td>Melhoria passiva (mais dano no latido, ímã de ossos)</td><td>3</td></tr>
</tbody></table>
<h4>Chefes de área</h4>
<p>Cada área termina num chefe que <b>guarda uma habilidade</b>: vencer o morcego da cisterna dá o pulo duplo. O chefe usa o que você fez na Aula 38 (golpe avisado, padrões, mudança na metade da vida), e a sala dele trava as portas até o fim da luta. Depois de vencido, ele vai para as mudanças do mundo e não volta.</p>
<h4>Porcentagem de exploração</h4>
<p>No mapa da pausa: salas visitadas + itens pegos + chefes vencidos, sobre o total. "87%" faz o jogador voltar atrás dos 13% que faltam.</p>
<p class="nota">Rode o verificador da Aula 41 de novo depois de pôr as paredes falsas: um segredo nunca pode ser o único caminho para a sala final.</p>
""",
passos=[
"Marque blocos <code>falso</code> no tileset e esconda uma sala atrás de uma parede falsa com uma pista discreta.",
"Espalhe 12 pedaços de coração; FAÇA: a cada 4 pegos, a vida máxima aumenta e enche.",
"Crie um chefe de área que trava as portas, usa os padrões da Aula 38 e dá uma habilidade ao ser vencido.",
"FAÇA: calcule a porcentagem de exploração e mostre no mapa da pausa.",
"Rode o verificador do mundo com os segredos e confira que nenhum é obrigatório.",
"Faça uma pessoa da turma jogar do zero e anote onde ela se perdeu e quais segredos achou.",
],
arquivos=[("lib/mundo/progresso.dart", r"""import 'save.dart';

class Progresso {
  Progresso({required this.totalSalas, required this.totalItens, required this.totalChefes});
  final int totalSalas, totalItens, totalChefes;

  /// Porcentagem de 0 a 100.
  int porcentagem(SaveDoMundo s) {
    // FAÇA: (salas visitadas + itens pegos + chefes vencidos) / total
    return 0;
  }

  /// Pedaço de coração: a cada 4, +1 de vida máxima. Devolve true quando completou um coração.
  bool pegarPedaco(SaveDoMundo s, String id) {
    // FAÇA
    return false;
  }
}
""")],
gabarito=[("porcentagem e pegarPedaco", r"""  int porcentagem(SaveDoMundo s) {
    final chefes = s.mudancas.where((m) => m.startsWith('chefe:')).length;
    final feito = s.visitadas.length + s.pegos.length + chefes;
    final total = totalSalas + totalItens + totalChefes;
    return total == 0 ? 0 : (feito * 100 / total).floor();
  }

  bool pegarPedaco(SaveDoMundo s, String id) {
    if (!s.pegos.add(id)) return false;               // já tinha
    final pedacos = s.pegos.where((p) => p.contains('pedaco_coracao')).length;
    if (pedacos % 4 == 0) {
      s.vidaMax++;
      return true;                                   // o jogo enche a vida e mostra o aviso
    }
    return false;
  }"""), ("Chefe que guarda habilidade", r"""// ao entrar na sala do chefe (se 'chefe:morcego' não está em save.mudancas):
trancarPortas();                 // portas da sala viram sólidas
world.add(ChefeMorcego(aoVencer: () {
  save.mudancas.add('chefe:morcego');
  save.habilidades.add('pulo_duplo');
  destrancarPortas();
  mostrarAviso('Pulo duplo! Aperte pulo no ar.');
}));""")],
pronto=["Há uma sala escondida atrás de uma parede falsa com pista discreta", "Pedaços de coração aumentam a vida a cada 4", "Um chefe de área tranca as portas e entrega uma habilidade", "A porcentagem de exploração aparece no mapa", "O verificador confirma que nenhum segredo é obrigatório"],
quiz=[
("O que separa um bom segredo de uma pegadinha?", ["Uma pista discreta de que algo está ali", "Ser impossível de achar", "Dar muitos pontos"], 0,
 "A pista recompensa quem presta atenção."),
("Quantos pedaços de coração dão +1 coração?", ["2", "4", "10"], 1,
 "Quatro pedaços formam um coração inteiro de vida máxima."),
("Por que rodar o verificador depois de pôr os segredos?", ["Para garantir que nenhum segredo é o único caminho até o fim", "Para contar os segredos", "Para salvar o jogo"], 0,
 "Segredo é opcional por definição; o caminho principal não pode depender dele."),
]
)
