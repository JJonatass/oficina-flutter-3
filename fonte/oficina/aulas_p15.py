from aulas_p1p2 import aula

# ---------------------------------------------------------------- PARTE 15 · TOWER DEFENSE
aula(
id=65, parte=15, titulo="Caramelo Defende o Quintal: caminho e ondas",
resumo="Inimigos que seguem um caminho desenhado no Tiled, medindo o quanto já andaram, e ondas descritas como dados com um gerador que solta cada inimigo na hora certa.",
usa=["Aulas 4, 28 e 60"],
teoria=r"""
<p>O décimo primeiro jogo, <b>Caramelo Defende o Quintal</b>, é um tower defense: gatos atravessam o quintal para roubar os ossos enterrados, e o caramelo constrói "torres" (o regador que molha, o latidor que assusta, a catapulta de bolinhas) ao longo do caminho.</p>
<h4>O caminho como lista de pontos</h4>
<p>No Ateliê de Mapas ou no Tiled, o caminho é uma <b>polilinha</b> numa camada de objetos: uma lista de pontos da entrada até os ossos. O inimigo não "procura" o caminho; ele avança uma distância por quadro ao longo da linha.</p>
<h4>Progresso: a medida mais importante</h4>
<p>Cada inimigo guarda <code>progresso</code>, a distância já percorrida. A posição sai do progresso: percorre os trechos da polilinha somando comprimentos até achar o trecho onde ele está e interpola. O progresso serve para muito mais que desenhar:</p>
<ul>
<li>as torres escolhem o alvo "mais adiantado" comparando progressos;</li>
<li>o inimigo chega aos ossos quando <code>progresso &gt;= comprimentoTotal</code>;</li>
<li>efeitos de empurrar para trás só diminuem o progresso.</li>
</ul>
<h4>Ondas como dados</h4>
<pre data-lang="json">{ "onda": 3, "grupos": [
  { "tipo": "gato", "quantidade": 8, "intervalo": 0.8, "atraso": 0 },
  { "tipo": "gato_rapido", "quantidade": 4, "intervalo": 0.5, "atraso": 6 } ] }</pre>
<p>Um <b>gerador</b> lê a onda e, a cada quadro, solta os inimigos cujo horário chegou. A onda acaba quando todos foram soltos e nenhum está vivo; aí aparece o botão "Próxima onda" (chamar mais cedo dá um bônus de moedas).</p>
<h4>Vidas</h4>
<p>O quintal tem 20 ossos. Cada gato que chega leva 1 (o grandão leva 5). Zero ossos: fim de jogo.</p>
<p class="nota">Use o passo fixo da Aula 30 desde já: na Aula 69 o jogo terá velocidade 2× e simulação sem tela, e o passo fixo garante o mesmo resultado nos dois casos.</p>
""",
passos=[
"Crie o projeto <code>defende_o_quintal</code> e desenhe o quintal no Ateliê de Mapas com uma polilinha <code>caminho</code>.",
"Leia a polilinha com flame_tiled e calcule o comprimento de cada trecho e o total.",
"FAÇA: complete <code>posicaoEm(progresso)</code> no caminho.",
"FAÇA: complete o gerador que solta os grupos da onda no tempo certo e detecta o fim da onda.",
"Faça o inimigo avançar pelo progresso, virar o sprite na direção do trecho e tirar ossos ao chegar.",
"Mostre ossos, moedas, número da onda e o botão Próxima onda.",
],
arquivos=[("lib/caminho.dart", r"""import 'package:flame/components.dart';

class Caminho {
  Caminho(this.pontos) {
    for (var i = 0; i < pontos.length - 1; i++) {
      trechos.add(pontos[i].distanceTo(pontos[i + 1]));
    }
    total = trechos.fold(0, (a, b) => a + b);
  }
  final List<Vector2> pontos;
  final trechos = <double>[];
  late final double total;

  /// Posição a [progresso] pixels do começo (presa entre 0 e total).
  Vector2 posicaoEm(double progresso) {
    // FAÇA: percorre os trechos descontando o comprimento até achar o trecho; interpola
    return pontos.first.clone();
  }
}
"""), ("lib/gerador.dart", r"""class Grupo {
  Grupo(this.tipo, this.quantidade, this.intervalo, this.atraso);
  final String tipo;
  final int quantidade;
  final double intervalo, atraso;
}

class Gerador {
  Gerador(this.grupos, this.soltar);
  final List<Grupo> grupos;
  final void Function(String tipo) soltar;
  double t = 0;
  final _soltos = <Grupo, int>{};

  bool get terminouDeSoltar => grupos.every((g) => (_soltos[g] ?? 0) >= g.quantidade);

  void update(double dt) {
    // FAÇA: avança t; para cada grupo, solta enquanto o próximo horário
    //       (atraso + soltos * intervalo) já passou e ainda há inimigos
  }
}
""")],
gabarito=[("posicaoEm e Gerador.update", r"""  Vector2 posicaoEm(double progresso) {
    var resta = progresso.clamp(0, total).toDouble();
    for (var i = 0; i < trechos.length; i++) {
      if (resta <= trechos[i]) {
        final t = trechos[i] == 0 ? 0.0 : resta / trechos[i];
        return pontos[i] + (pontos[i + 1] - pontos[i]) * t;
      }
      resta -= trechos[i];
    }
    return pontos.last.clone();
  }

  void update(double dt) {
    t += dt;
    for (final g in grupos) {
      var n = _soltos[g] ?? 0;
      while (n < g.quantidade && t >= g.atraso + n * g.intervalo) {
        soltar(g.tipo);
        n++;
      }
      _soltos[g] = n;
    }
  }
// Fim da onda: gerador.terminouDeSoltar && nenhum inimigo vivo.""")],
pronto=["Os gatos seguem a polilinha do mapa com velocidade constante", "Cada inimigo sabe seu progresso e chegar aos ossos tira vidas", "As ondas vêm de JSON e cada grupo sai no tempo certo", "O fim da onda libera o botão Próxima onda"],
quiz=[
("Para que serve o progresso de cada inimigo?", ["Só para desenhar", "Para posição, escolha de alvo das torres e saber quando chegou", "Para contar moedas"], 1,
 "Uma única medida resolve três problemas."),
("Como o inimigo encontra o caminho neste mapa?", ["Com A* a cada quadro", "Avança ao longo de uma polilinha fixa", "Andando aleatório"], 1,
 "No mapa com caminho fixo, basta avançar a distância ao longo da linha."),
("Quando a onda termina?", ["Quando o tempo acaba", "Quando todos os inimigos foram soltos e nenhum está vivo", "Quando a primeira torre atira"], 1,
 "As duas condições juntas: não falta soltar e não sobrou ninguém."),
]
)

