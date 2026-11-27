from aulas_p1p2 import aula

# ---------------------------------------------------------------- PARTE 12 · RPG DE TURNOS
aula(
id=50, parte=12, titulo="A Lenda do Caramelo: exploração e batalha",
resumo="Dois modos no mesmo jogo: andar pelo mundo top-down e lutar numa tela de batalha por turnos, controlada por uma máquina de estados e por ações como objetos.",
usa=["Aulas 6, 7, 17 e 19"],
teoria=r"""
<p>O oitavo jogo, <b>A Lenda do Caramelo</b>, é um RPG de turnos clássico: o caramelo e seus amigos exploram o bairro, encontram inimigos e lutam escolhendo ações em menus. É o gênero em que o Flutter mais brilha: menus, listas, textos e animações de interface são o forte dele.</p>
<h4>Dois modos</h4>
<table class="tab"><thead><tr><th>Modo</th><th>O que é</th><th>Feito com</th></tr></thead><tbody>
<tr><td>Exploração</td><td>Andar pelo mapa, falar com vizinhos, abrir baús</td><td>O top-down da Parte 5 (Flame + Tiled + jenny)</td></tr>
<tr><td>Batalha</td><td>Heróis de um lado, inimigos do outro, turnos e menus</td><td>Uma tela própria: Flame para os personagens, Flutter para os menus</td></tr>
</tbody></table>
<p>O encontro troca de modo com uma transição (tela piscando e girando, como nos clássicos). Ao fim da batalha, o jogo volta exatamente onde o caramelo estava.</p>
<h4>A batalha é uma máquina de estados</h4>
<pre data-lang="text">início → ordem dos turnos → [vez de herói: escolher ação → escolher alvo]
       → executar ação (animação + números) → próximo da ordem
       → todos os inimigos caídos? vitória · todos os heróis caídos? derrota</pre>
<p>Cada estado tem um dono claro: na escolha, os menus do Flutter estão ativos; na execução, nada aceita toque até a animação acabar. Isso evita o erro clássico de apertar duas ações no mesmo turno.</p>
<h4>Ações como objetos</h4>
<p>Atacar, usar habilidade, usar item, defender e fugir são classes que seguem a mesma interface (o padrão <b>Command</b>): cada ação sabe quem age, em quem, e como se executa. Heróis e inimigos usam as mesmas ações; só muda quem escolhe (o jogador ou a IA da Aula 53). E ações são fáceis de testar sem tela nenhuma.</p>
<pre data-lang="dart">abstract class Acao {
  Acao(this.autor, this.alvos);
  final Lutador autor;
  final List&lt;Lutador&gt; alvos;
  Future&lt;void&gt; executar(Batalha b);   // anima e aplica o efeito
}</pre>
<p class="nota">A lógica da batalha não deve depender da Flame: uma classe <code>Batalha</code> pura em Dart, e a tela só mostra o que ela decide. Assim, a Aula 54 roda mil batalhas sem desenhar nada.</p>
""",
passos=[
"Crie o projeto <code>lenda_do_caramelo</code> com o top-down da Parte 5 como modo de exploração.",
"Crie <code>lib/batalha/batalha.dart</code> (lógica pura) e <code>lib/batalha/tela_batalha.dart</code> (Flame + menus Flutter).",
"FAÇA: complete a máquina de estados da <code>Batalha</code> com as fases do esquema.",
"FAÇA: crie as ações <code>Atacar</code> e <code>Defender</code> seguindo a interface <code>Acao</code>.",
"Faça um gato no mapa iniciar a batalha ao encostar, com transição, e voltar ao mapa no fim.",
"Monte o menu de ações (Atacar, Habilidade, Item, Defender, Fugir) e a escolha de alvo tocando no inimigo.",
],
arquivos=[("lib/batalha/batalha.dart", r"""enum Fase { inicio, escolhendo, executando, vitoria, derrota }

class Lutador {
  Lutador(this.nome, {required this.vidaMax, required this.ataque, required this.defesa,
      required this.velocidade, this.heroi = false})
      : vida = vidaMax;
  final String nome;
  final bool heroi;
  int vida, vidaMax, ataque, defesa, velocidade;
  bool defendendo = false;
  bool get vivo => vida > 0;
}

abstract class Acao {
  Acao(this.autor, this.alvos);
  final Lutador autor;
  final List<Lutador> alvos;
  Future<void> executar(Batalha b);
}

class Batalha {
  Batalha(this.herois, this.inimigos);
  final List<Lutador> herois, inimigos;
  Fase fase = Fase.inicio;
  List<Lutador> ordem = [];
  int vez = 0;
  final registro = <String>[];          // texto que aparece na caixa de mensagens

  Lutador get atual => ordem[vez];

  void comecar() {
    // FAÇA: ordem = todos os vivos ordenados por velocidade (maior primeiro); vez = 0; fase = escolhendo
  }

  Future<void> executar(Acao a) async {
    // FAÇA: fase = executando; await a.executar(this); checar vitória/derrota; senão avançar a vez
  }

  void avancar() {
    // FAÇA: próximo vivo da ordem; no fim da rodada, recalcular a ordem; tirar 'defendendo' de quem vai agir
  }
}
""")],
gabarito=[("Batalha (métodos) e ações", r"""  void comecar() {
    ordem = [...herois, ...inimigos].where((l) => l.vivo).toList()
      ..sort((a, b) => b.velocidade.compareTo(a.velocidade));
    vez = 0;
    fase = Fase.escolhendo;
  }

  Future<void> executar(Acao a) async {
    if (fase != Fase.escolhendo) return;          // ignora toque duplo
    fase = Fase.executando;
    await a.executar(this);
    if (inimigos.every((i) => !i.vivo)) { fase = Fase.vitoria; return; }
    if (herois.every((h) => !h.vivo)) { fase = Fase.derrota; return; }
    avancar();
    fase = Fase.escolhendo;
  }

  void avancar() {
    do {
      vez++;
      if (vez >= ordem.length) comecar();         // nova rodada, nova ordem
    } while (!atual.vivo);
    atual.defendendo = false;
  }

class Atacar extends Acao {
  Atacar(super.autor, super.alvos);
  @override
  Future<void> executar(Batalha b) async {
    final alvo = alvos.first;
    final dano = calcularDano(autor, alvo);        // fórmula da Aula 51
    alvo.vida = (alvo.vida - dano).clamp(0, alvo.vidaMax);
    b.registro.add('${autor.nome} atacou ${alvo.nome}: $dano de dano');
  }
}

class Defender extends Acao {
  Defender(Lutador autor) : super(autor, [autor]);
  @override
  Future<void> executar(Batalha b) async {
    autor.defendendo = true;                      // dano recebido pela metade até a próxima vez dele
    b.registro.add('${autor.nome} se defende');
  }
}
// A tela espera a animação (await) dentro de executar: a lógica pura só calcula; a TelaBatalha
// escuta o registro e anima golpe, número de dano e barra de vida.""")],
pronto=["Encostar num gato no mapa abre a batalha e o fim volta ao mesmo lugar", "A ordem dos turnos segue a velocidade e é recalculada a cada rodada", "Tocar duas vezes rápido não faz duas ações no mesmo turno", "Atacar e Defender funcionam como ações independentes da tela"],
quiz=[
("Por que separar a lógica da batalha da tela?", ["Para testar e simular batalhas sem desenhar nada", "Porque a Flame não sabe fazer menus", "Para gastar menos memória"], 0,
 "Uma classe Batalha pura pode rodar mil vezes num teste."),
("O que o padrão Command traz para as ações?", ["Todas seguem a mesma interface e servem para heróis e inimigos", "Mais velocidade", "Animações automáticas"], 0,
 "Cada ação sabe se executar; quem escolhe pode ser o jogador ou a IA."),
("Como a ordem dos turnos é decidida aqui?", ["Aleatoriamente", "Pela velocidade, maior primeiro, recalculada a cada rodada", "Heróis sempre primeiro"], 1,
 "Velocidade decide quem age antes; mudar a velocidade muda a ordem."),
]
)

