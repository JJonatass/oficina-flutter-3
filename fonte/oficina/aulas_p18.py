from aulas_p1p2 import aula

# ---------------------------------------------------------------- PARTE 18 · TÁTICA POR TURNOS
aula(
id=80, parte=18, titulo="Táticas do Caramelo: grade, terreno e alcance de movimento",
resumo="Unidades numa grade com terrenos de custos diferentes, o alcance de movimento por Dijkstra, as casas alcançáveis destacadas e o caminho animado até o destino.",
usa=["Aulas 28, 50 e 67"],
teoria=r"""
<p>O décimo quarto jogo, <b>Táticas do Caramelo</b>, é estratégia por turnos em grade, no estilo Advance Wars e Fire Emblem: a matilha do caramelo (o caramelo, a vira-lata ágil, o pastor tanque e a salsicha arqueira) enfrenta o exército dos gatos num mapa de bairro. Aqui o raciocínio vale mais que o reflexo.</p>
<h4>Terreno com custo</h4>
<table class="tab"><thead><tr><th>Terreno</th><th>Custo para andar</th><th>Defesa</th></tr></thead><tbody>
<tr><td>Rua</td><td>1</td><td>0</td></tr>
<tr><td>Grama</td><td>1</td><td>+1</td></tr>
<tr><td>Arbusto</td><td>2</td><td>+2</td></tr>
<tr><td>Lama</td><td>3</td><td>−1</td></tr>
<tr><td>Muro, água</td><td>não passa</td><td>-</td></tr>
</tbody></table>
<p>O terreno vem do Ateliê de Mapas: cada bloco do tileset tem as propriedades <code>custo</code> e <code>defesa</code>.</p>
<h4>Onde a unidade pode ir?</h4>
<p>Cada unidade tem pontos de movimento (vira-lata 6, pastor 4). As casas alcançáveis são as que têm <b>custo acumulado</b> até ela menor ou igual a esse valor. Com custos diferentes, a busca em largura não serve (ela supõe custo 1); usa-se <b>Dijkstra</b>: uma fila de prioridade que sempre expande a casa de menor custo acumulado.</p>
<h4>Regras de passagem</h4>
<ul>
<li>Pode atravessar casas de aliados, mas não parar nelas.</li>
<li>Não atravessa inimigos.</li>
<li>Opcional (zona de controle): entrar numa casa vizinha a um inimigo encerra o movimento.</li>
</ul>
<h4>Mostrar e andar</h4>
<p>Tocar numa unidade pinta de azul as casas alcançáveis. Passar o dedo por elas desenha uma seta com o caminho (refeito pelo "veio de" do Dijkstra). Confirmar faz a unidade andar casa a casa com animação.</p>
<p class="nota">É a mesma família de algoritmos do labirinto (Aula 67) e do A* da Oficina 2. Dijkstra é a busca em largura que respeita custos; A* é Dijkstra com uma estimativa de distância que o apressa.</p>
""",
passos=[
"Crie o projeto <code>taticas_do_caramelo</code> e um mapa de bairro no Ateliê de Mapas com custo e defesa por bloco.",
"Crie as 4 unidades da matilha e 4 tipos de gato com movimento, vida, ataque, defesa e alcance.",
"FAÇA: complete o Dijkstra que devolve o custo e o \"veio de\" de cada casa alcançável.",
"FAÇA: complete a reconstrução do caminho até a casa escolhida.",
"Pinte as casas alcançáveis, desenhe a seta do caminho e anime a unidade casa a casa.",
"Implemente as regras de passar por aliados e não parar sobre eles.",
],
arquivos=[("lib/movimento.dart", r"""import 'dart:collection';
import 'dart:math';

class Mapa {
  Mapa(this.largura, this.altura, this.custo);
  final int largura, altura;
  final int? Function(Point<int>) custo;          // null = não passa
}

class Alcance {
  final custo = <Point<int>, int>{};
  final veioDe = <Point<int>, Point<int>>{};
}

/// Casas alcançáveis a partir de [origem] com [movimento] pontos.
/// [bloqueio] devolve true para inimigos (não atravessa).
Alcance alcance(Mapa m, Point<int> origem, int movimento, bool Function(Point<int>) bloqueio) {
  final a = Alcance()..custo[origem] = 0;
  final fila = SplayTreeSet<(int, int, int)>((p, q) =>
      p.$1 != q.$1 ? p.$1.compareTo(q.$1) : p.$2 != q.$2 ? p.$2.compareTo(q.$2) : p.$3.compareTo(q.$3));
  fila.add((0, origem.x, origem.y));
  // FAÇA: enquanto houver: tira o de menor custo; para os 4 vizinhos dentro do mapa, passáveis e sem inimigo,
  //       novo = custo + custo do vizinho; se <= movimento e melhor que o conhecido, atualiza e põe na fila
  return a;
}

List<Point<int>> caminho(Alcance a, Point<int> destino) {
  // FAÇA: volta pelo veioDe até a origem e inverte
  return [];
}
""")],
gabarito=[("alcance e caminho", r"""  while (fila.isNotEmpty) {
    final (c, x, y) = fila.first;
    fila.remove(fila.first);
    final p = Point(x, y);
    if (c > a.custo[p]!) continue;
    for (final d in const [Point(1, 0), Point(-1, 0), Point(0, 1), Point(0, -1)]) {
      final v = p + d;
      if (v.x < 0 || v.y < 0 || v.x >= m.largura || v.y >= m.altura) continue;
      final cv = m.custo(v);
      if (cv == null || bloqueio(v)) continue;
      final novo = c + cv;
      if (novo > movimento) continue;
      if (novo < (a.custo[v] ?? 1 << 30)) {
        a.custo[v] = novo;
        a.veioDe[v] = p;
        fila.add((novo, v.x, v.y));
      }
    }
  }

List<Point<int>> caminho(Alcance a, Point<int> destino) {
  final r = <Point<int>>[destino];
  var atual = destino;
  while (a.veioDe.containsKey(atual)) {
    atual = a.veioDe[atual]!;
    r.add(atual);
  }
  return r.reversed.toList();
}
// Casas onde pode PARAR: a.custo.keys sem as ocupadas por aliados (a própria origem pode).""")],
pronto=["O terreno do mapa tem custo e defesa por bloco", "O Dijkstra mostra exatamente as casas alcançáveis com cada movimento", "A seta mostra o caminho e a unidade anda casa a casa", "Aliados podem ser atravessados mas não ocupados; inimigos bloqueiam"],
quiz=[
("Por que Dijkstra, e não busca em largura, para o movimento?", ["Os terrenos têm custos diferentes", "Dijkstra é mais curto de escrever", "Busca em largura não funciona em grade"], 0,
 "Busca em largura supõe que todo passo custa 1."),
("O que a fila de prioridade do Dijkstra faz?", ["Sempre expande a casa de menor custo acumulado", "Expande a casa mais longe", "Sorteia a próxima casa"], 0,
 "Assim, cada casa é fechada já com o menor custo."),
("Uma unidade pode parar na casa de um aliado?", ["Sim", "Pode atravessar, mas não parar", "Não pode nem atravessar"], 1,
 "Atravessar ajuda a manobrar; ocupar a mesma casa não."),
]
)