aula(
id=66, parte=15, titulo="Torres: alcance, alvo e projéteis",
resumo="Construir torres na grade, alcance circular, escolher o alvo (primeiro, último, mais forte, mais perto), mirar girando e projéteis instantâneos, guiados e em área.",
usa=["Aulas 4, 16 e 65"],
teoria=r"""
<p>As torres são o que o jogador controla. Quase todo tower defense se resume a três perguntas para cada torre, a cada quadro: <b>quem está no alcance?</b> <b>em quem atirar?</b> <b>posso atirar agora?</b></p>
<h4>Construir na grade</h4>
<p>Torres ocupam blocos de 48×48 fora do caminho. Ao escolher uma torre na barra, um "fantasma" translúcido segue o dedo, verde onde pode construir e vermelho onde não pode (caminho, água, outra torre), com o círculo de alcance desenhado.</p>
<h4>Alcance e escolha do alvo</h4>
<p>Está no alcance quem tem <code>distância² &lt;= alcance²</code> (comparar quadrados evita a raiz). Entre esses, a torre escolhe pela <b>estratégia</b>, que o jogador troca tocando na torre:</p>
<table class="tab"><thead><tr><th>Estratégia</th><th>Critério</th><th>Bom para</th></tr></thead><tbody>
<tr><td>Primeiro</td><td>maior progresso</td><td>o padrão: segura quem está quase chegando</td></tr>
<tr><td>Último</td><td>menor progresso</td><td>torres de lentidão no começo do caminho</td></tr>
<tr><td>Mais forte</td><td>mais vida</td><td>catapulta contra o gato grandão</td></tr>
<tr><td>Mais perto</td><td>menor distância</td><td>torres de curto alcance</td></tr>
</tbody></table>
<h4>Três tipos de projétil</h4>
<ul>
<li><b>Instantâneo</b> (latidor): o dano é aplicado na hora; desenha-se só um efeito.</li>
<li><b>Guiado</b> (bolinha): voa até o alvo corrigindo a direção; se o alvo morrer no caminho, segue até o último ponto e some.</li>
<li><b>Em área</b> (catapulta): mira a <b>posição futura</b> do alvo (progresso + velocidade × tempo de voo) e causa dano a todos num raio.</li>
</ul>
<h4>Mirar e cadência</h4>
<p>A torre gira até o alvo com velocidade limitada e só atira quando o ângulo está perto o bastante. A cadência é um contador regressivo: atira quando chega a zero e volta para <code>1 / tirosPorSegundo</code>.</p>
<p class="nota">Procurar alvos entre centenas de inimigos para dezenas de torres pesa. Uma grade espacial (Aula 16) ou procurar só a cada 0,1 s resolve.</p>
""",
passos=[
"Crie a barra de torres e o fantasma verde/vermelho com o círculo de alcance.",
"FAÇA: complete <code>escolherAlvo</code> com as quatro estratégias.",
"FAÇA: complete o giro limitado e a cadência da torre.",
"Faça os três projéteis: instantâneo, guiado e em área com mira na posição futura.",
"Toque numa torre para ver alcance, trocar a estratégia e vender.",
"Teste com 200 inimigos e 30 torres e meça o tempo do quadro.",
],
arquivos=[("lib/torre.dart", r"""import 'dart:math';

import 'package:flame/components.dart';

import 'inimigo.dart';

enum Estrategia { primeiro, ultimo, maisForte, maisPerto }

class Torre extends PositionComponent {
  Torre({required this.alcance, required this.tirosPorSegundo, required this.giroPorSegundo});
  final double alcance, tirosPorSegundo, giroPorSegundo;
  Estrategia estrategia = Estrategia.primeiro;
  double recarga = 0;
  double mira = 0;                 // ângulo atual do canhão

  Inimigo? escolherAlvo(Iterable<Inimigo> inimigos) {
    // FAÇA: filtra vivos no alcance (distância ao quadrado) e escolhe pela estratégia
    return null;
  }

  /// Gira em direção ao alvo e devolve true se pode atirar neste quadro.
  bool mirarEAtirar(Inimigo alvo, double dt) {
    // FAÇA: ângulo desejado; diferença normalizada entre -pi e pi; gira no máximo giroPorSegundo*dt;
    //       recarga -= dt; atira se recarga <= 0 e diferença < 0.1
    return false;
  }
}
""")],
gabarito=[("escolherAlvo e mirarEAtirar", r"""  Inimigo? escolherAlvo(Iterable<Inimigo> inimigos) {
    final a2 = alcance * alcance;
    final perto = inimigos.where((i) => i.vivo && i.position.distanceToSquared(position) <= a2).toList();
    if (perto.isEmpty) return null;
    int Function(Inimigo, Inimigo) cmp = switch (estrategia) {
      Estrategia.primeiro => (a, b) => b.progresso.compareTo(a.progresso),
      Estrategia.ultimo => (a, b) => a.progresso.compareTo(b.progresso),
      Estrategia.maisForte => (a, b) => b.vida.compareTo(a.vida),
      Estrategia.maisPerto => (a, b) =>
          a.position.distanceToSquared(position).compareTo(b.position.distanceToSquared(position)),
    };
    perto.sort(cmp);
    return perto.first;
  }

  bool mirarEAtirar(Inimigo alvo, double dt) {
    final d = alvo.position - position;
    final desejado = atan2(d.y, d.x);
    var dif = desejado - mira;
    while (dif > pi) { dif -= 2 * pi; }
    while (dif < -pi) { dif += 2 * pi; }
    final passo = giroPorSegundo * dt;
    mira += dif.clamp(-passo, passo);
    recarga -= dt;
    if (recarga <= 0 && dif.abs() < 0.1) {
      recarga = 1 / tirosPorSegundo;
      return true;
    }
    return false;
  }
// Catapulta: alvoFuturo = caminho.posicaoEm(alvo.progresso + alvo.velocidade * tempoDeVoo).""")],
pronto=["O fantasma mostra onde pode construir e o alcance", "As quatro estratégias escolhem o alvo certo", "As torres giram com limite e respeitam a cadência", "Os três projéteis funcionam e o jogo aguenta 200 inimigos e 30 torres"],
quiz=[
("Por que comparar a distância ao quadrado com o alcance ao quadrado?", ["Evita calcular a raiz quadrada a cada teste", "Fica mais preciso", "O Flame exige"], 0,
 "Mesmo resultado, menos cálculo."),
("A estratégia \"primeiro\" escolhe o inimigo com...", ["Menor vida", "Maior progresso no caminho", "Menor distância da torre"], 1,
 "O mais adiantado é o que está mais perto dos ossos."),
("Por que a catapulta mira a posição futura?", ["Porque o projétil leva tempo para chegar e o alvo continua andando", "Para errar de propósito", "Porque a posição atual não existe"], 0,
 "Progresso + velocidade × tempo de voo dá onde o alvo vai estar."),
]
)

