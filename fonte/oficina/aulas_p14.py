from aulas_p1p2 import aula

# ---------------------------------------------------------------- PARTE 14 · FAZENDINHA
aula(
id=60, parte=14, titulo="O Sítio do Caramelo: relógio, dias e estações",
resumo="O tempo como o coração do jogo: um relógio que anda, dias com começo e fim, energia, estações de 28 dias, dormir para salvar e eventos que avisam quem precisa saber.",
usa=["Aulas 6, 15 e 16"],
teoria=r"""
<p>O décimo jogo, <b>O Sítio do Caramelo</b>, é uma fazendinha no estilo Stardew Valley: o caramelo herda um sítio abandonado, planta, cria, vende na feira e faz amizade com os vizinhos. Não há vilão; o desafio é o <b>tempo</b>. Tudo gira em torno do relógio: plantas crescem por dia, lojas abrem em certos horários, vizinhos andam por agenda.</p>
<h4>O relógio do jogo</h4>
<table class="tab"><thead><tr><th>Unidade</th><th>Valor</th></tr></thead><tbody>
<tr><td>Passo do relógio</td><td>10 minutos do jogo a cada 7 segundos reais</td></tr>
<tr><td>Dia</td><td>das 6h às 2h (cerca de 14 minutos reais)</td></tr>
<tr><td>Estação</td><td>28 dias: primavera, verão, outono, inverno</td></tr>
<tr><td>Ano</td><td>4 estações</td></tr>
</tbody></table>
<p>O relógio anda em passos de 10 minutos, não contínuo: é mais fácil de ler na tela e de usar nas regras ("a loja abre às 9h00"). O relógio <b>para</b> em menus, diálogos e na pausa.</p>
<h4>Energia e o fim do dia</h4>
<ul>
<li>Usar ferramentas gasta <b>energia</b> (enxada 2, regador 2, machado 4). Sem energia, o caramelo fica lento.</li>
<li><b>Dormir</b> encerra o dia: as plantas crescem, a caixa de envio é vendida, a energia volta e o jogo <b>salva</b>.</li>
<li>Às 2h o caramelo desmaia onde estiver, acorda em casa e perde parte dos ossos dourados. Isso ensina a voltar cedo.</li>
</ul>
<h4>Quem precisa saber que o dia virou?</h4>
<p>Plantas, máquinas, loja, vizinhos, clima: muita coisa reage à virada. Em vez do relógio chamar cada um, ele publica <b>eventos</b> (Aula 6 com flame_bloc, ou um <code>Stream</code>): <code>NovaHora</code>, <code>NovoDia</code>, <code>NovaEstacao</code>. Cada sistema escuta só o que lhe interessa. Um sistema novo (pescaria, por exemplo) só precisa escutar, sem mexer no relógio.</p>
<h4>Clima</h4>
<p>No começo de cada dia, sorteia-se o clima com a semente do save: sol, chuva (rega tudo sozinha), tempestade ou neve no inverno. A TV da casa mostra a previsão do dia seguinte, para o jogador planejar.</p>
<p class="nota">A luz da Aula 24 dá vida ao relógio: a cor do ambiente muda do amanhecer laranja ao meio-dia claro e à noite azul, e as tochas acendem sozinhas às 18h.</p>
""",
passos=[
"Crie o projeto <code>sitio_do_caramelo</code> com a base da Parte 2 (flame_bloc e telas Flutter).",
"Crie <code>lib/tempo/relogio.dart</code> com hora, dia, estação e ano.",
"FAÇA: complete o avanço em passos de 10 minutos e os eventos de nova hora, novo dia e nova estação.",
"FAÇA: complete o dormir: avança para o próximo dia às 6h, recupera energia e salva.",
"Mostre o relógio no canto (\"Ter 12 · Primavera · 9:40\") e pare o tempo nos menus.",
"Use a hora para mudar a luz do ambiente e acender as tochas às 18h.",
],
arquivos=[("lib/tempo/relogio.dart", r"""import 'dart:async';

enum Estacao { primavera, verao, outono, inverno }

sealed class EventoTempo {}
class NovaHora extends EventoTempo { NovaHora(this.minutos); final int minutos; }
class NovoDia extends EventoTempo { NovoDia(this.dia, this.estacao); final int dia; final Estacao estacao; }
class NovaEstacao extends EventoTempo { NovaEstacao(this.estacao); final Estacao estacao; }

class Relogio {
  static const segundosPorPasso = 7.0;
  int minutos = 6 * 60;             // minutos desde a meia-noite (pode passar de 24h até 26h = 2h)
  int dia = 1;                      // 1 a 28
  Estacao estacao = Estacao.primavera;
  int ano = 1;
  bool pausado = false;
  double _acumulado = 0;

  final _eventos = StreamController<EventoTempo>.broadcast();
  Stream<EventoTempo> get eventos => _eventos.stream;

  /// Chamado pelo update do jogo.
  void avancar(double dt) {
    // FAÇA: se não pausado, acumula dt; a cada 7 s soma 10 minutos e publica NovaHora;
    //       às 26h00 (2h da manhã) chama desmaiar()
  }

  /// Vai para o próximo dia às 6h; publica NovoDia e, se virou a estação, NovaEstacao.
  void proximoDia() {
    // FAÇA
  }

  void desmaiar() => proximoDia();     // a perda de ossos fica com quem escuta NovoDia

  String get texto {
    const dias = ['Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sáb', 'Dom'];
    final h = (minutos ~/ 60) % 24, m = minutos % 60;
    return '${dias[(dia - 1) % 7]} $dia · ${estacao.name} · $h:${m.toString().padLeft(2, '0')}';
  }
}
""")],
gabarito=[("avancar e proximoDia", r"""  void avancar(double dt) {
    if (pausado) return;
    _acumulado += dt;
    while (_acumulado >= segundosPorPasso) {
      _acumulado -= segundosPorPasso;
      minutos += 10;
      _eventos.add(NovaHora(minutos));
      if (minutos >= 26 * 60) {
        desmaiar();
        return;
      }
    }
  }

  void proximoDia() {
    minutos = 6 * 60;
    _acumulado = 0;
    dia++;
    if (dia > 28) {
      dia = 1;
      final proxima = (estacao.index + 1) % 4;
      if (proxima == 0) ano++;
      estacao = Estacao.values[proxima];
      _eventos.add(NovaEstacao(estacao));
    }
    _eventos.add(NovoDia(dia, estacao));
  }
// Na cama: relogio.proximoDia(); caramelo.energia = caramelo.energiaMax; await salvar();""")],
pronto=["O relógio anda em passos de 10 minutos e para em menus", "Dormir vira o dia, recupera a energia e salva", "Às 2h o caramelo desmaia e acorda em casa no dia seguinte", "Plantas, loja e luz reagem aos eventos sem o relógio conhecê-los"],
quiz=[
("Por que o relógio publica eventos em vez de chamar cada sistema?", ["Para cada sistema escutar só o que precisa e novos sistemas entrarem sem mexer no relógio", "Porque é mais rápido", "Porque o Flutter obriga"], 0,
 "O relógio não precisa conhecer plantas, loja ou vizinhos."),
("O que acontece ao dormir?", ["Nada", "O dia vira, as plantas crescem, a caixa de envio é vendida, a energia volta e o jogo salva", "O jogo termina"], 1,
 "Dormir é o ponto natural de virada e de salvamento."),
("Por que o relógio anda em passos de 10 minutos?", ["É mais fácil de ler e de usar nas regras de horário", "Para economizar bateria", "Porque minutos não existem no Dart"], 0,
 "\"A loja abre às 9h00\" fica simples com passos fixos."),
]
)