aula(
id=81, parte=18, titulo="Ataque, linha de visão e previsão de combate",
resumo="Alcance de ataque corpo a corpo e à distância, linha de visão pelo algoritmo de Bresenham, cobertura do terreno, contra-ataque e a janela de previsão que mostra o resultado antes de confirmar.",
usa=["Aulas 52, 56 e 80"],
teoria=r"""
<p>Num jogo tático, o jogador precisa <b>saber</b> o que vai acontecer antes de decidir. Por isso o combate é previsível e mostrado antes de confirmar.</p>
<h4>Alcance de ataque</h4>
<p>Distância em grade é a de Manhattan: <code>|dx| + |dy|</code>. O caramelo ataca a 1 casa; a salsicha arqueira, de 2 a 3 (não ataca colado). As casas atacáveis aparecem em vermelho, somando as casas alcançáveis do movimento com o alcance da arma.</p>
<h4>Linha de visão</h4>
<p>A arqueira só acerta quem ela <b>vê</b>. Traça-se uma reta de casa em casa entre os dois com o <b>algoritmo de Bresenham</b> (o mesmo que desenha linhas em pixels): se alguma casa no meio for muro, não há visão. Arbustos não bloqueiam, mas dão cobertura.</p>
<h4>Fórmula de combate</h4>
<pre data-lang="text">dano = max(1, ataque − (defesa + defesa do terreno))
chance de acerto = 90% − 10% × defesa do terreno do alvo
crítico: 5%, dano × 2</pre>
<p>Como no RPG (Aula 52), é uma função pura com <code>Random</code> injetado. Se o alvo sobreviver e o atacante estiver no alcance dele, há <b>contra-ataque</b> (com a mesma fórmula).</p>
<h4>A janela de previsão</h4>
<table class="tab"><thead><tr><th></th><th>Caramelo</th><th>Gato soldado</th></tr></thead><tbody>
<tr><td>Vida</td><td>18 → 14</td><td>15 → 7</td></tr>
<tr><td>Dano</td><td>8</td><td>4</td></tr>
<tr><td>Acerto</td><td>80%</td><td>90%</td></tr>
<tr><td>Crítico</td><td>5%</td><td>5%</td></tr>
</tbody></table>
<p>Mostrar números honestos é essencial: um jogo tático que "rouba" na sorte escondida perde a confiança do jogador.</p>
<p class="nota">Um detalhe famoso: as pessoas sentem 90% como "certeza" e ficam indignadas quando erram. Alguns jogos mostram 90% mas usam uma chance real um pouco maior para chances altas. É um bom debate com a turma sobre honestidade e percepção.</p>
""",
passos=[
"FAÇA: complete a linha de visão com Bresenham, bloqueada por muros.",
"Mostre as casas atacáveis (movimento + alcance da arma), respeitando alcance mínimo e visão.",
"FAÇA: complete a previsão de combate (dano, acerto, crítico e contra-ataque) sem sortear.",
"Monte a janela de previsão com vida antes e depois para os dois lados.",
"Resolva o combate com Random injetado, com animações de ataque, erro, crítico e contra-ataque.",
"Escreva testes da fórmula com sementes fixas e da linha de visão com muros no meio.",
],
arquivos=[("lib/combate.dart", r"""import 'dart:math';

import 'unidade.dart';

/// Casas entre a e b (sem incluir as pontas) pela reta de Bresenham.
List<Point<int>> linha(Point<int> a, Point<int> b) {
  final r = <Point<int>>[];
  // FAÇA
  return r;
}

bool temVisao(Point<int> a, Point<int> b, bool Function(Point<int>) bloqueiaVisao) =>
    linha(a, b).every((p) => !bloqueiaVisao(p));

class Previsao {
  Previsao(this.dano, this.acerto, this.contraDano, this.contraAcerto, this.temContra);
  final int dano, contraDano;
  final double acerto, contraAcerto;
  final bool temContra;
}

Previsao prever(Unidade atacante, Unidade alvo, int defTerrenoAlvo, int defTerrenoAtacante) {
  // FAÇA: dano e acerto da fórmula; contra-ataque se o alvo sobrevive ao dano e o atacante está no alcance dele
  throw UnimplementedError();
}
""")],
gabarito=[("linha e prever", r"""List<Point<int>> linha(Point<int> a, Point<int> b) {
  final r = <Point<int>>[];
  var x = a.x, y = a.y;
  final dx = (b.x - a.x).abs(), dy = -(b.y - a.y).abs();
  final sx = a.x < b.x ? 1 : -1, sy = a.y < b.y ? 1 : -1;
  var erro = dx + dy;
  while (true) {
    if (x == b.x && y == b.y) break;
    final e2 = 2 * erro;
    if (e2 >= dy) { erro += dy; x += sx; }
    if (e2 <= dx) { erro += dx; y += sy; }
    if (!(x == b.x && y == b.y)) r.add(Point(x, y));
  }
  return r;
}

Previsao prever(Unidade atacante, Unidade alvo, int defTerrenoAlvo, int defTerrenoAtacante) {
  int dano(Unidade a, Unidade d, int def) => max(1, a.ataque - (d.defesa + def));
  double acerto(int def) => (0.9 - 0.1 * def).clamp(0.1, 1.0);
  final d = dano(atacante, alvo, defTerrenoAlvo);
  final dist = (atacante.pos.x - alvo.pos.x).abs() + (atacante.pos.y - alvo.pos.y).abs();
  final temContra = alvo.vida > d && dist >= alvo.alcanceMin && dist <= alvo.alcanceMax;
  return Previsao(d, acerto(defTerrenoAlvo), dano(alvo, atacante, defTerrenoAtacante),
      acerto(defTerrenoAtacante), temContra);
}
// A previsão mostra o pior caso do contra-ataque (supõe que o primeiro golpe acertou).""")],
pronto=["A linha de visão para nos muros e não nos arbustos", "As casas atacáveis respeitam alcance mínimo, máximo e visão", "A janela mostra dano, acerto, crítico e vida antes e depois dos dois lados", "O combate e o contra-ataque seguem a previsão e os testes passam"],
quiz=[
("Qual distância se usa numa grade de 4 direções?", ["Euclidiana", "Manhattan: |dx| + |dy|", "Sempre 1"], 1,
 "É o número de passos sem diagonal."),
("Para que serve o algoritmo de Bresenham aqui?", ["Traçar as casas entre atacante e alvo para conferir a linha de visão", "Desenhar o mapa", "Calcular o dano"], 0,
 "Se alguma casa no meio for muro, não há visão."),
("Por que mostrar a previsão do combate antes de confirmar?", ["Num jogo tático o jogador decide com informação; números honestos mantêm a confiança", "Para deixar o jogo mais lento", "Por obrigação técnica"], 0,
 "Decisão informada é o coração do gênero."),
]
)