aula(
id=67, parte=15, titulo="Mapa aberto: o labirinto feito pelo jogador",
resumo="Um modo sem caminho fixo: os gatos seguem um campo de fluxo calculado por busca em largura a partir dos ossos, e é proibido construir uma torre que feche o caminho.",
usa=["Aulas 16, 44 e 65"],
teoria=r"""
<p>No segundo modo do jogo, o quintal é aberto: o jogador constrói onde quiser e as torres viram as <b>paredes</b> do labirinto. Quanto mais longo o caminho que os gatos são obrigados a fazer, mais tempo as torres têm para atirar.</p>
<h4>Muitos inimigos, um destino</h4>
<p>Rodar A* para cada um de 200 gatos seria caro, e todos vão para o mesmo lugar. A solução é o <b>campo de fluxo</b>: uma única busca em largura <b>a partir dos ossos</b> preenche cada bloco com a distância até eles. Cada gato só olha os 4 vizinhos do bloco onde está e anda para o de menor distância.</p>
<pre data-lang="text">5 4 3 2 3
6 # # 1 2
7 8 # 0 1     0 = ossos, # = torre
8 9 # 1 2</pre>
<h4>Quando recalcular</h4>
<p>Só quando uma torre é construída ou vendida. Uma busca em largura numa grade de 30×20 leva microssegundos: pode ser feita na hora do toque.</p>
<h4>Proibido fechar o caminho</h4>
<p>Antes de confirmar uma torre, o jogo calcula o campo <b>como se ela já estivesse lá</b>. Se a entrada ficar sem distância (inalcançável) ou se algum gato vivo ficar preso, a construção é recusada e o fantasma fica vermelho. É a mesma ideia do verificador de mundo do metroidvania (Aula 44): provar com busca, não com fé.</p>
<h4>Gatos voadores</h4>
<p>Pombas ignoram o labirinto e voam em linha reta até os ossos. Elas obrigam o jogador a ter torres que atinjam o ar, e não precisam de campo nenhum.</p>
<p class="nota">O campo de fluxo também é ótimo para depurar: desenhe os números (ou setas) em cada bloco com uma tecla. Os alunos entendem a busca em largura vendo o labirinto mudar.</p>
""",
passos=[
"Crie o modo Quintal Aberto com a grade de construção ocupando o mapa todo.",
"FAÇA: complete a busca em largura a partir dos ossos que gera o campo de distâncias.",
"FAÇA: complete a validação que recusa torres que bloqueiam a entrada ou prendem um gato.",
"Faça os gatos andarem para o vizinho de menor distância, com movimento suave entre centros de blocos.",
"Acrescente as pombas voadoras em linha reta e uma torre antiaérea.",
"Mostre o campo (números ou setas) com a tecla F3.",
],
arquivos=[("lib/fluxo.dart", r"""import 'dart:collection';
import 'dart:math';

class CampoFluxo {
  CampoFluxo(this.largura, this.altura);
  final int largura, altura;
  late List<int> dist;                       // -1 = inalcançável

  int _i(int x, int y) => y * largura + x;
  int distEm(Point<int> p) => dist[_i(p.x, p.y)];

  /// Busca em largura a partir de [destino], sem passar pelos blocos em [bloqueados].
  void calcular(Point<int> destino, Set<Point<int>> bloqueados) {
    dist = List.filled(largura * altura, -1);
    // FAÇA
  }

  /// Vizinho para onde um inimigo em [p] deve andar (o de menor distância).
  Point<int> proximo(Point<int> p) {
    // FAÇA
    return p;
  }
}

/// Pode construir em [novo] sem fechar a entrada nem prender os inimigos em [ocupados]?
bool podeConstruir(Point<int> novo, CampoFluxo campo, Point<int> destino, Point<int> entrada,
    Set<Point<int>> torres, Iterable<Point<int>> ocupados) {
  // FAÇA: não pode construir sobre inimigos, destino ou entrada;
  //       calcula com a torre nova e confere entrada e cada ocupado; se recusar, restaura o campo
  return false;
}
""")],
gabarito=[("calcular, proximo e podeConstruir", r"""  void calcular(Point<int> destino, Set<Point<int>> bloqueados) {
    dist = List.filled(largura * altura, -1);
    final fila = Queue<Point<int>>()..add(destino);
    dist[_i(destino.x, destino.y)] = 0;
    const dirs = [Point(1, 0), Point(-1, 0), Point(0, 1), Point(0, -1)];
    while (fila.isNotEmpty) {
      final p = fila.removeFirst();
      for (final d in dirs) {
        final v = Point(p.x + d.x, p.y + d.y);
        if (v.x < 0 || v.y < 0 || v.x >= largura || v.y >= altura) continue;
        if (bloqueados.contains(v) || dist[_i(v.x, v.y)] != -1) continue;
        dist[_i(v.x, v.y)] = dist[_i(p.x, p.y)] + 1;
        fila.add(v);
      }
    }
  }

  Point<int> proximo(Point<int> p) {
    var melhor = p;
    var melhorD = distEm(p);
    for (final d in const [Point(1, 0), Point(-1, 0), Point(0, 1), Point(0, -1)]) {
      final v = Point(p.x + d.x, p.y + d.y);
      if (v.x < 0 || v.y < 0 || v.x >= largura || v.y >= altura) continue;
      final dv = distEm(v);
      if (dv >= 0 && (melhorD < 0 || dv < melhorD)) {
        melhor = v;
        melhorD = dv;
      }
    }
    return melhor;
  }

bool podeConstruir(Point<int> novo, CampoFluxo campo, Point<int> destino, Point<int> entrada,
    Set<Point<int>> torres, Iterable<Point<int>> ocupados) {
  if (novo == destino || novo == entrada || ocupados.contains(novo) || torres.contains(novo)) return false;
  campo.calcular(destino, {...torres, novo});
  final ok = campo.distEm(entrada) >= 0 && ocupados.every((p) => campo.distEm(p) >= 0);
  if (!ok) campo.calcular(destino, torres);           // restaura o campo anterior
  return ok;
}""")],
pronto=["Uma busca em largura gera o campo e os gatos seguem para os ossos", "O campo só é recalculado ao construir ou vender", "Torres que fecham o caminho ou prendem gatos são recusadas", "Pombas voam direto e a tecla F3 mostra o campo"],
quiz=[
("Por que um campo de fluxo em vez de A* para cada gato?", ["Todos vão ao mesmo destino: uma busca a partir dele serve para todos", "A* não funciona em grade", "Porque é mais bonito"], 0,
 "Uma busca em largura a partir dos ossos atende todos os inimigos."),
("Como o jogo sabe que uma torre fecharia o caminho?", ["Calcula o campo com a torre e verifica se a entrada ficou inalcançável", "Pergunta ao jogador", "Não tem como saber"], 0,
 "Provar com busca antes de confirmar a construção."),
("Cada gato decide para onde andar olhando...", ["O mapa inteiro", "Os 4 vizinhos do bloco atual", "A torre mais perto"], 1,
 "Anda para o vizinho com menor distância."),
]
)