aula(
id=51, parte=12, titulo="Atributos, fórmulas e elementos",
resumo="Vida, energia, ataque, defesa, velocidade e sorte; uma fórmula de dano com variação e crítico, e uma tabela de elementos com fraquezas e resistências.",
usa=["Aulas 8 e 50", "Estatística · distribuições e média"],
teoria=r"""
<p>Num RPG, os números <b>são</b> o jogo. Uma fórmula de dano boa é fácil de entender para quem joga e fácil de ajustar para quem cria.</p>
<h4>Atributos</h4>
<table class="tab"><thead><tr><th>Atributo</th><th>Para quê</th></tr></thead><tbody>
<tr><td>Vida (PV)</td><td>Chega a zero, o lutador cai</td></tr>
<tr><td>Energia (PE)</td><td>Gasta nas habilidades (Aula 52)</td></tr>
<tr><td>Ataque / Defesa</td><td>Entram na fórmula de dano</td></tr>
<tr><td>Velocidade</td><td>Ordem dos turnos</td></tr>
<tr><td>Sorte</td><td>Chance de crítico e de esquiva</td></tr>
</tbody></table>
<h4>A fórmula de dano</h4>
<pre data-lang="text">base     = ataque × poder_da_ação − defesa ÷ 2
variação = base × sorteio entre 0,9 e 1,1
crítico  = chance de (5% + sorte ÷ 4)% de dobrar o dano
elemento = × 2 (fraqueza), × 0,5 (resistência), × 1 (normal)
defesa   = × 0,5 se o alvo escolheu Defender
dano     = no mínimo 1</pre>
<p>A <b>variação</b> de ±10% deixa o combate menos robótico sem bagunçar o planejamento. O <b>mínimo de 1</b> garante que nenhum golpe seja inútil.</p>
<h4>Elementos</h4>
<p>Cada habilidade tem um elemento; cada lutador tem fraquezas e resistências. Descobrir que o gato de esgoto tem medo de água vira estratégia.</p>
<table class="tab"><thead><tr><th>Ataque ↓ / Alvo →</th><th>Gato de rua</th><th>Gato de esgoto</th><th>Pombo</th><th>Gata das sombras</th></tr></thead><tbody>
<tr><td>Normal</td><td>×1</td><td>×1</td><td>×1</td><td>×1</td></tr>
<tr><td>Água</td><td>×1</td><td>×2</td><td>×1</td><td>×1</td></tr>
<tr><td>Latido (som)</td><td>×1</td><td>×1</td><td>×2</td><td>×0,5</td></tr>
<tr><td>Luz</td><td>×1</td><td>×1</td><td>×1</td><td>×2</td></tr>
</tbody></table>
<h4>Testar a fórmula</h4>
<p>Fórmula com sorteio também se testa: use <code>Random(semente)</code> (Aula 20) e confira que, em 10.000 golpes, a média fica perto da base e o crítico aparece na proporção certa. É estatística aplicada a jogo.</p>
<p class="nota">Mostre o número de dano subindo do alvo, maior e amarelo no crítico, e escreva "Fraqueza!" no elemento certo. O jogador aprende as regras pelos números.</p>
""",
passos=[
"Acrescente energia, sorte, fraquezas e resistências ao <code>Lutador</code>.",
"FAÇA: complete <code>calcularDano</code> com a fórmula da aula.",
"Crie a tabela de elementos e aplique fraqueza e resistência.",
"FAÇA: escreva o teste estatístico: média perto da base e taxa de crítico perto do esperado.",
"Mostre o número de dano subindo do alvo, com o destaque de crítico e de fraqueza.",
"Monte numa planilha os atributos de 3 heróis e 4 inimigos e confira quantos golpes cada um aguenta.",
],
arquivos=[("lib/batalha/formulas.dart", r"""import 'dart:math';

import 'batalha.dart';

enum Elemento { normal, agua, som, luz }

class Resultado {
  Resultado(this.dano, {this.critico = false, this.fraqueza = false, this.resistiu = false});
  final int dano;
  final bool critico, fraqueza, resistiu;
}

Resultado calcularDano(Lutador a, Lutador alvo, {double poder = 1.0, Elemento elemento = Elemento.normal,
    required Random rnd}) {
  // FAÇA: base, variação, crítico (5% + sorte/4 %), elemento (alvo.fraquezas / alvo.resistencias),
  //       defesa pela metade se alvo.defendendo, mínimo 1
  return Resultado(1);
}
"""), ("test/formulas_test.dart", r"""import 'dart:math';

import 'package:flutter_test/flutter_test.dart';
import 'package:lenda_do_caramelo/batalha/batalha.dart';
import 'package:lenda_do_caramelo/batalha/formulas.dart';

void main() {
  test('média perto da base e crítico na taxa certa', () {
    final rnd = Random(42);
    final a = Lutador('caramelo', vidaMax: 100, ataque: 20, defesa: 8, velocidade: 10)..sorte = 20;
    final alvo = Lutador('gato', vidaMax: 100, ataque: 10, defesa: 10, velocidade: 8);
    var soma = 0, criticos = 0;
    const n = 10000;
    for (var i = 0; i < n; i++) {
      final r = calcularDano(a, alvo, rnd: rnd);
      if (r.critico) criticos++; else soma += r.dano;
    }
    // FAÇA: base = 20 × 1 − 10 ÷ 2 = 15; média dos não críticos entre 14,5 e 15,5
    // FAÇA: taxa de crítico esperada = 5% + 20/4 % = 10%, entre 9% e 11%
  });
}
""")],
gabarito=[("calcularDano", r"""Resultado calcularDano(Lutador a, Lutador alvo, {double poder = 1.0, Elemento elemento = Elemento.normal,
    required Random rnd}) {
  var dano = a.ataque * poder - alvo.defesa / 2;
  dano *= 0.9 + rnd.nextDouble() * 0.2;
  final critico = rnd.nextDouble() < (5 + a.sorte / 4) / 100;
  if (critico) dano *= 2;
  final fraqueza = alvo.fraquezas.contains(elemento);
  final resistiu = alvo.resistencias.contains(elemento);
  if (fraqueza) dano *= 2;
  if (resistiu) dano *= 0.5;
  if (alvo.defendendo) dano *= 0.5;
  return Resultado(max(1, dano.round()), critico: critico, fraqueza: fraqueza, resistiu: resistiu);
}"""), ("teste (expects)", r"""    final media = soma / (n - criticos);
    expect(media, inInclusiveRange(14.5, 15.5));
    expect(criticos / n, inInclusiveRange(0.09, 0.11));""")],
pronto=["A fórmula de dano segue a aula, com variação, crítico, elemento e defesa", "Fraquezas e resistências aparecem nos números", "O teste estatístico passa com semente fixa", "A planilha mostra quantos golpes cada lutador aguenta"],
quiz=[
("Ataque 20, poder 1, defesa do alvo 10. Qual a base do dano?", ["10", "15", "20"], 1,
 "20 × 1 − 10 ÷ 2 = 15."),
("Para que serve a variação de ±10%?", ["Deixar o combate menos robótico sem bagunçar o planejamento", "Deixar o jogo mais difícil", "Economizar memória"], 0,
 "Pequenas variações dão vida aos números sem tirar o controle do jogador."),
("Como testar uma fórmula que tem sorteio?", ["Não dá para testar", "Com semente fixa e muitos casos, conferindo média e proporções", "Jogando várias vezes"], 1,
 "Com Random(semente), o teste é repetível e estatístico."),
]
)

