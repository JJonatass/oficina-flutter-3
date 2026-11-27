"""Arquivos prontos que completam as aulas.

Cada aula abaixo usa classes que nenhuma aula entregava inteiras (o aluno teria de escrevê-las só a partir
do texto). Estes modelos entram no fim da lista de arquivos da aula, já completos, sem FAÇA, e a aula ganha
um passo dizendo que eles estão ali. Assim o projeto da aula compila do jeito que vem.
"""
from aulas_p1p2 import AULAS

MODELOS = {}       # id da aula -> [(caminho, conteúdo)]
SUBSTITUI = {}     # id da aula -> nome do arquivo de trecho que o modelo completo substitui


def modelo(aula_id, caminho, conteudo, substitui=None):
    MODELOS.setdefault(aula_id, []).append((caminho, conteudo.strip() + "\n"))
    if substitui:
        SUBSTITUI.setdefault(aula_id, []).append(substitui)


# ---------------------------------------------------------------- Parte 6 · masmorra
modelo(21, "lib/masmorra_game.dart", r"""
// Modelo pronto: o jogo da masmorra com pool de tiros, paredes, inimigos e colisão por quadtree.
// O caramelo top-down vem da Parte 5 (copie caramelo_top.dart e adicione no onLoad).
import 'dart:math';
import 'dart:ui' show Rect;

import 'package:core_game/core_game.dart';
import 'package:flame/collisions.dart';
import 'package:flame/components.dart';
import 'package:flame/game.dart';
import 'package:flame/input.dart';

import 'combate/tiro.dart';
import 'geracao/masmorra.dart';

/// Guarda componentes fora de uso para reaproveitar, em vez de criar e destruir.
class Pool<T extends Component> {
  Pool(this.criar);
  final T Function() criar;
  final _livres = <T>[];

  T pegar() => _livres.isNotEmpty ? _livres.removeLast() : criar();

  void devolver(T c) {
    c.removeFromParent();
    _livres.add(c);
  }
}

class Parede extends PositionComponent {
  Parede({required super.position, required super.size});

  @override
  Future<void> onLoad() async => add(RectangleHitbox(collisionType: CollisionType.passive));
}

class Inimigo extends SpriteComponent with HasGameReference<MasmorraGame> {
  Inimigo({required super.position}) : super(size: Vector2.all(16), anchor: Anchor.center);
  int vida = 3;

  @override
  Future<void> onLoad() async {
    sprite = await game.loadSprite('gato.png');
    add(CircleHitbox());
  }

  void levarTiro() {
    vida--;
    if (vida <= 0) removeFromParent();
  }
}

class MasmorraGame extends FlameGame
    with HasQuadTreeCollisionDetection, HasKeyboardHandlerComponents, Sensacao {
  MasmorraGame({this.semente = 1})
      : super(camera: CameraComponent.withFixedResolution(width: 320, height: 180));

  final int semente;
  static const bloco = 16.0, colunas = 11, linhas = 9;
  static const larguraSala = colunas * bloco, alturaSala = linhas * bloco;

  late final Masmorra masmorra;
  late final tiros = Pool<Tiro>(Tiro.new);
  final _rnd = Random();

  @override
  Future<void> onLoad() async {
    masmorra = gerarMasmorra(semente);
    initializeCollisionDetection(
      mapDimensions: const Rect.fromLTWH(-3000, -3000, 6000, 6000),
      minimumDistance: 16,
    );
    for (final (sx, sy) in masmorra.salas) {
      _montarSala(sx, sy);
    }
    camera.viewfinder.position = Vector2(larguraSala / 2, alturaSala / 2);
  }

  /// Quatro paredes por sala, com uma porta de 3 blocos onde existe sala vizinha.
  void _montarSala(int sx, int sy) {
    final o = Vector2(sx * larguraSala, sy * alturaSala);
    void lado(Vector2 inicio, Vector2 passo, int n, bool porta) {
      for (var i = 0; i < n; i++) {
        final meio = (i - n ~/ 2).abs() <= 1;
        if (porta && meio) continue;
        world.add(Parede(position: inicio + passo * i.toDouble(), size: Vector2.all(bloco)));
      }
    }

    final s = masmorra.salas;
    lado(o, Vector2(bloco, 0), colunas, s.contains((sx, sy - 1)));
    lado(o + Vector2(0, alturaSala - bloco), Vector2(bloco, 0), colunas, s.contains((sx, sy + 1)));
    lado(o, Vector2(0, bloco), linhas, s.contains((sx - 1, sy)));
    lado(o + Vector2(larguraSala - bloco, 0), Vector2(0, bloco), linhas, s.contains((sx + 1, sy)));
  }

  void atirar(Vector2 origem, Vector2 dir) {
    final t = tiros.pegar()..reiniciar(origem, dir);
    world.add(t);
  }

  /// Um ponto aleatório junto à borda da sala inicial, para as ondas de inimigos.
  Vector2 pontoNaBorda() {
    final x = bloco * 1.5 + _rnd.nextDouble() * (larguraSala - bloco * 3);
    final y = bloco * 1.5 + _rnd.nextDouble() * (alturaSala - bloco * 3);
    return _rnd.nextBool()
        ? Vector2(x, _rnd.nextBool() ? bloco * 1.5 : alturaSala - bloco * 1.5)
        : Vector2(_rnd.nextBool() ? bloco * 1.5 : larguraSala - bloco * 1.5, y);
  }
}
""", substitui="lib/masmorra_game.dart (trecho)")