aula(
id=68, parte=15, titulo="Economia, melhorias e tipos de dano",
resumo="Moedas por abate e juros, vender por 70%, árvores de melhoria com escolhas exclusivas, armadura e tipos de dano, e efeitos de lentidão e veneno que se acumulam do jeito certo.",
usa=["Aulas 52, 57 e 66"],
teoria=r"""
<p>Num tower defense, cada moeda é uma decisão: mais uma torre barata ou melhorar a que já existe? O jogo fica interessante quando nenhuma resposta é sempre certa.</p>
<h4>Entrada de moedas</h4>
<ul>
<li>Abate: cada inimigo dá um valor (gato 5, grandão 30).</li>
<li>Bônus por chamar a onda mais cedo, proporcional ao tempo poupado.</li>
<li>Juros: no fim da onda, +5% das moedas guardadas (máximo 50). Premia quem economiza, mas arriscar demais perde ossos.</li>
<li>Vender devolve 70% de tudo que foi gasto na torre: mudar de ideia custa.</li>
</ul>
<h4>Melhorias com caminhos</h4>
<p>Cada torre tem 3 níveis de melhoria e, no nível 3, uma <b>escolha exclusiva</b>: o regador vira "mangueira" (molha em linha, mais dano) ou "irrigador" (área, lentidão maior). Escolhas exclusivas fazem duas partidas no mesmo mapa serem diferentes.</p>
<h4>Armadura e tipos de dano</h4>
<table class="tab"><thead><tr><th>Dano \ Inimigo</th><th>Gato comum</th><th>Gato de capacete</th><th>Pomba</th></tr></thead><tbody>
<tr><td>Impacto (catapulta)</td><td>100%</td><td>50%</td><td>não atinge</td></tr>
<tr><td>Água (regador)</td><td>100%</td><td>100%</td><td>50%</td></tr>
<tr><td>Som (latidor)</td><td>100%</td><td>150%</td><td>100%</td></tr>
</tbody></table>
<p>A tabela é dado (um mapa de mapas). Ela força o jogador a misturar torres, em vez de só construir a melhor.</p>
<h4>Efeitos que se acumulam</h4>
<p>Lentidão de duas torres não pode somar 60% + 60% = parado. Regras comuns: <b>lentidão</b> usa só a mais forte ativa; <b>veneno</b> soma as pilhas até um máximo, cada uma com sua duração. A velocidade final é calculada a cada quadro a partir da lista de efeitos ativos, nunca guardada alterada (senão um bug deixa o gato lento para sempre).</p>
<p class="nota">Mostre os efeitos no inimigo: azul para molhado e lento, verde pulsando para veneno. O jogador precisa ver por que um gato está andando devagar.</p>
""",
passos=[
"Crie as moedas por abate, bônus de onda antecipada e juros.",
"Crie a tela da torre com melhorias, a escolha exclusiva do nível 3 e o botão Vender (70%).",
"FAÇA: complete o dano com a tabela de tipos e armaduras.",
"FAÇA: complete a velocidade com lentidão (a mais forte) e o veneno com pilhas.",
"Mostre os efeitos no inimigo com cores e partículas.",
"Monte uma onda com gatos de capacete e pombas e confira que só uma torre não resolve.",
],
arquivos=[("lib/efeitos.dart", r"""enum TipoDano { impacto, agua, som }
enum Armadura { comum, capacete, ave }

const tabelaDano = {
  TipoDano.impacto: {Armadura.comum: 1.0, Armadura.capacete: 0.5, Armadura.ave: 0.0},
  TipoDano.agua: {Armadura.comum: 1.0, Armadura.capacete: 1.0, Armadura.ave: 0.5},
  TipoDano.som: {Armadura.comum: 1.0, Armadura.capacete: 1.5, Armadura.ave: 1.0},
};

class Lentidao { Lentidao(this.fracao, this.restante); final double fracao; double restante; }
class Veneno { Veneno(this.danoPorSegundo, this.restante); final double danoPorSegundo; double restante; }

class Estados {
  final lentidoes = <Lentidao>[];
  final venenos = <Veneno>[];
  static const maxVenenos = 5;

  int dano(int base, TipoDano tipo, Armadura armadura) {
    // FAÇA
    return base;
  }

  void envenenar(Veneno v) {
    // FAÇA: se já tem o máximo, substitui o de menor tempo restante
  }

  /// Avança os efeitos e devolve (fator de velocidade, dano de veneno neste quadro).
  (double, double) update(double dt) {
    // FAÇA: diminui restantes e remove os vencidos; fator = 1 - maior fração; veneno soma tudo * dt
    return (1, 0);
  }
}
""")],
gabarito=[("dano, envenenar e update", r"""  int dano(int base, TipoDano tipo, Armadura armadura) =>
      (base * tabelaDano[tipo]![armadura]!).round();

  void envenenar(Veneno v) {
    if (venenos.length >= maxVenenos) {
      venenos.sort((a, b) => a.restante.compareTo(b.restante));
      venenos.removeAt(0);
    }
    venenos.add(v);
  }

  (double, double) update(double dt) {
    for (final l in lentidoes) { l.restante -= dt; }
    for (final v in venenos) { v.restante -= dt; }
    lentidoes.removeWhere((l) => l.restante <= 0);
    venenos.removeWhere((v) => v.restante <= 0);
    final maior = lentidoes.fold<double>(0, (m, l) => l.fracao > m ? l.fracao : m);
    final veneno = venenos.fold<double>(0, (s, v) => s + v.danoPorSegundo) * dt;
    return (1 - maior, veneno);
  }
// No inimigo: final (fator, v) = estados.update(dt); progresso += velocidadeBase * fator * dt; vida -= v;""")],
pronto=["Moedas entram por abate, onda antecipada e juros; vender devolve 70%", "As melhorias têm uma escolha exclusiva no nível 3", "A tabela de dano muda o resultado contra capacetes e pombas", "Lentidão não acumula, veneno acumula até 5 e os efeitos aparecem no inimigo"],
quiz=[
("Por que a lentidão usa só a mais forte ativa?", ["Para várias torres não pararem o inimigo de vez", "Porque é mais fácil de desenhar", "Por acaso"], 0,
 "Somar frações levaria a velocidade a zero."),
("Por que calcular a velocidade a cada quadro a partir dos efeitos?", ["Guardar a velocidade alterada pode deixá-la errada para sempre se um efeito não for desfeito", "Porque é mais rápido", "Para usar mais memória"], 0,
 "Velocidade base × fator atual é sempre correta."),
("Para que serve a tabela de tipos de dano?", ["Obrigar o jogador a misturar torres", "Deixar o jogo mais lento", "Só para enfeite"], 0,
 "Cada inimigo resiste a algo: uma torre só não resolve tudo."),
]
)