aula(
id=52, parte=12, titulo="Habilidades, itens e estados",
resumo="Habilidades com custo de energia e tipos de alvo, itens consumíveis, e estados que duram turnos: veneno, sono, força e escudo, tudo definido como dados.",
usa=["Aulas 19, 50 e 51"],
teoria=r"""
<p>Habilidades e itens são o que dá escolhas interessantes a cada turno. Como os golpes da luta (Aula 31), eles são <b>dados</b>: uma lista em JSON ou em Dart que o jogo lê. Uma habilidade nova é uma linha, não uma classe.</p>
<h4>A ficha de uma habilidade</h4>
<table class="tab"><thead><tr><th>Campo</th><th>Exemplo: Latido Trovão</th><th>Exemplo: Lambida Cura</th></tr></thead><tbody>
<tr><td>Custo</td><td>6 PE</td><td>4 PE</td></tr>
<tr><td>Alvo</td><td>todos os inimigos</td><td>um aliado</td></tr>
<tr><td>Efeito</td><td>dano, poder 0,8, elemento som</td><td>cura 30% da vida máxima</td></tr>
<tr><td>Estado</td><td>40% de chance de atordoar 1 turno</td><td>nenhum</td></tr>
</tbody></table>
<h4>Tipos de alvo</h4>
<p>Um inimigo, todos os inimigos, um aliado, todos os aliados, o próprio lutador. O tipo de alvo decide o que o menu pede ao jogador depois da habilidade: escolher um inimigo, escolher um aliado ou nada.</p>
<h4>Estados</h4>
<table class="tab"><thead><tr><th>Estado</th><th>Efeito</th><th>Duração</th></tr></thead><tbody>
<tr><td>Veneno</td><td>Perde 8% da vida máxima no começo do turno</td><td>4 turnos</td></tr>
<tr><td>Sono</td><td>Perde a vez; acorda se apanhar</td><td>até 3 turnos</td></tr>
<tr><td>Força</td><td>Ataque × 1,5</td><td>3 turnos</td></tr>
<tr><td>Escudo</td><td>Defesa × 1,5</td><td>3 turnos</td></tr>
<tr><td>Atordoado</td><td>Perde a próxima vez</td><td>1 turno</td></tr>
</tbody></table>
<p>Cada estado guarda os turnos restantes e tem três momentos: <b>ao entrar</b>, <b>no começo do turno</b> de quem o tem (veneno tira vida, sono pula a vez) e <b>ao sair</b>. Ícones pequenos ao lado da barra de vida mostram os estados ativos.</p>
<h4>Itens</h4>
<p>Itens funcionam como habilidades sem custo de energia, mas gastam uma unidade do inventário (Aula 19): osso (cura 40 PV), petisco (recupera 15 PE), antídoto (tira veneno), apito (acorda todo o grupo).</p>
<p class="nota">Use o mesmo sistema de efeitos para habilidades, itens e inimigos: dano, cura, aplicar estado, remover estado. Com quatro tipos de efeito combinados, cabem dezenas de habilidades.</p>
""",
passos=[
"Crie <code>lib/batalha/habilidades.dart</code> com a ficha de habilidade e de estado.",
"Escreva 4 habilidades por herói e 4 itens como dados.",
"FAÇA: complete a ação <code>UsarHabilidade</code> com custo, tipo de alvo, efeitos e chance de estado.",
"FAÇA: complete o começo de turno com os estados (veneno, sono, atordoado) e a contagem de duração.",
"Mostre os ícones dos estados ao lado das barras de vida.",
"Monte o submenu de habilidades (com custo e cinza quando falta energia) e o de itens.",
],
arquivos=[("lib/batalha/habilidades.dart", r"""import 'formulas.dart';

enum Alvo { umInimigo, todosInimigos, umAliado, todosAliados, proprio }
enum TipoEstado { veneno, sono, forca, escudo, atordoado }

class Estado {
  Estado(this.tipo, this.turnos);
  final TipoEstado tipo;
  int turnos;
}

class Habilidade {
  const Habilidade(this.nome, {required this.custo, required this.alvo, this.poder = 0,
      this.cura = 0, this.elemento = Elemento.normal, this.estado, this.chanceEstado = 0, this.turnosEstado = 0});
  final String nome;
  final int custo;
  final Alvo alvo;
  final double poder;        // > 0 causa dano
  final double cura;         // fração da vida máxima
  final Elemento elemento;
  final TipoEstado? estado;
  final double chanceEstado;
  final int turnosEstado;
}

const habilidadesCaramelo = [
  Habilidade('Latido Trovão', custo: 6, alvo: Alvo.todosInimigos, poder: 0.8, elemento: Elemento.som,
      estado: TipoEstado.atordoado, chanceEstado: 0.4, turnosEstado: 1),
  Habilidade('Lambida Cura', custo: 4, alvo: Alvo.umAliado, cura: 0.3),
  // FAÇA: mais duas (uma de força em si mesmo e uma de água num inimigo)
];

/// Começo do turno de [l]: aplica veneno, decide se perde a vez, desconta duração.
/// Devolve true se o lutador perde a vez.
bool comecoDoTurno(dynamic l) {
  // FAÇA
  return false;
}
""")],
gabarito=[("comecoDoTurno e UsarHabilidade", r"""bool comecoDoTurno(Lutador l) {
  var perdeVez = false;
  for (final e in [...l.estados]) {
    switch (e.tipo) {
      case TipoEstado.veneno:
        l.vida = (l.vida - (l.vidaMax * 0.08).ceil()).clamp(0, l.vidaMax);
      case TipoEstado.sono:
      case TipoEstado.atordoado:
        perdeVez = true;
      case TipoEstado.forca:
      case TipoEstado.escudo:
        break;   // agem na fórmula de dano
    }
    e.turnos--;
    if (e.turnos <= 0) l.estados.remove(e);
  }
  return perdeVez || !l.vivo;
}

class UsarHabilidade extends Acao {
  UsarHabilidade(super.autor, super.alvos, this.h, this.rnd);
  final Habilidade h;
  final Random rnd;

  @override
  Future<void> executar(Batalha b) async {
    autor.energia -= h.custo;
    for (final alvo in alvos.where((a) => a.vivo)) {
      if (h.poder > 0) {
        final r = calcularDano(autor, alvo, poder: h.poder, elemento: h.elemento, rnd: rnd);
        alvo.vida = (alvo.vida - r.dano).clamp(0, alvo.vidaMax);
        alvo.estados.removeWhere((e) => e.tipo == TipoEstado.sono);   // apanhou, acorda
        b.registro.add('${h.nome}: ${alvo.nome} perde ${r.dano}${r.fraqueza ? " (fraqueza!)" : ""}');
      }
      if (h.cura > 0) {
        final c = (alvo.vidaMax * h.cura).round();
        alvo.vida = (alvo.vida + c).clamp(0, alvo.vidaMax);
        b.registro.add('${alvo.nome} recupera $c');
      }
      if (h.estado != null && rnd.nextDouble() < h.chanceEstado) {
        alvo.estados.add(Estado(h.estado!, h.turnosEstado));
      }
    }
  }
}
// Na fórmula: ataque × 1,5 com força; defesa × 1,5 com escudo.""")],
pronto=["Habilidades gastam energia e pedem o alvo certo pelo tipo", "Veneno, sono, força, escudo e atordoado funcionam e acabam na hora certa", "Itens gastam o inventário e usam os mesmos efeitos", "O submenu mostra custo e deixa cinza o que não dá para usar"],
quiz=[
("Por que definir habilidades como dados?", ["Uma habilidade nova vira uma linha, não uma classe", "Para rodar mais rápido", "Porque o Flutter exige"], 0,
 "Com efeitos combináveis, dezenas de habilidades cabem em poucas linhas."),
("Quando o veneno tira vida?", ["Ao ser aplicado", "No começo do turno de quem está envenenado", "No fim da batalha"], 1,
 "Os estados agem no começo do turno de quem os tem."),
("O que o tipo de alvo decide no menu?", ["A cor do botão", "O que o jogador precisa escolher depois da habilidade", "O custo da habilidade"], 1,
 "Um inimigo pede escolher um inimigo; todos os inimigos não pede nada."),
]
)