aula(
id=82, parte=18, titulo="Turnos, ações e desfazer o movimento",
resumo="Fase do jogador e fase do inimigo, cada unidade com mover e agir uma vez, desfazer o movimento antes de agir, ações como comandos e condições de vitória e derrota por mapa.",
usa=["Aulas 33, 52 e 81"],
teoria=r"""
<p>No estilo Advance Wars, os turnos são por <b>fase</b>: o jogador move todas as unidades dele, na ordem que quiser; depois o exército inimigo move todas as dele.</p>
<h4>O ciclo de uma unidade</h4>
<table class="tab"><thead><tr><th>Estado</th><th>Pode</th></tr></thead><tbody>
<tr><td>Pronta</td><td>ser selecionada e mover</td></tr>
<tr><td>Moveu</td><td>atacar, usar item, esperar, ou <b>desfazer</b> o movimento</td></tr>
<tr><td>Agiu</td><td>nada até o próximo turno (fica acinzentada)</td></tr>
</tbody></table>
<p>Desfazer o movimento antes de agir é generoso e importante: o jogador testa uma posição, vê a previsão de combate e volta se não gostar. Depois de agir, não há volta, porque o combate envolveu sorte.</p>
<h4>Ações como comandos</h4>
<p>Cada ação é um <b>comando</b> (padrão da Aula 52): <code>Mover(unidade, caminho)</code>, <code>Atacar(unidade, alvo, semente)</code>, <code>Esperar(unidade)</code>, <code>EncerrarFase()</code>. Guardando a lista de comandos da partida:</p>
<ul>
<li>desfazer o último movimento é desfazer o último comando, se for um <code>Mover</code>;</li>
<li>o <b>replay</b> da batalha é rodar os comandos de novo (com as sementes, o resultado é idêntico);</li>
<li>o save no meio da batalha é a lista de comandos.</li>
</ul>
<h4>Vitória e derrota por mapa</h4>
<p>Cada mapa declara seus objetivos: derrotar todos, derrotar o general dos gatos, chegar a uma casa, ou sobreviver N turnos. Derrota: o caramelo cai (ele é o líder) ou o prazo acaba. Conferidos depois de cada comando.</p>
<h4>Ajuda para quem joga</h4>
<ul>
<li>"Próxima unidade pronta" com uma tecla; encerrar a fase pede confirmação se ainda há unidades prontas.</li>
<li>Segurar sobre um inimigo mostra o alcance de ataque dele (movimento + arma) em vermelho: o jogador vê onde é perigoso parar.</li>
</ul>
<p class="nota">A fase inimiga precisa ser rápida de assistir: câmera pulando para cada unidade, animações curtas e um botão para acelerar.</p>
""",
passos=[
"Crie a máquina de estados das fases (jogador, inimigo) e o ciclo de cada unidade (pronta, moveu, agiu).",
"FAÇA: complete os comandos Mover, Atacar, Esperar com executar e, no Mover, desfazer.",
"FAÇA: complete o histórico com desfazer do último movimento antes de agir.",
"Declare os objetivos de cada mapa e confira vitória e derrota após cada comando.",
"Mostre o alcance de perigo de um inimigo ao segurar o dedo sobre ele.",
"Grave os comandos de uma batalha e reproduza como replay.",
],
arquivos=[("lib/comandos.dart", r"""import 'dart:math';

import 'batalha.dart';
import 'unidade.dart';

abstract class Comando {
  void executar(Batalha b);
  bool get desfazivel => false;
  void desfazer(Batalha b) {}
}

class Mover extends Comando {
  Mover(this.unidade, this.destino);
  final Unidade unidade;
  final Point<int> destino;
  late Point<int> _origem;

  @override
  void executar(Batalha b) {
    // FAÇA: guarda origem, move e marca estado moveu
  }

  @override
  bool get desfazivel => true;

  @override
  void desfazer(Batalha b) {
    // FAÇA
  }
}

class Atacar extends Comando {
  Atacar(this.unidade, this.alvo, this.semente);
  final Unidade unidade, alvo;
  final int semente;
  @override
  void executar(Batalha b) {
    b.resolverCombate(unidade, alvo, Random(semente));
    unidade.estado = EstadoUnidade.agiu;
  }
}

class Historico {
  final comandos = <Comando>[];

  void fazer(Comando c, Batalha b) {
    c.executar(b);
    comandos.add(c);
  }

  /// Desfaz o último comando se for desfazível (um Mover sem ação depois).
  bool desfazer(Batalha b) {
    // FAÇA
    return false;
  }
}
""")],
gabarito=[("Mover e Historico.desfazer", r"""  @override
  void executar(Batalha b) {
    _origem = unidade.pos;
    unidade.pos = destino;
    unidade.estado = EstadoUnidade.moveu;
  }

  @override
  void desfazer(Batalha b) {
    unidade.pos = _origem;
    unidade.estado = EstadoUnidade.pronta;
  }

  bool desfazer(Batalha b) {
    if (comandos.isEmpty || !comandos.last.desfazivel) return false;
    final c = comandos.removeLast();
    if (c is Mover && c.unidade.estado != EstadoUnidade.moveu) {
      comandos.add(c);                 // já agiu depois de mover: não volta
      return false;
    }
    c.desfazer(b);
    return true;
  }
// Replay: final nova = Batalha.do(mapaInicial); for (final c in gravados) c.executar(nova);""")],
pronto=["Fase do jogador e fase do inimigo se alternam", "Cada unidade move e age uma vez, e o movimento pode ser desfeito antes de agir", "Vitória e derrota seguem os objetivos do mapa", "O alcance de perigo aparece e o replay repete a batalha igualzinha"],
quiz=[
("Por que permitir desfazer o movimento, mas não o ataque?", ["O movimento não envolve sorte; o ataque já sorteou o resultado", "Porque ataques não são comandos", "Por limite de memória"], 0,
 "Testar posições é planejamento; desfazer um ataque seria trapaça com a sorte."),
("Como o replay reproduz a batalha igualzinha?", ["Gravando um vídeo", "Rodando de novo a lista de comandos, com as sementes de cada ataque", "Não reproduz"], 1,
 "Mesmos comandos e mesmas sementes dão o mesmo resultado."),
("Para que mostrar o alcance de ataque de um inimigo?", ["Para o jogador ver onde é perigoso parar", "Para enfeitar", "Para o inimigo atacar mais"], 0,
 "Informação para decidir bem."),
]
)