# ---------------------------------------------------------------- Parte 9 · beat 'em up
modelo(38, "lib/briga_game.dart", r"""
// Modelo pronto: o jogo da Briga no Bairro com passo fixo, jogadores, inimigos e ondas.
import 'dart:math';

import 'package:core_game/core_game.dart';
import 'package:flame/components.dart';
import 'package:flame/game.dart';
import 'package:flame/input.dart';

import 'brigao.dart';

class BrigaGame extends FlameGame with HasKeyboardHandlerComponents, Sensacao {
  BrigaGame({this.criarInimigo})
      : super(camera: CameraComponent.withFixedResolution(width: 960, height: 540));

  /// Quem cria cada tipo de inimigo ('gato', 'gato_grande', 'chefe'...).
  final Brigao Function(String tipo, double x, double p)? criarInimigo;

  static const passo = 1 / 60;
  double _acumulado = 0;
  final jogadores = <Brigao>[];
  final inimigos = <Brigao>[];

  /// x do jogador mais à frente.
  double get jogadoresX => jogadores.isEmpty ? 0 : jogadores.map((j) => j.chao.x).reduce(max);

  bool get semInimigos => inimigos.every((i) => i.vida <= 0);

  /// Solta uma onda dos dois lados da tela, em profundidades diferentes.
  void soltarOnda(List<String> tipos) {
    final criar = criarInimigo;
    if (criar == null) return;
    final cx = camera.viewfinder.position.x;
    for (var i = 0; i < tipos.length; i++) {
      final lado = i.isEven ? 1 : -1;
      final p = Brigao.pMin + (i * 47) % (Brigao.pMax - Brigao.pMin);
      final b = criar(tipos[i], cx + lado * 540, p);
      inimigos.add(b);
      world.add(b);
    }
  }

  @override
  void update(double dt) {
    _acumulado += dt;
    while (_acumulado >= passo) {
      _acumulado -= passo;
      for (final b in [...jogadores, ...inimigos]) {
        b.quadro();
      }
    }
    inimigos.removeWhere((i) {
      if (i.vida > 0) return false;
      i.removeFromParent();
      return true;
    });
    super.update(dt);
  }
}
""")