aula(
id=53, parte=12, titulo="Inimigos com estratégia e encontros",
resumo="Inimigos decidindo por regras em ordem de prioridade, chefes com fases, encontros aleatórios por área e a fuga.",
usa=["Aulas 22, 38, 50 e 52"],
teoria=r"""
<p>Um inimigo que só ataca o herói mais próximo vira rotina na terceira batalha. Com poucas regras, ele passa a parecer que pensa.</p>
<h4>Regras em ordem de prioridade</h4>
<p>Cada inimigo tem uma lista de regras "se isso, faça aquilo". A cada turno, a primeira regra cuja condição vale é usada. Muitos RPGs famosos deixam o jogador montar listas assim para os próprios aliados.</p>
<table class="tab"><thead><tr><th>Prioridade</th><th>Se...</th><th>Então...</th></tr></thead><tbody>
<tr><td>1</td><td>minha vida &lt; 30% e tenho cura</td><td>me curar</td></tr>
<tr><td>2</td><td>algum herói está com vida &lt; 25%</td><td>atacar esse herói</td></tr>
<tr><td>3</td><td>nenhum herói está envenenado</td><td>Arranhão Venenoso no herói mais forte</td></tr>
<tr><td>4</td><td>sempre</td><td>atacar um herói sorteado</td></tr>
</tbody></table>
<p>Tipos diferentes têm listas diferentes: o pombo prefere atordoar, o gato grandão prefere bater forte, a gata das sombras põe o grupo para dormir.</p>
<h4>Chefes com fases</h4>
<p>Como no beat ’em up (Aula 38), o chefe muda com a vida: na fase 2 ganha regras novas e um ataque em área avisado com um turno de antecedência ("O Rei dos Gatos está se preparando..."). O aviso dá ao jogador a chance de defender ou curar antes.</p>
<h4>Encontros aleatórios</h4>
<p>No mapa, cada passo em área de mato tem uma pequena chance de encontro. Cada área tem uma <b>tabela de encontros</b> com pesos (Aula 22): grupos de inimigos possíveis e o nível deles. Com poucos passos desde a última batalha, a chance é menor; assim o jogador não luta duas vezes seguidas.</p>
<h4>Fugir</h4>
<p>A chance de fuga depende da diferença de velocidade entre os grupos e cresce a cada tentativa falhada. Contra chefes, não dá para fugir.</p>
<p class="nota">Os inimigos usam as mesmas ações da Aula 50. A IA só escolhe ação e alvo; quem executa é a mesma <code>Batalha</code>.</p>
""",
passos=[
"Crie <code>lib/batalha/ia_regras.dart</code>.",
"FAÇA: complete a avaliação das regras em ordem de prioridade.",
"Escreva listas de regras para 4 tipos de inimigo.",
"Crie um chefe com duas fases e um ataque em área avisado um turno antes.",
"FAÇA: complete os encontros aleatórios por passos e tabela de área.",
"Faça a fuga com chance crescente e bloqueada em chefes.",
],
arquivos=[("lib/batalha/ia_regras.dart", r"""import 'dart:math';

import 'batalha.dart';

class Regra {
  Regra(this.condicao, this.acao);
  final bool Function(Lutador eu, Batalha b) condicao;
  final Acao Function(Lutador eu, Batalha b, Random rnd) acao;
}

class IaRegras {
  IaRegras(this.regras, this.rnd);
  final List<Regra> regras;
  final Random rnd;

  Acao decidir(Lutador eu, Batalha b) {
    // FAÇA: a primeira regra cuja condição vale; a última deve ser "sempre"
    throw StateError('sem regra');
  }
}

/// Encontros: chance cresce com os passos desde a última batalha.
class Encontros {
  Encontros(this.tabela, this.rnd);
  final Map<List<String>, int> tabela;   // grupo de inimigos -> peso
  final Random rnd;
  int passos = 0;

  /// Chamado a cada passo no mato. Devolve um grupo ou null.
  List<String>? passo() {
    // FAÇA: passos++; sem chance nos primeiros 10 passos; depois 1% + 0,5% por passo (até 12%)
    //       sorteio com peso na tabela; zera passos quando houver encontro
    return null;
  }
}
""")],
gabarito=[("decidir e passo", r"""  Acao decidir(Lutador eu, Batalha b) {
    for (final r in regras) {
      if (r.condicao(eu, b)) return r.acao(eu, b, rnd);
    }
    throw StateError('A última regra deve ser sempre verdadeira');
  }

  List<String>? passo() {
    passos++;
    if (passos < 10) return null;
    final chance = min(0.12, 0.01 + 0.005 * (passos - 10));
    if (rnd.nextDouble() >= chance) return null;
    passos = 0;
    final total = tabela.values.reduce((a, b) => a + b);
    var r = rnd.nextInt(total);
    for (final e in tabela.entries) {
      if (r < e.value) return e.key;
      r -= e.value;
    }
    return tabela.keys.last;
  }"""), ("Regras do gato de rua", r"""final regrasGato = [
  Regra((eu, b) => eu.vida < eu.vidaMax * 0.3 && eu.energia >= 4,
      (eu, b, rnd) => UsarHabilidade(eu, [eu], lamberFerida, rnd)),
  Regra((eu, b) => b.herois.any((h) => h.vivo && h.vida < h.vidaMax * 0.25),
      (eu, b, rnd) => Atacar(eu, [b.herois.firstWhere((h) => h.vivo && h.vida < h.vidaMax * 0.25)])),
  Regra((eu, b) => true,
      (eu, b, rnd) {
        final vivos = b.herois.where((h) => h.vivo).toList();
        return Atacar(eu, [vivos[rnd.nextInt(vivos.length)]]);
      }),
];""")],
pronto=["Cada tipo de inimigo segue sua lista de regras e age de jeito diferente", "O chefe muda de fase e avisa o ataque em área um turno antes", "Os encontros aleatórios respeitam a tabela da área e não vêm em sequência", "A fuga tem chance crescente e não funciona contra chefes"],
quiz=[
("Como a IA por regras escolhe a ação?", ["Sorteia uma regra", "Usa a primeira regra, em ordem de prioridade, cuja condição vale", "Usa sempre a última"], 1,
 "A ordem das regras é a personalidade do inimigo."),
("Por que o chefe avisa o ataque em área um turno antes?", ["Para o jogador poder defender ou curar", "Para carregar a animação", "Por limitação da Flame"], 0,
 "O aviso transforma um golpe injusto num desafio de planejamento."),
("Por que os primeiros passos depois de uma batalha não têm encontro?", ["Para não lutar duas vezes seguidas", "Para economizar processamento", "Por causa do mapa"], 0,
 "Um intervalo mínimo deixa a exploração respirar."),
]
)