aula(
id=83, parte=18, titulo="Uma IA que avalia jogadas",
resumo="O exército dos gatos pensando: gerar todas as jogadas de cada unidade, pontuar com uma função de avaliação (dano, chance de abate, perigo da casa) e personalidades diferentes só mudando pesos.",
usa=["Aulas 53, 59 e 82"],
teoria=r"""
<p>A IA tática não precisa "pensar como gente": ela <b>lista</b> as jogadas possíveis, dá uma <b>nota</b> para cada uma e escolhe a maior. A inteligência mora na função que dá a nota.</p>
<h4>Gerar jogadas</h4>
<p>Para uma unidade, uma jogada é (casa de destino, ação). Destinos: todas as casas alcançáveis (Aula 80). Ações em cada destino: atacar cada inimigo no alcance com visão, ou esperar. São algumas centenas de jogadas por unidade: dá para avaliar todas.</p>
<h4>A função de avaliação</h4>
<pre data-lang="text">nota = pesoDano × dano esperado
     + pesoAbate × chance de derrotar o alvo
     + pesoAlvo × valor do alvo (o caramelo vale muito)
     − pesoContra × dano esperado do contra-ataque
     − pesoPerigo × perigo da casa
     + pesoTerreno × defesa do terreno</pre>
<p><b>Dano esperado</b> = dano × chance de acerto. O <b>perigo da casa</b> vem de um <b>mapa de ameaça</b>: para cada unidade do jogador, soma-se o dano que ela poderia causar em cada casa que ela alcança atacar no próximo turno. É calculado uma vez por fase.</p>
<h4>Personalidades por pesos</h4>
<table class="tab"><thead><tr><th>Gato</th><th>Estilo</th><th>Pesos marcantes</th></tr></thead><tbody>
<tr><td>Soldado</td><td>equilibrado</td><td>todos médios</td></tr>
<tr><td>Valentão</td><td>ataca sempre</td><td>dano alto, perigo quase zero</td></tr>
<tr><td>Atirador</td><td>cauteloso</td><td>perigo alto, contra-ataque alto</td></tr>
<tr><td>Guarda</td><td>defende uma área</td><td>bônus por ficar perto do ponto que protege</td></tr>
</tbody></table>
<h4>Ordem das unidades</h4>
<p>A ordem importa: quem ataca primeiro pode abrir espaço ou enfraquecer um alvo para outro terminar. Uma regra simples funciona bem: a cada passo, avaliar a melhor jogada de <b>todas</b> as unidades que ainda não agiram e executar a de maior nota; repetir.</p>
<p class="nota">Erros de propósito deixam a IA mais humana: na dificuldade fácil, escolha entre as 3 melhores jogadas com sorteio em vez de sempre a melhor.</p>
""",
passos=[
"FAÇA: complete a geração de jogadas de uma unidade (destinos × ações).",
"FAÇA: complete o mapa de ameaça das unidades do jogador.",
"FAÇA: complete a função de avaliação com os pesos.",
"Crie as 4 personalidades como conjuntos de pesos em JSON.",
"Faça a fase inimiga escolher, a cada passo, a melhor jogada entre todas as unidades restantes.",
"Crie a dificuldade fácil com sorteio entre as 3 melhores e compare com a normal.",
],
arquivos=[("lib/ia.dart", r"""import 'dart:math';

import 'batalha.dart';
import 'combate.dart';
import 'unidade.dart';

class Pesos {
  const Pesos({this.dano = 1, this.abate = 20, this.alvo = 1, this.contra = 1, this.perigo = 0.5, this.terreno = 1});
  final double dano, abate, alvo, contra, perigo, terreno;
}

class Jogada {
  Jogada(this.unidade, this.destino, this.alvo);
  final Unidade unidade;
  final Point<int> destino;
  final Unidade? alvo;           // null = esperar
  double nota = 0;
}

List<Jogada> gerarJogadas(Batalha b, Unidade u) {
  // FAÇA: para cada casa onde pode parar, uma jogada de esperar e uma para cada inimigo atacável dali
  return [];
}

/// Para cada casa, o dano total que as unidades de [lado] poderiam causar ali no próximo turno.
Map<Point<int>, double> mapaAmeaca(Batalha b, Lado lado) {
  // FAÇA
  return {};
}

double avaliar(Batalha b, Jogada j, Pesos p, Map<Point<int>, double> ameaca) {
  // FAÇA
  return 0;
}
""")],
gabarito=[("gerarJogadas, mapaAmeaca e avaliar", r"""List<Jogada> gerarJogadas(Batalha b, Unidade u) {
  final r = <Jogada>[];
  for (final casa in b.casasOndePodeParar(u)) {
    r.add(Jogada(u, casa, null));
    for (final inimigo in b.inimigosDe(u)) {
      if (b.podeAtacarDe(u, casa, inimigo)) r.add(Jogada(u, casa, inimigo));
    }
  }
  return r;
}

Map<Point<int>, double> mapaAmeaca(Batalha b, Lado lado) {
  final m = <Point<int>, double>{};
  for (final u in b.unidades.where((u) => u.lado == lado && u.vivo)) {
    final casasAtaque = <Point<int>>{};
    for (final casa in b.casasOndePodeParar(u)) {
      casasAtaque.addAll(b.casasAtacaveisDe(u, casa));
    }
    for (final c in casasAtaque) {
      m[c] = (m[c] ?? 0) + u.ataque.toDouble();
    }
  }
  return m;
}

double avaliar(Batalha b, Jogada j, Pesos p, Map<Point<int>, double> ameaca) {
  var nota = p.terreno * b.defesaTerreno(j.destino) - p.perigo * (ameaca[j.destino] ?? 0);
  final alvo = j.alvo;
  if (alvo != null) {
    final pv = prever(j.unidade.em(j.destino), alvo, b.defesaTerreno(alvo.pos), b.defesaTerreno(j.destino));
    final esperado = pv.dano * pv.acerto;
    final chanceAbate = pv.dano >= alvo.vida ? pv.acerto : 0.0;
    nota += p.dano * esperado + p.abate * chanceAbate + p.alvo * alvo.valor;
    if (pv.temContra) nota -= p.contra * pv.contraDano * pv.contraAcerto * pv.acerto;
  }
  return nota;
}
// Fase inimiga: while (há prontas) { todas as jogadas de todas as prontas; avaliar; executar a maior. }""")],
pronto=["Cada unidade inimiga gera e avalia todas as suas jogadas", "O mapa de ameaça faz a IA evitar casas perigosas", "As 4 personalidades se comportam de forma visivelmente diferente", "A IA escolhe a cada passo a melhor jogada entre todas as unidades, e o fácil erra de propósito"],
quiz=[
("Como essa IA escolhe o que fazer?", ["Lista todas as jogadas, dá uma nota a cada uma e escolhe a maior", "Copia o jogador", "Sorteia sempre"], 0,
 "Gerar e avaliar: a inteligência está na função de nota."),
("O que é o mapa de ameaça?", ["O dano que o adversário poderia causar em cada casa no próximo turno", "O mapa do Tiled", "A lista de inimigos mortos"], 0,
 "Mostra onde é perigoso parar."),
("Como criar um gato valentão e um atirador cauteloso com o mesmo código?", ["Escrevendo duas IAs", "Mudando os pesos da função de avaliação", "Dando mais vida ao valentão"], 1,
 "Personalidade é só um conjunto de pesos."),
]
)