# ---------------------------------------------------------------- Parte 13 · cartas
modelo(55, "lib/regras/carta.dart", r"""
// Modelo pronto para esta aula. Na Aula 56 a carta ganha a lista de efeitos.
enum AlvoCarta { inimigo, proprio, todos }

class Carta {
  Carta(this.nome, this.custo, this.alvo) : id = _proximo++;
  static int _proximo = 0;

  /// Único por carta: duas Mordidas no baralho são cartas diferentes.
  final int id;
  final String nome;
  final int custo;
  final AlvoCarta alvo;
}

List<Carta> baralhoInicial() => [
      for (var i = 0; i < 5; i++) Carta('Mordida', 1, AlvoCarta.inimigo),
      for (var i = 0; i < 4; i++) Carta('Rolar no Chão', 1, AlvoCarta.proprio),
      Carta('Latido Assustador', 1, AlvoCarta.inimigo),
    ];
""")
modelo(55, "lib/ui/carta_widget.dart", r"""
// Modelo pronto: o desenho da carta e a versão arrastável.
import 'package:flutter/widgets.dart';

import '../regras/carta.dart';

class CartaWidget extends StatelessWidget {
  const CartaWidget(this.carta, {super.key, this.escala = 1});
  final Carta carta;
  final double escala;

  @override
  Widget build(BuildContext context) {
    final ataque = carta.alvo == AlvoCarta.inimigo;
    return Transform.scale(
      scale: escala,
      child: Container(
        width: 140,
        height: 190,
        padding: const EdgeInsets.all(8),
        decoration: BoxDecoration(
          color: const Color(0xFFFFF4E0),
          borderRadius: BorderRadius.circular(12),
          border: Border.all(color: ataque ? const Color(0xFFB4442C) : const Color(0xFF2B6CB0), width: 3),
          boxShadow: const [BoxShadow(color: Color(0x40000000), blurRadius: 6, offset: Offset(0, 3))],
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Container(
              width: 28,
              height: 28,
              alignment: Alignment.center,
              decoration: const BoxDecoration(color: Color(0xFF2B6CB0), shape: BoxShape.circle),
              child: Text('${carta.custo}',
                  style: const TextStyle(color: Color(0xFFFFFFFF), fontWeight: FontWeight.bold)),
            ),
            const SizedBox(height: 8),
            Text(carta.nome,
                style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 16, color: Color(0xFF3A2A1A))),
            const Spacer(),
            Text(ataque ? 'Ataque' : 'Habilidade',
                style: const TextStyle(fontSize: 12, color: Color(0xFF7A6A5A))),
          ],
        ),
      ),
    );
  }
}

class CartaArrastavel extends StatelessWidget {
  const CartaArrastavel({super.key, required this.carta});
  final Carta carta;

  @override
  Widget build(BuildContext context) => Draggable<Carta>(
        data: carta,
        feedback: CartaWidget(carta, escala: 1.15),
        childWhenDragging: Opacity(opacity: 0.25, child: CartaWidget(carta)),
        child: CartaWidget(carta),
      );
}
""")
modelo(56, "lib/regras/combatente.dart", r"""
// Modelo pronto: o que o caramelo e os inimigos têm em comum no combate de cartas.
class Combatente {
  Combatente(this.nome, {required this.vidaMax}) : vida = vidaMax;
  final String nome;
  final int vidaMax;
  int vida;
  int bloqueio = 0;
  int energia = 3;
  int forca = 0;

  /// Estados com contagem de turnos: 'fraco', 'vulneravel'.
  final estados = <String, int>{};

  /// Só o caramelo compra cartas; o combate liga esta função às pilhas.
  void Function(int quantidade)? comprar;

  bool get vivo => vida > 0;
  bool temEstado(String e) => (estados[e] ?? 0) > 0;
  void aplicar(String e, int turnos) => estados[e] = (estados[e] ?? 0) + turnos;

  /// No fim do turno de quem tem os estados, cada contagem diminui 1.
  void fimDoTurno() {
    estados.updateAll((_, v) => v - 1);
    estados.removeWhere((_, v) => v <= 0);
  }
}
""")

# ---------------------------------------------------------------- Parte 14 · fazendinha
modelo(61, "lib/horta/cultura.dart", r"""
// Modelo pronto: as fichas das culturas. Para uma cultura nova, basta uma linha.
import '../tempo/relogio.dart';

class Cultura {
  const Cultura(this.nome,
      {required this.estacoes,
      required this.estagios,
      required this.preco,
      required this.precoSemente,
      this.rebrota = false,
      this.diasParaRebrotar = 0});
  final String nome;
  final Set<Estacao> estacoes;
  final List<int> estagios;          // dias de cada estágio
  final int preco, precoSemente;
  final bool rebrota;
  final int diasParaRebrotar;

  int get diasParaColher => estagios.fold(0, (a, b) => a + b);
}

const cenoura = Cultura('cenoura', estacoes: {Estacao.primavera}, estagios: [1, 1, 2], preco: 35, precoSemente: 15);
const batata = Cultura('batata', estacoes: {Estacao.primavera}, estagios: [1, 2, 2, 1], preco: 80, precoSemente: 50);
const tomate = Cultura('tomate',
    estacoes: {Estacao.verao}, estagios: [2, 2, 2, 2], preco: 60, precoSemente: 50, rebrota: true, diasParaRebrotar: 3);
const abobora = Cultura('abóbora', estacoes: {Estacao.outono}, estagios: [1, 2, 3, 4, 3], preco: 320, precoSemente: 100);
""")
modelo(62, "lib/itens/item.dart", r"""
// Modelo pronto: as fichas dos itens.
enum Categoria { ferramenta, semente, colheita, material, produto }

class Item {
  const Item(this.id, this.nome,
      {required this.preco, this.pilhaMax = 99, this.categoria = Categoria.material, this.icone = ''});
  final String id, nome;
  final int preco, pilhaMax;
  final Categoria categoria;
  final String icone;                // nome do sprite no Ateliê

  @override
  String toString() => nome;
}

const enxada = Item('enxada', 'Enxada', preco: 0, pilhaMax: 1, categoria: Categoria.ferramenta);
const regador = Item('regador', 'Regador', preco: 0, pilhaMax: 1, categoria: Categoria.ferramenta);
const sementeCenoura = Item('semente_cenoura', 'Semente de cenoura', preco: 15, categoria: Categoria.semente);
const cenouraItem = Item('cenoura', 'Cenoura', preco: 35, categoria: Categoria.colheita);
const madeira = Item('madeira', 'Madeira', preco: 2);
const pedra = Item('pedra', 'Pedra', preco: 2);
const carvao = Item('carvao', 'Carvão', preco: 15);
const fibra = Item('fibra', 'Fibra', preco: 1);
""")