aula(
id=61, parte=14, titulo="A horta: lavrar, plantar, regar e colher",
resumo="O solo como uma grade de estados, ferramentas que miram o bloco à frente, plantas com estágios por dia, rega, estações e colheita.",
usa=["Aulas 4, 28 e 60"],
teoria=r"""
<p>A horta é uma <b>grade</b> sobre o mapa do Ateliê de Mapas (Aula 28): alguns blocos da camada de chão são marcados como "cultivável". Cada bloco cultivável guarda um pequeno estado.</p>
<h4>O ciclo de um bloco</h4>
<table class="tab"><thead><tr><th>Estado</th><th>Como chega</th><th>Na virada do dia</th></tr></thead><tbody>
<tr><td>Grama</td><td>começo</td><td>nada</td></tr>
<tr><td>Lavrado</td><td>enxada</td><td>sem semente, 20% de chance de voltar a grama</td></tr>
<tr><td>Plantado</td><td>semente no lavrado</td><td>só cresce se foi regado</td></tr>
<tr><td>Regado</td><td>regador ou chuva</td><td>a água seca; precisa regar de novo</td></tr>
<tr><td>Pronto</td><td>último estágio</td><td>espera a colheita</td></tr>
</tbody></table>
<h4>Plantas como dados</h4>
<p>Cada cultura é uma ficha: estações em que cresce, dias de cada estágio e se rebrota. Cenoura: primavera, estágios <code>[1, 1, 2]</code>, 4 dias no total. Tomate: verão, <code>[2, 2, 2, 2]</code> e rebrota a cada 3 dias. Na virada de estação, plantas fora da estação morrem: o jogador precisa planejar.</p>
<h4>Mirar o bloco certo</h4>
<p>A ferramenta age no bloco <b>à frente</b> do caramelo, calculado pela posição dele e pela direção em que olha. Um quadradinho translúcido marca o bloco alvo, para o jogador nunca errar. No celular, tocar num bloco perto também serve.</p>
<pre data-lang="dart">Point&lt;int&gt; blocoAlvo(Vector2 pos, Vector2 olhar) =&gt;
    Point(((pos.x + olhar.x * 48) / 48).floor(), ((pos.y + olhar.y * 48) / 48).floor());</pre>
<h4>Guardar só o que importa</h4>
<p>A horta não é feita de componentes Flame pesados: é um <code>Map&lt;Point&lt;int&gt;, Bloco&gt;</code> com os blocos que não são grama. Um único componente desenha todos os blocos da horta. Isso deixa o save pequeno e a horta pode ter centenas de plantas.</p>
<p class="nota">Pequenas animações fazem a horta parecer viva: terra voando ao lavrar, gotas ao regar, a planta "pulando" ao mudar de estágio e o legume subindo em arco até o inventário na colheita.</p>
""",
passos=[
"No Ateliê de Mapas, marque com uma propriedade <code>cultivavel</code> os blocos da área da horta.",
"Crie <code>lib/horta/cultura.dart</code> com as fichas de cenoura, batata, tomate e abóbora.",
"FAÇA: complete a ação da enxada, da semente, do regador e da colheita no bloco alvo.",
"FAÇA: complete a virada do dia da horta (crescer se regado, secar, voltar a grama, morrer fora da estação).",
"Desenhe a horta num único componente e marque o bloco alvo com um quadrado translúcido.",
"Faça a chuva regar todos os blocos no começo do dia.",
],
arquivos=[("lib/horta/horta.dart", r"""import 'dart:math';

import '../tempo/relogio.dart';
import 'cultura.dart';

class Bloco {
  bool regado = false;
  Cultura? cultura;
  int diasNoEstagio = 0;
  int estagio = 0;
  bool get pronto => cultura != null && estagio >= cultura!.estagios.length;
}

class Horta {
  Horta(this.cultivaveis, this.rnd);
  final Set<Point<int>> cultivaveis;
  final Random rnd;
  final blocos = <Point<int>, Bloco>{};       // ausente = grama

  bool lavrar(Point<int> p) {
    // FAÇA: só em cultivável e ainda grama
    return false;
  }

  bool plantar(Point<int> p, Cultura c, Estacao agora) {
    // FAÇA: bloco lavrado e vazio, e a cultura cresce nesta estação
    return false;
  }

  void regar(Point<int> p) => blocos[p]?.regado = true;

  /// Devolve a cultura colhida (ou null). Se rebrota, volta ao penúltimo estágio.
  Cultura? colher(Point<int> p) {
    // FAÇA
    return null;
  }

  void novoDia(Estacao estacao, {required bool chuva}) {
    // FAÇA: para cada bloco: morre fora da estação; se regado e não pronto, avança dias e estágio;
    //       seca a água; lavrado vazio volta a grama com 20% de chance; chuva rega tudo no fim
  }
}
""")],
gabarito=[("Horta (ações e novo dia)", r"""  bool lavrar(Point<int> p) {
    if (!cultivaveis.contains(p) || blocos.containsKey(p)) return false;
    blocos[p] = Bloco();
    return true;
  }

  bool plantar(Point<int> p, Cultura c, Estacao agora) {
    final b = blocos[p];
    if (b == null || b.cultura != null || !c.estacoes.contains(agora)) return false;
    b.cultura = c;
    return true;
  }

  Cultura? colher(Point<int> p) {
    final b = blocos[p];
    if (b == null || !b.pronto) return null;
    final c = b.cultura!;
    if (c.rebrota) {
      b.estagio = c.estagios.length - 1;
      b.diasNoEstagio = c.estagios.last - c.diasParaRebrotar;
    } else {
      b.cultura = null;
      b.estagio = 0;
      b.diasNoEstagio = 0;
    }
    return c;
  }

  void novoDia(Estacao estacao, {required bool chuva}) {
    final remover = <Point<int>>[];
    blocos.forEach((p, b) {
      final c = b.cultura;
      if (c != null && !c.estacoes.contains(estacao)) {
        b.cultura = null;                       // morreu na troca de estação
        b.estagio = 0;
      } else if (c != null && b.regado && !b.pronto) {
        b.diasNoEstagio++;
        if (b.diasNoEstagio >= c.estagios[b.estagio]) {
          b.estagio++;
          b.diasNoEstagio = 0;
        }
      }
      b.regado = false;
      if (b.cultura == null && rnd.nextDouble() < 0.2) remover.add(p);
    });
    remover.forEach(blocos.remove);
    if (chuva) {
      for (final b in blocos.values) {
        b.regado = true;
      }
    }
  }""")],
pronto=["Lavrar, plantar, regar e colher funcionam no bloco à frente, marcado na tela", "Plantas só crescem nos dias em que foram regadas", "Tomate rebrota; plantas fora da estação morrem na troca", "A chuva rega a horta e a horta inteira é desenhada por um só componente"],
quiz=[
("Por que guardar a horta como um mapa de blocos, e não um componente por planta?", ["Save pequeno e centenas de plantas sem pesar o jogo", "Porque componentes não desenham plantas", "Para não usar o Tiled"], 0,
 "Só os blocos diferentes de grama existem, e um componente desenha todos."),
("Uma planta não regada, na virada do dia...", ["Cresce igual", "Não avança de estágio", "Morre na hora"], 1,
 "Só cresce quem foi regado naquele dia."),
("Como a ferramenta sabe em que bloco agir?", ["Pelo bloco à frente, calculado pela posição e pela direção do caramelo", "Sorteando", "Sempre no bloco embaixo da casa"], 0,
 "Posição mais um bloco na direção do olhar, marcado na tela."),
]
)