aula(
id=54, parte=12, titulo="Níveis, equipamentos e equilíbrio por simulação",
resumo="Experiência e curva de níveis, equipamentos que mudam atributos, loja e salvamento, e mil batalhas simuladas para equilibrar a dificuldade antes de alguém jogar.",
usa=["Aulas 12, 22, 43, 50 a 53"],
teoria=r"""
<p>A progressão é o motor de vontade do RPG: cada batalha deixa o grupo um pouco mais forte, e cada área nova exige isso.</p>
<h4>Experiência e níveis</h4>
<p>Cada inimigo dá experiência; o nível n pede, por exemplo, <code>10 × n²</code> no total. A curva quadrática faz os primeiros níveis virem rápido e os seguintes exigirem mais. A cada nível, os atributos crescem por uma tabela de cada herói: o caramelo ganha mais ataque, o Totó mais vida, a Mimi mais energia.</p>
<h4>Equipamentos</h4>
<table class="tab"><thead><tr><th>Lugar</th><th>Exemplo</th><th>Efeito</th></tr></thead><tbody>
<tr><td>Coleira</td><td>Coleira de couro</td><td>+3 defesa</td></tr>
<tr><td>Bandana</td><td>Bandana vermelha</td><td>+4 ataque</td></tr>
<tr><td>Amuleto</td><td>Sino da sorte</td><td>+10 sorte, resistência a sono</td></tr>
</tbody></table>
<p>O atributo final é <b>base do nível + equipamentos + estados</b>, calculado na hora. Na loja, mostre a diferença antes de comprar: "Ataque 24 → 28".</p>
<h4>Equilíbrio por simulação</h4>
<p>Como a <code>Batalha</code> é pura (Aula 50), dá para rodar <b>mil batalhas automáticas</b> em segundos: heróis controlados por uma IA simples contra cada grupo de inimigos, no nível em que o jogador deve estar naquela área. O resultado é uma tabela:</p>
<table class="tab"><thead><tr><th>Área</th><th>Nível esperado</th><th>Vitórias</th><th>Turnos em média</th><th>Vida que sobra</th></tr></thead><tbody>
<tr><td>Praça</td><td>3</td><td>98%</td><td>4,1</td><td>72%</td></tr>
<tr><td>Esgoto</td><td>7</td><td>91%</td><td>6,3</td><td>48%</td></tr>
<tr><td>Chefe do esgoto</td><td>9</td><td>63%</td><td>14,8</td><td>21%</td></tr>
</tbody></table>
<p class="nota">Valores de exemplo, só para mostrar o formato. A meta é a turma decidir: batalhas comuns acima de 90%, chefes entre 50% e 70%. Ajuste atributos e repita a simulação até chegar lá. É como os estúdios equilibram RPGs antes de chamar jogadores.</p>
<h4>Salvar</h4>
<p>Grupo (nível, experiência, vida, energia, equipamentos), inventário, dinheiro, posição no mapa e missões: tudo no JSON da Aula 43, com espaços de save.</p>
""",
passos=[
"FAÇA: complete a experiência e a subida de nível com a tabela de crescimento de cada herói.",
"Crie os equipamentos e o cálculo do atributo final (base + equipamentos + estados).",
"Monte a loja em Flutter mostrando a diferença de atributo antes de comprar.",
"FAÇA: escreva o simulador: N batalhas automáticas devolvendo vitórias, turnos médios e vida que sobra.",
"Rode a simulação para cada área e chefe e ajuste os atributos até chegar às metas da turma.",
"Salve o jogo completo e faça uma pessoa jogar a primeira área do zero.",
],
arquivos=[("lib/progresso/simulador.dart", r"""import 'dart:math';

import '../batalha/batalha.dart';

class Relatorio {
  Relatorio(this.vitorias, this.turnosMedios, this.vidaQueSobra);
  final double vitorias, turnosMedios, vidaQueSobra;
  @override
  String toString() =>
      'vitórias ${(vitorias * 100).toStringAsFixed(0)}% · turnos ${turnosMedios.toStringAsFixed(1)} · '
      'vida ${(vidaQueSobra * 100).toStringAsFixed(0)}%';
}

/// Roda [n] batalhas sem tela. [criar] monta heróis e inimigos novos a cada batalha.
Future<Relatorio> simular(int n, Batalha Function(Random rnd) criar, Acao Function(Lutador, Batalha, Random) iaHeroi,
    Acao Function(Lutador, Batalha, Random) iaInimigo, {int semente = 1}) async {
  final rnd = Random(semente);
  var vitorias = 0, turnos = 0;
  var vida = 0.0;
  for (var i = 0; i < n; i++) {
    final b = criar(rnd)..comecar();
    var t = 0;
    // FAÇA: enquanto a fase não for vitória/derrota (e t < 200): escolha a ação do atual
    //       (herói ou inimigo) e await b.executar(acao); t++
    // FAÇA: some vitórias, turnos e a fração de vida que sobrou nos heróis
  }
  return Relatorio(vitorias / n, turnos / n, vida / n);
}
""")],
gabarito=[("simular (laço) e nível", r"""    while (b.fase != Fase.vitoria && b.fase != Fase.derrota && t < 200) {
      final eu = b.atual;
      final acao = eu.heroi ? iaHeroi(eu, b, rnd) : iaInimigo(eu, b, rnd);
      await b.executar(acao);
      t++;
    }
    if (b.fase == Fase.vitoria) vitorias++;
    turnos += t;
    final total = b.herois.fold<int>(0, (s, h) => s + h.vidaMax);
    final resto = b.herois.fold<int>(0, (s, h) => s + h.vida);
    vida += resto / total;

// Experiência e nível
int expParaNivel(int n) => 10 * n * n;

void ganharExp(Heroi h, int exp) {
  h.exp += exp;
  while (h.exp >= expParaNivel(h.nivel + 1)) {
    h.nivel++;
    final c = h.crescimento;            // ex.: caramelo: vida +8, ataque +3, defesa +2, velocidade +1
    h.vidaMax += c.vida; h.ataque += c.ataque; h.defesa += c.defesa; h.velocidade += c.velocidade;
    h.vida = h.vidaMax;                 // subir de nível cura
  }
}
// Rodar no teste: print(await simular(1000, criarEsgotoNivel7, iaHeroiSimples, iaRegrasDoTipo));""")],
pronto=["Experiência e níveis seguem a curva e cada herói cresce do seu jeito", "Equipamentos mudam os atributos e a loja mostra a diferença", "O simulador roda mil batalhas e gera a tabela por área", "As áreas e chefes atingem as metas de vitória definidas pela turma", "O jogo salva e carrega o grupo, o inventário e a posição"],
quiz=[
("Por que usar uma curva quadrática de experiência?", ["Primeiros níveis rápidos e os seguintes cada vez mais exigentes", "Para gastar menos memória", "Porque é obrigatório"], 0,
 "10 × n² cresce devagar no começo e rápido depois."),
("O que permite simular mil batalhas em segundos?", ["A lógica da batalha ser pura, sem depender da tela", "Um celular rápido", "O passo fixo"], 0,
 "Sem desenhar nada, cada batalha é só contas."),
("Uma meta razoável de vitórias contra um chefe é...", ["100%", "Entre 50% e 70% no nível esperado", "10%"], 1,
 "Chefe deve exigir estratégia, sem ser impossível."),
]
)