# ---------------------------------------------------------------- Parte 15 · tower defense
modelo(66, "lib/inimigo.dart", r"""
// Modelo pronto: o gato que segue o caminho da Aula 65 pelo progresso.
import 'package:flame/components.dart';

import 'caminho.dart';

class Inimigo extends PositionComponent {
  Inimigo({required this.caminho, this.velocidade = 40, this.vidaMax = 30, this.ossos = 1, this.moedas = 5})
      : vida = vidaMax,
        super(size: Vector2.all(48), anchor: Anchor.center);

  final Caminho caminho;
  final double velocidade;
  final int vidaMax, ossos, moedas;
  int vida;
  double progresso = 0;

  bool get chegou => progresso >= caminho.total;
  bool get vivo => vida > 0 && !chegou;

  void levarDano(int d) {
    vida = (vida - d).clamp(0, vidaMax);
    if (vida == 0) removeFromParent();
  }

  @override
  void update(double dt) {
    super.update(dt);
    progresso += velocidade * dt;
    position.setFrom(caminho.posicaoEm(progresso));
    if (chegou) removeFromParent();
  }
}
""")

# ---------------------------------------------------------------- Parte 18 · tática
modelo(80, "lib/unidade.dart", r"""
// Modelo pronto: a ficha de uma unidade da matilha ou do exército dos gatos.
import 'dart:math';

enum Lado { matilha, gatos }

enum EstadoUnidade { pronta, moveu, agiu }

class Unidade {
  Unidade(this.nome,
      {required this.lado,
      required this.pos,
      required this.vidaMax,
      required this.ataque,
      required this.defesa,
      required this.movimento,
      this.alcanceMin = 1,
      this.alcanceMax = 1,
      this.visao = 4,
      this.valor = 1})
      : vida = vidaMax;

  final String nome;
  final Lado lado;
  Point<int> pos;
  int vida, vidaMax, ataque, defesa, movimento;
  final int alcanceMin, alcanceMax, visao;

  /// Quanto vale derrotá-la (a IA da Aula 83 caça o caramelo).
  final double valor;
  int xp = 0, nivel = 1;
  EstadoUnidade estado = EstadoUnidade.pronta;

  bool get vivo => vida > 0;

  /// Cópia da unidade em outra casa, para prever um ataque sem mexer na original.
  Unidade em(Point<int> casa) => Unidade(nome,
      lado: lado,
      pos: casa,
      vidaMax: vidaMax,
      ataque: ataque,
      defesa: defesa,
      movimento: movimento,
      alcanceMin: alcanceMin,
      alcanceMax: alcanceMax,
      visao: visao,
      valor: valor)
    ..vida = vida;
}

Unidade caramelo(Point<int> p) =>
    Unidade('Caramelo', lado: Lado.matilha, pos: p, vidaMax: 20, ataque: 9, defesa: 3, movimento: 5, valor: 10);
Unidade viraLata(Point<int> p) =>
    Unidade('Vira-lata', lado: Lado.matilha, pos: p, vidaMax: 16, ataque: 7, defesa: 2, movimento: 6);
Unidade pastor(Point<int> p) =>
    Unidade('Pastor', lado: Lado.matilha, pos: p, vidaMax: 26, ataque: 8, defesa: 6, movimento: 4);
Unidade salsicha(Point<int> p) => Unidade('Salsicha arqueira',
    lado: Lado.matilha, pos: p, vidaMax: 14, ataque: 8, defesa: 1, movimento: 5, alcanceMin: 2, alcanceMax: 3);
Unidade gatoSoldado(Point<int> p) =>
    Unidade('Gato soldado', lado: Lado.gatos, pos: p, vidaMax: 15, ataque: 7, defesa: 2, movimento: 5);
""")
modelo(82, "lib/batalha.dart", r"""
// Modelo pronto: o estado da batalha e as consultas que os comandos e a IA usam.
import 'dart:math';

import 'combate.dart';
import 'movimento.dart';
import 'unidade.dart';

class Batalha {
  Batalha({required this.mapa, required this.unidades, required this.defesa, required this.bloqueiaVisao});
  final Mapa mapa;
  final List<Unidade> unidades;
  final int Function(Point<int> casa) defesa;
  final bool Function(Point<int> casa) bloqueiaVisao;

  int defesaTerreno(Point<int> p) => defesa(p);

  Unidade? unidadeEm(Point<int> p) {
    for (final u in unidades) {
      if (u.vivo && u.pos == p) return u;
    }
    return null;
  }

  Iterable<Unidade> inimigosDe(Unidade u) => unidades.where((o) => o.vivo && o.lado != u.lado);

  static int distancia(Point<int> a, Point<int> b) => (a.x - b.x).abs() + (a.y - b.y).abs();

  /// Casas onde a unidade pode terminar o movimento (atravessa aliados, não para sobre eles).
  Iterable<Point<int>> casasOndePodeParar(Unidade u) {
    final a = alcance(mapa, u.pos, u.movimento, (p) {
      final o = unidadeEm(p);
      return o != null && o.lado != u.lado;
    });
    return a.custo.keys.where((p) {
      final o = unidadeEm(p);
      return o == null || o == u;
    });
  }

  /// Casas que a unidade atacaria se estivesse em [casa].
  Iterable<Point<int>> casasAtacaveisDe(Unidade u, Point<int> casa) sync* {
    for (var dy = -u.alcanceMax; dy <= u.alcanceMax; dy++) {
      for (var dx = -u.alcanceMax; dx <= u.alcanceMax; dx++) {
        final p = Point(casa.x + dx, casa.y + dy);
        final d = dx.abs() + dy.abs();
        if (d < u.alcanceMin || d > u.alcanceMax) continue;
        if (p.x < 0 || p.y < 0 || p.x >= mapa.largura || p.y >= mapa.altura) continue;
        if (temVisao(casa, p, bloqueiaVisao)) yield p;
      }
    }
  }

  bool podeAtacarDe(Unidade u, Point<int> casa, Unidade alvo) {
    final d = distancia(casa, alvo.pos);
    return d >= u.alcanceMin && d <= u.alcanceMax && temVisao(casa, alvo.pos, bloqueiaVisao);
  }

  /// Ataque e contra-ataque com a fórmula da Aula 81 e um Random com semente.
  void resolverCombate(Unidade atacante, Unidade alvo, Random rnd) {
    final pv = prever(atacante, alvo, defesaTerreno(alvo.pos), defesaTerreno(atacante.pos));
    int golpe(int dano, double acerto) {
      if (rnd.nextDouble() >= acerto) return 0;
      return rnd.nextDouble() < 0.05 ? dano * 2 : dano;
    }

    alvo.vida = max(0, alvo.vida - golpe(pv.dano, pv.acerto));
    if (alvo.vivo && pv.temContra) {
      atacante.vida = max(0, atacante.vida - golpe(pv.contraDano, pv.contraAcerto));
    }
  }
}
""")