aula(
id=62, parte=14, titulo="Inventário, barra rápida e baús",
resumo="Itens como dados, pilhas, uma barra rápida para as ferramentas, o inventário em grade com arrastar em widgets Flutter e baús que guardam o excedente.",
usa=["Aulas 7, 55 e 61"],
teoria=r"""
<p>Numa fazendinha o jogador está sempre com as mãos cheias: sementes, ferramentas, colheita, madeira. O inventário é uma das telas mais usadas e precisa ser rápido.</p>
<h4>Item e pilha</h4>
<ul>
<li><b>Item</b> é a ficha: id, nome, ícone (do Ateliê), preço base, tamanho máximo da pilha (ferramentas 1, sementes e colheita 99) e categoria.</li>
<li><b>Pilha</b> é um item com quantidade e, para colheita, uma qualidade (normal, prata, ouro).</li>
<li>Duas pilhas só se juntam se o item <b>e</b> a qualidade forem iguais.</li>
</ul>
<h4>Os espaços</h4>
<p>O inventário é uma lista fixa de 36 espaços (cada um vazio ou com uma pilha). Os 12 primeiros são a <b>barra rápida</b> no rodapé da tela: teclas 1 a 9, 0, - e = no teclado, ou tocar no celular. O item selecionado na barra é o que o caramelo usa.</p>
<h4>Adicionar um item</h4>
<ol>
<li>procura pilhas do mesmo item e qualidade com espaço e completa;</li>
<li>o que sobrar vai para o primeiro espaço vazio;</li>
<li>se não couber, o resto cai no chão como item coletável e aparece o aviso "Inventário cheio".</li>
</ol>
<h4>A tela em Flutter</h4>
<p>Como as cartas da Parte 13, o inventário é um <b>overlay de widgets</b> sobre o jogo: uma grade de espaços com <code>Draggable</code>/<code>DragTarget</code>. Soltar sobre outra pilha igual junta; sobre outra diferente, troca. Segurar Shift (ou tocar duas vezes) divide a pilha ao meio. O baú usa os mesmos widgets, com duas grades lado a lado.</p>
<p class="nota">A lógica do inventário é Dart puro e testável (Aula 8): adicionar 150 sementes numa mochila com 70 já guardadas tem resultado certo, e um teste garante.</p>
""",
passos=[
"Crie <code>lib/itens/item.dart</code> com as fichas de ferramentas, sementes e colheitas.",
"FAÇA: complete o <code>adicionar</code> com completar pilhas, espaços vazios e sobra.",
"FAÇA: complete <code>mover</code> entre espaços (juntar, trocar) e <code>dividir</code>.",
"Mostre a barra rápida no rodapé e selecione com teclas e toques.",
"Faça a tela de inventário como overlay com arrastar, e os baús com duas grades.",
"Escreva 3 testes de inventário: completar pilhas, sobra quando cheio e não juntar qualidades diferentes.",
],
arquivos=[("lib/itens/inventario.dart", r"""import 'item.dart';

class Pilha {
  Pilha(this.item, this.qtd, {this.qualidade = 0});
  final Item item;
  int qtd;
  final int qualidade;           // 0 normal, 1 prata, 2 ouro
  bool combina(Pilha o) => o.item.id == item.id && o.qualidade == qualidade;
}

class Inventario {
  Inventario([int tamanho = 36]) : espacos = List<Pilha?>.filled(tamanho, null);
  final List<Pilha?> espacos;
  int selecionado = 0;            // índice na barra rápida (0 a 11)

  /// Devolve quanto NÃO coube (0 = coube tudo).
  int adicionar(Pilha nova) {
    // FAÇA
    return nova.qtd;
  }

  /// Move o espaço [de] para [para]: junta se combinam, senão troca.
  void mover(int de, int para) {
    // FAÇA
  }

  void dividir(int i) {
    // FAÇA: metade (arredondada para baixo) vai para o primeiro espaço vazio
  }
}
""")],
gabarito=[("adicionar, mover e dividir", r"""  int adicionar(Pilha nova) {
    var resto = nova.qtd;
    for (final p in espacos) {
      if (resto == 0) break;
      if (p != null && p.combina(nova) && p.qtd < p.item.pilhaMax) {
        final cabe = (p.item.pilhaMax - p.qtd).clamp(0, resto);
        p.qtd += cabe;
        resto -= cabe;
      }
    }
    for (var i = 0; i < espacos.length && resto > 0; i++) {
      if (espacos[i] == null) {
        final q = resto.clamp(0, nova.item.pilhaMax);
        espacos[i] = Pilha(nova.item, q, qualidade: nova.qualidade);
        resto -= q;
      }
    }
    return resto;
  }

  void mover(int de, int para) {
    final a = espacos[de], b = espacos[para];
    if (a == null || de == para) return;
    if (b != null && b.combina(a)) {
      final cabe = (b.item.pilhaMax - b.qtd).clamp(0, a.qtd);
      b.qtd += cabe;
      a.qtd -= cabe;
      if (a.qtd == 0) espacos[de] = null;
    } else {
      espacos[de] = b;
      espacos[para] = a;
    }
  }

  void dividir(int i) {
    final p = espacos[i];
    if (p == null || p.qtd < 2) return;
    final vazio = espacos.indexOf(null);
    if (vazio < 0) return;
    final metade = p.qtd ~/ 2;
    p.qtd -= metade;
    espacos[vazio] = Pilha(p.item, metade, qualidade: p.qualidade);
  }""")],
pronto=["Itens são fichas e pilhas respeitam o máximo e a qualidade", "Adicionar completa pilhas, ocupa espaços vazios e devolve a sobra", "A barra rápida escolhe a ferramenta por tecla ou toque", "Arrastar junta ou troca pilhas no inventário e no baú, e os 3 testes passam"],
quiz=[
("Quando duas pilhas podem se juntar?", ["Sempre", "Quando o item e a qualidade são iguais", "Quando estão lado a lado"], 1,
 "Cenoura de ouro não se mistura com cenoura normal."),
("Ao adicionar itens, o que vem primeiro?", ["Ocupar o primeiro espaço vazio", "Completar pilhas iguais que ainda têm espaço", "Jogar no chão"], 1,
 "Completar antes evita espalhar o mesmo item por vários espaços."),
("Por que o inventário é feito em widgets Flutter?", ["Grades, arrastar e textos são o forte do Flutter", "A Flame não desenha imagens", "Para não precisar de lógica"], 0,
 "Como as cartas da Parte 13: interface é trabalho para widgets."),
]
)