aula(
id=84, parte=18, titulo="Campanha, névoa de guerra e IA contra IA",
resumo="Uma campanha de mapas com unidades que sobem de nível e podem cair para sempre, névoa de guerra por visão, e torneios de IA contra IA para equilibrar unidades e mapas.",
usa=["Aulas 54, 59, 81 e 83"],
teoria=r"""
<p>Para virar um jogo completo, os mapas formam uma <b>campanha</b>, e as unidades levam a história de uma batalha para a outra.</p>
<h4>Unidades que crescem</h4>
<ul>
<li>Experiência por ação (atacar 10, derrotar 30); a cada 100, sobe de nível com aumentos sorteados por taxas de cada classe (o pastor cresce em defesa, a vira-lata em movimento e esquiva).</li>
<li>No nível 10, escolhe uma promoção (salsicha arqueira → besteira ou batedora).</li>
<li><b>Queda permanente</b> opcional: unidade derrotada não volta. O jogador escolhe no começo (modo clássico ou casual). Isso muda completamente o peso de cada decisão.</li>
</ul>
<h4>Névoa de guerra</h4>
<p>Em alguns mapas, só se vê o que as unidades enxergam: cada unidade tem um raio de visão, e uma casa é visível se alguma unidade aliada a vê (distância e, opcionalmente, linha de visão da Aula 81). As casas fora da visão ficam escuras e os inimigos nelas somem. A IA também deve respeitar a névoa, senão ela "trapaceia".</p>
<h4>Torneio de IA contra IA</h4>
<p>Como o jogo é lógica pura com comandos (Aula 82), dá para colocar a IA dos dois lados e rodar centenas de batalhas sem tela:</p>
<table class="tab"><thead><tr><th>Pergunta</th><th>Experimento</th></tr></thead><tbody>
<tr><td>Uma unidade está forte demais?</td><td>trocar uma unidade por outra do mesmo custo e comparar as vitórias</td></tr>
<tr><td>O mapa favorece um lado?</td><td>trocar os lados e ver se a taxa de vitória muda</td></tr>
<tr><td>Qual personalidade é melhor?</td><td>torneio todos contra todos</td></tr>
</tbody></table>
<p class="nota">Os resultados dos torneios dependem da IA: uma IA que não sabe usar a arqueira vai dizer que a arqueira é fraca. Desconfie dos números e confira jogando, como na Aula 59.</p>
<h4>Acabamento</h4>
<p>Retratos nas falas antes e depois de cada mapa, tela de preparação para escolher quais unidades levar, câmera que segue a ação na fase inimiga, e o replay da Aula 82 para assistir à melhor batalha da turma.</p>
""",
passos=[
"Crie a campanha com 5 mapas e a tela de preparação para escolher as unidades.",
"FAÇA: complete a subida de nível com taxas por classe e semente.",
"Acrescente a queda permanente como opção do modo clássico.",
"FAÇA: complete a névoa de guerra pelas visões aliadas e faça a IA respeitá-la.",
"Crie o torneio de IA contra IA sem tela e rode os três experimentos da tabela.",
"Ajuste uma unidade e um mapa com base nos torneios e confira jogando.",
],
arquivos=[("lib/campanha.dart", r"""import 'dart:math';

import 'unidade.dart';

class Taxas {
  const Taxas({required this.vida, required this.ataque, required this.defesa, required this.movimento});
  final double vida, ataque, defesa, movimento;     // chance de subir 1 em cada nível
}

/// Soma a experiência; a cada 100 sobe um nível com aumentos sorteados. Devolve os níveis ganhos.
int ganharExperiencia(Unidade u, int xp, Taxas t, Random rnd) {
  // FAÇA
  return 0;
}

/// Casas visíveis por ao menos uma unidade de [aliados].
Set<Point<int>> visiveis(Iterable<Unidade> aliados, int largura, int altura,
    bool Function(Point<int> de, Point<int> para) temVisao) {
  // FAÇA: para cada aliado vivo, todas as casas a distância Manhattan <= u.visao com linha de visão
  return {};
}
""")],
gabarito=[("ganharExperiencia e visiveis", r"""int ganharExperiencia(Unidade u, int xp, Taxas t, Random rnd) {
  u.xp += xp;
  var niveis = 0;
  while (u.xp >= 100) {
    u.xp -= 100;
    u.nivel++;
    niveis++;
    if (rnd.nextDouble() < t.vida) u.vidaMax++;
    if (rnd.nextDouble() < t.ataque) u.ataque++;
    if (rnd.nextDouble() < t.defesa) u.defesa++;
    if (rnd.nextDouble() < t.movimento) u.movimento++;
  }
  return niveis;
}

Set<Point<int>> visiveis(Iterable<Unidade> aliados, int largura, int altura,
    bool Function(Point<int> de, Point<int> para) temVisao) {
  final r = <Point<int>>{};
  for (final u in aliados.where((u) => u.vivo)) {
    for (var dy = -u.visao; dy <= u.visao; dy++) {
      for (var dx = -u.visao + dy.abs(); dx <= u.visao - dy.abs(); dx++) {
        final p = Point(u.pos.x + dx, u.pos.y + dy);
        if (p.x < 0 || p.y < 0 || p.x >= largura || p.y >= altura) continue;
        if (temVisao(u.pos, p)) r.add(p);
      }
    }
  }
  return r;
}
// IA com névoa: gerarJogadas só considera inimigos em visiveis(unidadesDosGatos, ...).""")],
pronto=["A campanha de 5 mapas tem preparação e leva as unidades adiante", "As unidades sobem de nível pelas taxas da classe e a queda permanente é opcional", "A névoa de guerra esconde o que ninguém vê, para o jogador e para a IA", "O torneio de IA contra IA rodou os três experimentos e guiou um ajuste conferido jogando"],
quiz=[
("O que a queda permanente muda no jogo?", ["Cada decisão pesa mais, porque perder uma unidade é para sempre", "Nada", "Deixa o jogo mais rápido"], 0,
 "Por isso costuma ser uma opção, não uma obrigação."),
("Por que a IA também deve respeitar a névoa de guerra?", ["Senão ela trapaceia vendo o que não deveria", "Para ficar mais rápida", "Porque a névoa é só visual"], 0,
 "Regras iguais para os dois lados."),
("Por que desconfiar dos resultados do torneio de IA?", ["Eles dependem de como a IA joga: uma unidade mal usada parece fraca", "Porque computadores erram contas", "Não há motivo"], 0,
 "Confira jogando antes de mudar o jogo."),
]
)