# ---------------------------------------------------------------- Parte 7 · o núcleo ganha arquivos
_EXPORTS = ["src/comportamentos/onda.dart", "src/comportamentos/patrulha.dart", "src/efeito_tela.dart",
            "src/recordes.dart", "src/sensacao.dart", "src/som.dart"]
for _aula, _novo in [(24, "src/luz.dart"), (25, "src/sombra.dart"), (26, "src/brilho.dart"), (29, "src/escala.dart")]:
    _EXPORTS = sorted(_EXPORTS + [_novo])
    modelo(_aula, "core_game/lib/core_game.dart",
           f"// Atualizado nesta aula: o núcleo passa a exportar {_novo}.\n"
           + "\n".join(f"export '{e}';" for e in _EXPORTS))


def aplicar():
    for a in AULAS:
        extras = MODELOS.get(a["id"])
        if not extras:
            continue
        tirar = set(SUBSTITUI.get(a["id"], []))
        a["arquivos"] = [x for x in a["arquivos"] if x[0] not in tirar] + extras
        nomes = ", ".join(f"<code>{c}</code>" for c, _ in extras)
        a["passos"] = list(a["passos"]) + [
            f"Arquivos prontos desta aula (no fim da lista abaixo): {nomes}. Eles completam o que a aula usa; "
            "leia, mas não precisa reescrever."
        ]