aula(
id=63, parte=14, titulo="Economia: caixa de envio, loja e máquinas",
resumo="Vender pela caixa de envio, comprar sementes na loja com horário, preço por qualidade, receitas de fabricação e máquinas que transformam itens com o passar do tempo.",
usa=["Aulas 22, 54, 60 e 62"],
teoria=r"""
<p>A economia fecha o ciclo da fazendinha: <b>plantar → colher → vender → comprar mais sementes e melhorias</b>. Se o ciclo for lento demais, o jogo cansa; rápido demais, acaba sem graça.</p>
<h4>Vender e comprar</h4>
<ul>
<li><b>Caixa de envio:</b> o jogador deposita itens a qualquer hora; o valor é pago <b>de noite</b>, ao dormir (escuta <code>NovoDia</code>). Na manhã, uma tela mostra o que foi vendido e o total.</li>
<li><b>Preço por qualidade:</b> normal ×1, prata ×1,25, ouro ×1,5 (arredondado para baixo).</li>
<li><b>Loja do seu Bento:</b> abre das 9h às 17h, fecha às quartas. O estoque de sementes muda por estação.</li>
</ul>
<h4>Fabricação</h4>
<p>Receitas são dados: ingredientes e resultado. "Cerca: 2 madeiras", "Espantalho: 50 madeiras, 1 carvão, 20 fibras", "Conserveira: 50 madeiras, 40 pedras, 8 carvões". A tela mostra só as receitas aprendidas e acinzenta as que faltam ingredientes.</p>
<h4>Máquinas que levam tempo</h4>
<p>A <b>conserveira</b> recebe uma colheita e, depois de um tempo do jogo, devolve uma conserva que vale mais. Ela não é atualizada a cada quadro: guarda <b>quando fica pronta</b>, em minutos do jogo, e escuta <code>NovaHora</code> para conferir. Assim funciona mesmo se o jogador estiver longe, em outro mapa ou dormindo.</p>
<table class="tab"><thead><tr><th>Máquina</th><th>Entra</th><th>Sai</th><th>Tempo</th></tr></thead><tbody>
<tr><td>Conserveira</td><td>qualquer colheita</td><td>conserva (2× + 50)</td><td>1 dia</td></tr>
<tr><td>Forno</td><td>5 minérios + 1 carvão</td><td>barra de metal</td><td>30 minutos</td></tr>
<tr><td>Caixa de abelhas</td><td>nada</td><td>mel</td><td>4 dias, fora do inverno</td></tr>
</tbody></table>
<h4>Equilibrar pelo lucro por dia</h4>
<p>Como nas Aulas 54 e 59, os números vêm de uma planilha ou simulação: lucro por dia de cada cultura = (preço × colheitas na estação − custo da semente) ÷ dias. Uma cultura que ganha de todas em tudo vira a única plantada.</p>
<p class="nota">Ferramentas melhoradas (regador de cobre rega 3 blocos, de ferro 5) dão ao dinheiro um uso além de sementes, e cada melhoria muda a forma de jogar.</p>
""",
passos=[
"Crie a caixa de envio que guarda itens e paga ao virar o dia, com a tela de resumo da manhã.",
"Crie a loja do seu Bento com horário, folga e estoque por estação.",
"FAÇA: complete o preço por qualidade e a fabricação com conferência de ingredientes.",
"FAÇA: complete a máquina que guarda quando fica pronta e confere a cada hora.",
"Coloque conserveira, forno e caixa de abelhas no mapa, com o ícone do produto pronto piscando sobre elas.",
"Monte a tabela de lucro por dia das 4 culturas e ajuste os preços para cada uma ter seu momento.",
],
arquivos=[("lib/economia/maquina.dart", r"""import '../itens/inventario.dart';
import '../itens/item.dart';

int precoVenda(Pilha p) {
  // FAÇA: preço base × (1; 1,25; 1,5) pela qualidade, arredondado para baixo, × quantidade
  return 0;
}

class Receita {
  const Receita(this.resultado, this.ingredientes);
  final Item resultado;
  final Map<Item, int> ingredientes;
}

bool podeFabricar(Inventario inv, Receita r) {
  // FAÇA: soma as quantidades de cada ingrediente no inventário (todas as qualidades)
  return false;
}

class Maquina {
  Maquina(this.processar);
  final ({Item saida, int minutos})? Function(Item entrada) processar;
  Item? produto;
  int? prontaEm;                    // minutos absolutos do jogo
  bool get pronta => produto != null && prontaEm == null;

  /// [agora] em minutos absolutos (dia * 1440 + minutos do dia).
  bool colocar(Item entrada, int agora) {
    // FAÇA: só se estiver vazia e aceitar a entrada
    return false;
  }

  void novaHora(int agora) {
    // FAÇA: se passou de prontaEm, prontaEm = null (o produto fica esperando a coleta)
  }

  Item? coletar() {
    if (!pronta) return null;
    final p = produto;
    produto = null;
    return p;
  }
}
""")],
gabarito=[("preço, fabricação e máquina", r"""int precoVenda(Pilha p) {
  const mult = [1.0, 1.25, 1.5];
  return (p.item.preco * mult[p.qualidade]).floor() * p.qtd;
}

bool podeFabricar(Inventario inv, Receita r) {
  for (final e in r.ingredientes.entries) {
    final tem = inv.espacos
        .where((p) => p != null && p.item.id == e.key.id)
        .fold<int>(0, (s, p) => s + p!.qtd);
    if (tem < e.value) return false;
  }
  return true;
}

  bool colocar(Item entrada, int agora) {
    if (produto != null) return false;
    final r = processar(entrada);
    if (r == null) return false;
    produto = r.saida;
    prontaEm = agora + r.minutos;
    return true;
  }

  void novaHora(int agora) {
    if (prontaEm != null && agora >= prontaEm!) prontaEm = null;
  }
// Ao dormir, chame novaHora com o horário das 6h do dia seguinte para as máquinas não perderem a noite.""")],
pronto=["A caixa de envio paga ao dormir e mostra o resumo de manhã", "A loja respeita horário, folga e estoque da estação", "Fabricar só libera com os ingredientes, e o preço depende da qualidade", "As máquinas terminam no tempo certo mesmo com o caramelo longe ou dormindo"],
quiz=[
("Por que a máquina guarda quando fica pronta, em vez de contar a cada quadro?", ["Funciona mesmo longe, em outro mapa ou dormindo, e gasta quase nada", "Porque Flame não tem update", "Para ficar pronta mais rápido"], 0,
 "Comparar horários basta; não é preciso simular cada segundo."),
("Uma cenoura de preço 35 com qualidade ouro (×1,5) vende por...", ["35", "52", "53"], 1,
 "35 × 1,5 = 52,5, arredondado para baixo: 52."),
("Como saber se uma cultura está forte demais?", ["Calculando o lucro por dia de cada uma", "Pela cor dela", "Plantando uma só vez"], 0,
 "Lucro por dia compara culturas de forma justa."),
]
)