aula(
id=69, parte=15, titulo="Ondas equilibradas, velocidade 2× e modo infinito",
resumo="Uma curva de dificuldade por orçamento de ameaça, simulação de ondas sem tela para testar se dá para vencer, velocidade 2× com passo fixo e um modo infinito gerado com semente.",
usa=["Aulas 30, 54, 59 e 68"],
teoria=r"""
<p>Escrever 40 ondas à mão é cansativo e difícil de equilibrar. O jogo pode <b>gerar</b> as ondas a partir de uma curva e conferir com simulação.</p>
<h4>Orçamento de ameaça</h4>
<p>Cada tipo de inimigo tem um custo de ameaça (gato 1, rápido 1,5, capacete 3, pomba 2, grandão 12). A onda <i>n</i> recebe um orçamento, por exemplo <code>10 × 1,15^n</code>, e "compra" inimigos até gastar. Regras simples deixam as ondas variadas:</p>
<ul>
<li>tipos liberados aos poucos (capacete a partir da onda 5, pomba da 8);</li>
<li>a cada 10 ondas, uma onda de chefe com um grandão e escolta;</li>
<li>no máximo 2 tipos por onda, para cada onda ter uma "cara".</li>
</ul>
<h4>Simular sem tela</h4>
<p>Com a lógica separada da Flame (inimigos, torres e efeitos em Dart puro, e passo fixo), dá para rodar uma onda inteira em milissegundos. Um teste coloca um conjunto de torres "razoável" para o dinheiro disponível e confere quantos ossos sobram. Se uma onda perde mais de 5 ossos com a defesa razoável, o orçamento dela está alto demais.</p>
<h4>Velocidade 2× e 3×</h4>
<p>Acelerar <b>não</b> é multiplicar o <code>dt</code>: com passos maiores, projéteis atravessam inimigos sem colidir e o resultado muda. Com passo fixo, acelerar é rodar <b>mais passos por quadro</b>: em 2×, dois passos de 1/60 por quadro. O resultado é idêntico ao da velocidade normal.</p>
<pre data-lang="dart">acumulado += dt * velocidadeJogo;
while (acumulado &gt;= passo) { simulacao.passo(passo); acumulado -= passo; }</pre>
<h4>Modo infinito</h4>
<p>Depois da onda 40, as ondas continuam geradas pela mesma curva, com a semente da partida. O placar é a onda alcançada; com a semente do dia (Aula 23), toda a turma enfrenta as mesmas ondas.</p>
<p class="nota">O simulador também serve para escrever testes de regressão: "com esta defesa, a onda 12 deixa 18 ossos". Se uma mudança no código alterar esse número sem querer, o teste avisa.</p>
""",
passos=[
"Defina o custo de ameaça de cada inimigo e a onda em que cada tipo é liberado.",
"FAÇA: complete o gerador de ondas por orçamento, com no máximo 2 tipos e chefe a cada 10.",
"Separe a simulação (inimigos, torres, efeitos) da Flame e rode com passo fixo.",
"FAÇA: complete a velocidade 2× e 3× rodando mais passos por quadro.",
"Escreva um teste que simula as ondas 1 a 20 com uma defesa razoável e lista os ossos perdidos por onda.",
"Crie o modo infinito com semente da partida e o desafio diário.",
],
arquivos=[("lib/ondas.dart", r"""import 'dart:math';

class TipoInimigo {
  const TipoInimigo(this.nome, this.ameaca, this.liberaNaOnda);
  final String nome;
  final double ameaca;
  final int liberaNaOnda;
}

const tipos = [
  TipoInimigo('gato', 1, 1), TipoInimigo('gato_rapido', 1.5, 3),
  TipoInimigo('gato_capacete', 3, 5), TipoInimigo('pomba', 2, 8),
];

/// Devolve quantos de cada tipo a onda [n] terá.
Map<String, int> gerarOnda(int n, Random rnd) {
  final r = <String, int>{};
  var orcamento = 10 * pow(1.15, n).toDouble();
  // FAÇA: a cada 10 ondas, põe 1 'gato_grandao' (ameaça 12) e desconta
  // FAÇA: escolhe até 2 tipos liberados e compra alternando entre eles até o orçamento acabar
  return r;
}
""")],
gabarito=[("gerarOnda", r"""Map<String, int> gerarOnda(int n, Random rnd) {
  final r = <String, int>{};
  var orcamento = 10 * pow(1.15, n).toDouble();
  if (n % 10 == 0) {
    r['gato_grandao'] = 1;
    orcamento -= 12;
  }
  final liberados = tipos.where((t) => t.liberaNaOnda <= n).toList()..shuffle(rnd);
  final escolhidos = liberados.take(2).toList();
  var i = 0;
  while (escolhidos.isNotEmpty) {
    final t = escolhidos[i % escolhidos.length];
    if (t.ameaca > orcamento) {
      escolhidos.remove(t);                 // não cabe mais; tenta o outro
      continue;
    }
    r[t.nome] = (r[t.nome] ?? 0) + 1;
    orcamento -= t.ameaca;
    i++;
  }
  return r;
}
// Velocidade: acumulado += dt * velocidadeJogo; while (acumulado >= passo) { sim.passo(passo); acumulado -= passo; }""")],
pronto=["As ondas saem de uma curva de orçamento com tipos liberados aos poucos", "A simulação roda sem tela e lista os ossos perdidos por onda", "Velocidade 2× e 3× dá o mesmo resultado da normal", "O modo infinito e o desafio diário usam semente"],
quiz=[
("Por que acelerar rodando mais passos, e não multiplicando o dt?", ["Passos maiores mudam colisões e o resultado; mais passos fixos mantêm tudo igual", "Porque multiplicar é proibido", "Para gastar menos bateria"], 0,
 "Com passo fixo, 2× é só fazer dois passos por quadro."),
("O que é o orçamento de ameaça de uma onda?", ["Quanto o jogador pode gastar", "Um total de pontos que a onda gasta comprando inimigos com custos diferentes", "O número de torres"], 1,
 "Cada inimigo custa ameaça; a curva diz quanto cada onda pode gastar."),
("Para que simular ondas sem tela?", ["Para testar em milissegundos se as ondas podem ser vencidas e detectar mudanças sem querer", "Para não precisar de sprites", "Para o jogo rodar sem celular"], 0,
 "Simulação vira teste de equilíbrio e de regressão."),
]
)