aula(
id=64, parte=14, titulo="Vizinhos: agenda, amizade e diálogos",
resumo="Vizinhos que seguem uma agenda pelo mapa, amizade com presentes de que gostam ou não, diálogos escolhidos por condições, eventos especiais e o save completo do sítio.",
usa=["Aulas 15, 18, 60 e 62"],
teoria=r"""
<p>Os vizinhos são o que faz o jogador voltar à vila. Três ideias simples dão a sensação de gente de verdade: eles têm <b>rotina</b>, <b>lembram</b> do caramelo e <b>falam de coisas do momento</b>.</p>
<h4>Agenda</h4>
<p>Cada vizinho tem uma agenda por dia da semana e clima: uma lista de horários e destinos. A dona Zefa, numa terça de sol:</p>
<table class="tab"><thead><tr><th>Hora</th><th>Destino</th></tr></thead><tbody>
<tr><td>8:00</td><td>sai de casa e vai à praça</td></tr>
<tr><td>12:00</td><td>almoça na lanchonete</td></tr>
<tr><td>15:00</td><td>cuida do jardim</td></tr>
<tr><td>19:00</td><td>volta para casa</td></tr>
</tbody></table>
<p>Em dia de chuva, a agenda é outra (fica em casa até as 14h). Ao chegar a hora (<code>NovaHora</code>), o vizinho calcula o caminho com A* (Oficina 2) e anda até lá. Se o jogador estiver em outro mapa, o vizinho é <b>teleportado</b> para onde deveria estar: não é preciso simular quem ninguém vê.</p>
<h4>Amizade</h4>
<ul>
<li>Pontos de 0 a 2500, mostrados em corações (250 cada).</li>
<li>Conversar uma vez por dia: +20. Presente: amado +80, gostado +45, neutro +20, detestado −40. No aniversário, ×8.</li>
<li>Dois presentes por semana, no máximo. Quem não conversa há dias perde 2 pontos por dia.</li>
</ul>
<h4>Diálogos com condição</h4>
<p>Cada vizinho tem várias falas, cada uma com <b>condições</b>: estação, clima, corações mínimos, dia da semana, se já aconteceu um evento. O jogo escolhe a fala mais específica que vale hoje. Assim, no primeiro dia de chuva do verão com 4 corações, o seu Bento comenta exatamente isso.</p>
<pre data-lang="json">{ "texto": "Choveu! Minhas tomateiras agradecem.", "estacao": "verao", "clima": "chuva", "coracoes": 2 }</pre>
<h4>Eventos de coração</h4>
<p>Ao atingir 2, 4 e 6 corações, entrar num certo lugar num certo horário dispara uma pequena cena: a câmera se move, os personagens andam e conversam e, às vezes, o jogador escolhe uma resposta que muda pontos. Cena é uma lista de comandos (andar, falar, esperar, escolher), como os comandos do RPG (Aula 52).</p>
<h4>O save completo</h4>
<p>Ao dormir, salva: relógio, ossos, inventário e baús, horta, máquinas com seus horários, amizades e eventos vistos, e o que foi construído no mapa. Os vizinhos não precisam de posição: a agenda e a hora dizem onde estão.</p>
<p class="nota">Use o Ateliê de Sprites para os vizinhos: cada um com andar nas 4 direções e um retrato grande para a caixa de diálogo.</p>
""",
passos=[
"Crie <code>assets/vizinhos/zefa.json</code> e <code>bento.json</code> com agendas, gostos e falas.",
"FAÇA: complete a escolha do destino pela agenda (dia, clima e hora) e o teleporte para quem está fora do mapa atual.",
"FAÇA: complete a amizade com conversa diária, presentes, limite semanal e aniversário.",
"FAÇA: complete a escolha da fala mais específica que vale hoje.",
"Crie um evento de 2 corações da dona Zefa como lista de comandos.",
"Junte tudo no save ao dormir e teste fechar e abrir o jogo em dias diferentes.",
],
arquivos=[("lib/vizinhos/vizinho.dart", r"""class Compromisso {
  const Compromisso(this.minutos, this.mapa, this.x, this.y);
  final int minutos;
  final String mapa;
  final int x, y;
}

class Fala {
  Fala(this.texto, {this.estacao, this.clima, this.coracoes = 0, this.diaSemana});
  final String texto;
  final String? estacao, clima;
  final int coracoes;
  final int? diaSemana;
  int get especificidade =>
      (estacao != null ? 1 : 0) + (clima != null ? 1 : 0) + (diaSemana != null ? 1 : 0) + (coracoes > 0 ? 1 : 0);
}

class Vizinho {
  Vizinho(this.nome, {required this.agendas, required this.amados, required this.gostados,
      required this.detestados, required this.aniversario, required this.falas});
  final String nome;
  final Map<String, List<Compromisso>> agendas;   // 'ter', 'ter_chuva', 'padrao'...
  final Set<String> amados, gostados, detestados;
  final (String, int) aniversario;                 // (estação, dia)
  final List<Fala> falas;
  int pontos = 0, presentesSemana = 0;
  bool conversouHoje = false;
  int get coracoes => pontos ~/ 250;

  /// Compromisso vigente: o último cujo horário já passou, na agenda do dia e do clima.
  Compromisso destino(String diaSemana, String clima, int minutos) {
    // FAÇA: tenta '${diaSemana}_$clima', depois diaSemana, depois 'padrao'
    throw UnimplementedError();
  }

  /// Dá um presente; devolve a variação de pontos (0 se passou do limite).
  int presentear(String item, {required bool aniversarioHoje}) {
    // FAÇA
    return 0;
  }

  Fala falaDeHoje({required String estacao, required String clima, required int diaSemana}) {
    // FAÇA: entre as falas cujas condições valem, a de maior especificidade
    return falas.first;
  }
}
""")],
gabarito=[("destino, presentear e falaDeHoje", r"""  Compromisso destino(String diaSemana, String clima, int minutos) {
    final agenda = agendas['${diaSemana}_$clima'] ?? agendas[diaSemana] ?? agendas['padrao']!;
    var atual = agenda.first;
    for (final c in agenda) {
      if (c.minutos <= minutos) atual = c;
    }
    return atual;
  }

  int presentear(String item, {required bool aniversarioHoje}) {
    if (presentesSemana >= 2 && !aniversarioHoje) return 0;
    var d = amados.contains(item) ? 80 : gostados.contains(item) ? 45 : detestados.contains(item) ? -40 : 20;
    if (aniversarioHoje) d *= 8;
    presentesSemana++;
    pontos = (pontos + d).clamp(0, 2500);
    return d;
  }

  Fala falaDeHoje({required String estacao, required String clima, required int diaSemana}) {
    final validas = falas.where((f) =>
        (f.estacao == null || f.estacao == estacao) &&
        (f.clima == null || f.clima == clima) &&
        (f.diaSemana == null || f.diaSemana == diaSemana) &&
        coracoes >= f.coracoes).toList();
    validas.sort((a, b) => b.especificidade.compareTo(a.especificidade));
    return validas.isEmpty ? falas.first : validas.first;
  }
// NovaHora: v.destino(...) mudou? se o vizinho está no mapa atual, A* até lá; senão, teleporta.
// NovoDia: conversouHoje = false; segunda-feira zera presentesSemana.""")],
pronto=["Os vizinhos seguem a agenda do dia e do clima, andando com A* ou teleportados fora da tela", "Conversa diária, presentes, limite semanal e aniversário mudam a amizade certa", "Cada vizinho escolhe a fala mais específica do dia", "O evento de 2 corações funciona e o save guarda o sítio inteiro"],
quiz=[
("Por que teleportar o vizinho que está em outro mapa?", ["Ninguém o vê, então basta colocá-lo onde a agenda diz", "Porque A* não funciona longe", "Para ele andar mais rápido"], 0,
 "Simular quem ninguém vê gasta processamento à toa."),
("Como o jogo escolhe a fala do vizinho?", ["Sorteia qualquer uma", "Entre as falas cujas condições valem hoje, a mais específica", "Sempre a primeira"], 1,
 "Condições como estação, clima e corações fazem a fala parecer do momento."),
("Por que não salvar a posição dos vizinhos?", ["A agenda e a hora já dizem onde cada um está", "Porque não cabe no save", "Porque eles não se movem"], 0,
 "Dado que pode ser calculado não precisa ser salvo."),
]
)
