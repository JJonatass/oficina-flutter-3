from aulas_p1p2 import aula

# ---------------------------------------------------------------- PARTE 17 · PUZZLE
aula(
id=75, parte=17, titulo="Caramelo Quebra-Cabeça: a grade do match-3",
resumo="O modelo do tabuleiro separado da tela, trocar peças vizinhas, achar linhas de 3 ou mais, desfazer trocas que não combinam e animar tudo com widgets.",
usa=["Aulas 7 e 55"],
teoria=r"""
<p>O décimo terceiro jogo, <b>Caramelo Quebra-Cabeça</b>, tem dois modos: um <b>match-3</b> (trocar petiscos para formar linhas, como Candy Crush) e um <b>empurra-caixas</b> (Sokoban). Puzzles são o gênero onde a lógica é tudo: a tela só mostra o estado.</p>
<h4>O tabuleiro como dado</h4>
<p>O tabuleiro é uma grade 8×8 de inteiros (o tipo do petisco: osso, bife, queijo, cenoura, biscoito, ovo) ou <code>null</code> para vazio. Toda regra mexe nessa grade; a tela só lê. Isso permite testar tudo sem tela e, depois, resolver e gerar fases.</p>
<h4>A troca</h4>
<ol>
<li>o jogador arrasta um petisco para um vizinho (cima, baixo, esquerda, direita);</li>
<li>a grade troca os dois;</li>
<li>se formou alguma linha, a jogada vale; senão, desfaz a troca (com animação de ida e volta).</li>
</ol>
<h4>Achar combinações</h4>
<p>Percorre cada linha da esquerda para a direita contando petiscos iguais seguidos; quando a sequência quebra e tinha 3 ou mais, marca as casas. Faz o mesmo nas colunas. Uma casa pode estar numa linha e numa coluna ao mesmo tempo (forma de L ou T): por isso o resultado é um <b>conjunto</b> de casas.</p>
<h4>Começar sem combinações</h4>
<p>O tabuleiro inicial não pode já ter linhas prontas. Ao sortear cada casa, evita o tipo que formaria 3 com as duas casas à esquerda ou as duas acima.</p>
<h4>Tela em widgets</h4>
<p>Como nas cartas, o tabuleiro é Flutter: cada petisco é um widget com <code>AnimatedPositioned</code> e uma chave única. Mudar a grade faz cada petisco deslizar para o novo lugar sozinho. A Flame entra só nas partículas, se quiser.</p>
<p class="nota">Use os sprites do Ateliê para os petiscos em 48×48. Formas diferentes, não só cores diferentes: o jogo fica jogável por quem não distingue cores.</p>
""",
passos=[
"Crie o projeto <code>quebra_cabeca</code> e o arquivo <code>lib/match3/tabuleiro.dart</code>.",
"FAÇA: complete o sorteio inicial sem combinações prontas.",
"FAÇA: complete <code>combinacoes()</code> varrendo linhas e colunas.",
"Faça a troca por arraste, desfazendo com animação se não combinar.",
"Desenhe o tabuleiro com <code>AnimatedPositioned</code> e uma chave por petisco.",
"Escreva testes: tabuleiro inicial sem combinações, L e T detectados, troca inválida desfeita.",
],
arquivos=[("lib/match3/tabuleiro.dart", r"""import 'dart:math';

class Tabuleiro {
  Tabuleiro(this.n, this.tipos, this.rnd) : grade = List.generate(n, (_) => List<int?>.filled(n, null));
  final int n, tipos;
  final Random rnd;
  final List<List<int?>> grade;      // grade[linha][coluna]

  void sortearInicial() {
    for (var l = 0; l < n; l++) {
      for (var c = 0; c < n; c++) {
        // FAÇA: sorteia um tipo que não forme 3 com as duas à esquerda nem com as duas acima
      }
    }
  }

  /// Todas as casas que fazem parte de linhas ou colunas de 3 ou mais iguais.
  Set<Point<int>> combinacoes() {
    final r = <Point<int>>{};
    // FAÇA
    return r;
  }

  void trocar(Point<int> a, Point<int> b) {
    final t = grade[a.y][a.x];
    grade[a.y][a.x] = grade[b.y][b.x];
    grade[b.y][b.x] = t;
  }

  /// Tenta a troca; se não formar nada, desfaz e devolve false.
  bool tentar(Point<int> a, Point<int> b) {
    if ((a.x - b.x).abs() + (a.y - b.y).abs() != 1) return false;
    trocar(a, b);
    if (combinacoes().isEmpty) {
      trocar(a, b);
      return false;
    }
    return true;
  }
}
""")],
gabarito=[("sortearInicial e combinacoes", r"""        int t;
        do {
          t = rnd.nextInt(tipos);
        } while ((c >= 2 && grade[l][c - 1] == t && grade[l][c - 2] == t) ||
            (l >= 2 && grade[l - 1][c] == t && grade[l - 2][c] == t));
        grade[l][c] = t;

  Set<Point<int>> combinacoes() {
    final r = <Point<int>>{};
    void varrer(int Function(int i, int j) tipoEm, Point<int> Function(int i, int j) casa) {
      for (var i = 0; i < n; i++) {
        var inicio = 0;
        for (var j = 1; j <= n; j++) {
          final quebrou = j == n || tipoEm(i, j) != tipoEm(i, inicio) || tipoEm(i, j) == -1;
          if (quebrou) {
            if (j - inicio >= 3 && tipoEm(i, inicio) != -1) {
              for (var k = inicio; k < j; k++) {
                r.add(casa(i, k));
              }
            }
            inicio = j;
          }
        }
      }
    }
    varrer((l, c) => grade[l][c] ?? -1, (l, c) => Point(c, l));      // linhas
    varrer((c, l) => grade[l][c] ?? -1, (c, l) => Point(c, l));      // colunas
    return r;
  }""")],
pronto=["O tabuleiro começa sem nenhuma combinação pronta", "Linhas, colunas, L e T são detectados", "Trocas sem combinação voltam com animação", "Os petiscos deslizam sozinhos com AnimatedPositioned e os testes passam"],
quiz=[
("Por que o resultado das combinações é um conjunto de casas?", ["Uma casa pode estar numa linha e numa coluna ao mesmo tempo", "Porque conjuntos são mais rápidos", "Para ordenar as casas"], 0,
 "Formas de L e T compartilham uma casa."),
("O que acontece com uma troca que não forma nenhuma linha?", ["Vale mesmo assim", "É desfeita", "Termina o jogo"], 1,
 "Só trocas que combinam valem."),
("Por que usar formas diferentes, e não só cores?", ["Para o jogo ser jogável por quem não distingue cores", "Porque cores não funcionam em Flutter", "Para pesar menos"], 0,
 "Acessibilidade para daltonismo."),
]
)

aula(
id=76, parte=17, titulo="Cascatas, peças especiais e jogada possível",
resumo="Remover, deixar cair, preencher e repetir enquanto houver combinações; peças especiais por formato; achar uma jogada possível para a dica e embaralhar quando não houver nenhuma.",
usa=["Aulas 56 e 75"],
teoria=r"""
<p>A graça do match-3 está na <b>cascata</b>: os petiscos removidos abrem espaço, os de cima caem, novos entram pelo topo, e às vezes isso forma novas linhas sozinho.</p>
<h4>O laço da cascata</h4>
<ol>
<li>acha as combinações; se não houver, fim;</li>
<li>remove as casas (pontos × nível da cascata: 1×, 2×, 3×…);</li>
<li><b>gravidade:</b> em cada coluna, de baixo para cima, desce os petiscos para preencher os buracos;</li>
<li><b>preencher:</b> sorteia petiscos novos nas casas vazias do topo;</li>
<li>espera a animação e volta ao passo 1.</li>
</ol>
<p>Como a fila de efeitos das cartas (Aula 56), cada etapa espera a animação antes da próxima: o jogador vê a cascata acontecer.</p>
<h4>Peças especiais</h4>
<table class="tab"><thead><tr><th>Formato</th><th>Peça criada</th><th>Efeito ao ser combinada</th></tr></thead><tbody>
<tr><td>4 em linha</td><td>Osso listrado</td><td>limpa a linha (ou coluna) inteira</td></tr>
<tr><td>L ou T</td><td>Coleira explosiva</td><td>limpa um quadrado 3×3</td></tr>
<tr><td>5 em linha</td><td>Bola de pelos</td><td>trocada com um petisco, limpa todos desse tipo</td></tr>
</tbody></table>
<p>A peça especial nasce na casa que o jogador moveu, para ele sentir que foi obra dele.</p>
<h4>Existe jogada?</h4>
<p>Depois de cada cascata, o jogo confere se ainda há alguma troca que forme linha: tenta trocar cada casa com a vizinha da direita e a de baixo e chama <code>combinacoes()</code>. Se não houver nenhuma, o tabuleiro é <b>embaralhado</b> (mantendo os mesmos petiscos) até ter jogada e não ter combinação pronta. A mesma busca dá a <b>dica</b>: depois de 5 segundos parado, uma jogada possível balança.</p>
<p class="nota">A busca por jogada é força bruta (8×8×2 trocas), e é rápida o bastante. Nem todo problema pede um algoritmo esperto.</p>
""",
passos=[
"FAÇA: complete a gravidade e o preenchimento.",
"Monte o laço da cascata esperando a animação de cada etapa e somando pontos por nível.",
"Crie as três peças especiais, nascendo na casa movida, e os efeitos delas.",
"FAÇA: complete <code>acharJogada()</code> por força bruta.",
"Embaralhe quando não houver jogada e mostre a dica depois de 5 segundos.",
"Teste: depois de qualquer cascata, sempre existe jogada e nenhuma combinação pronta.",
],
arquivos=[("lib/match3/cascata.dart", r"""import 'dart:math';

import 'tabuleiro.dart';

extension Cascata on Tabuleiro {
  /// Desce os petiscos em cada coluna para ocupar os buracos (null).
  void gravidade() {
    // FAÇA: para cada coluna, de baixo para cima, um "escritor" desce os não nulos
  }

  void preencher() {
    // FAÇA: sorteia nas casas nulas
  }

  /// Uma troca que forma combinação, ou null se não houver.
  (Point<int>, Point<int>)? acharJogada() {
    // FAÇA: tenta cada casa com a da direita e a de baixo; desfaz depois de testar
    return null;
  }
}
""")],
gabarito=[("gravidade, preencher e acharJogada", r"""  void gravidade() {
    for (var c = 0; c < n; c++) {
      var escrever = n - 1;
      for (var l = n - 1; l >= 0; l--) {
        final v = grade[l][c];
        if (v != null) {
          grade[l][c] = null;
          grade[escrever][c] = v;
          escrever--;
        }
      }
    }
  }

  void preencher() {
    for (var l = 0; l < n; l++) {
      for (var c = 0; c < n; c++) {
        grade[l][c] ??= rnd.nextInt(tipos);
      }
    }
  }

  (Point<int>, Point<int>)? acharJogada() {
    for (var l = 0; l < n; l++) {
      for (var c = 0; c < n; c++) {
        final a = Point(c, l);
        for (final b in [Point(c + 1, l), Point(c, l + 1)]) {
          if (b.x >= n || b.y >= n) continue;
          trocar(a, b);
          final ok = combinacoes().isNotEmpty;
          trocar(a, b);
          if (ok) return (a, b);
        }
      }
    }
    return null;
  }
// Laço: var nivel = 1; while ((m = combinacoes()).isNotEmpty) { remover(m, nivel); await anim; gravidade(); preencher(); await anim; nivel++; }""")],
pronto=["As cascatas repetem até não haver combinações, com pontos crescentes por nível", "As três peças especiais nascem na casa movida e funcionam", "Sem jogada possível, o tabuleiro embaralha", "A dica aparece depois de 5 segundos e o teste de jogada sempre passa"],
quiz=[
("Qual a ordem do laço da cascata?", ["Preencher, remover, gravidade", "Achar combinações, remover, gravidade, preencher, repetir", "Gravidade, achar, preencher"], 1,
 "Remove, desce, completa e confere de novo."),
("Por que a peça especial nasce na casa que o jogador moveu?", ["Para ele sentir que a jogada foi dele", "Por limite técnico", "Por acaso"], 0,
 "Recompensa ligada à ação do jogador."),
("Como o jogo sabe se ainda existe jogada?", ["Testa cada troca possível e confere se forma linha", "Pergunta ao jogador", "Conta os petiscos"], 0,
 "Força bruta em 8×8 é rápida o bastante."),
]
)

aula(
id=77, parte=17, titulo="Empurra-caixas: estados, desfazer e fases em texto",
resumo="O Sokoban do caramelo empurrando caixas de ossos até as marcas, fases no formato de texto clássico, o estado como valor imutável e desfazer e refazer com uma pilha.",
usa=["Aulas 8 e 75"],
teoria=r"""
<p>No segundo modo, o caramelo empurra caixas até as marcas no chão do depósito. Regras curtas: anda nas 4 direções, empurra uma caixa se o espaço atrás dela estiver livre, não puxa, não empurra duas. A fase acaba quando todas as caixas estão nas marcas.</p>
<h4>Fases em texto</h4>
<p>O formato clássico de Sokoban é texto puro, fácil de escrever e de trocar com a turma:</p>
<pre data-lang="text">  #####
###   #
#.@$  #     # parede   @ caramelo   $ caixa
### $.#     . marca    * caixa na marca
#.##$ #     + caramelo na marca
# # . ##
#$ *$$.#
#   .  #
########</pre>
<p>Existem milhares de fases públicas nesse formato. Um leitor de 20 linhas abre todas.</p>
<h4>O estado como valor</h4>
<p>O mapa (paredes e marcas) nunca muda. O que muda é só a posição do caramelo e o conjunto de caixas. Esse <b>estado</b> é um objeto pequeno e <b>imutável</b>: mover não altera o estado atual, cria um novo. Vantagens:</p>
<ul>
<li><b>desfazer</b> é voltar ao estado anterior de uma pilha;</li>
<li><b>refazer</b> usa uma segunda pilha;</li>
<li>estados podem ser comparados e guardados num conjunto, o que permite resolver a fase por busca (Aula 78).</li>
</ul>
<h4>Contadores</h4>
<p>Mostre <b>passos</b> e <b>empurrões</b>. Jogadores de Sokoban competem pelos dois: menos empurrões é a medida mais respeitada.</p>
<p class="nota">Desfazer ilimitado muda o jogo: o jogador experimenta sem medo. Num puzzle, punir a experimentação só causa frustração.</p>
""",
passos=[
"Crie <code>lib/sokoban/fase.dart</code> com o leitor do formato de texto.",
"FAÇA: complete o <code>Estado</code> imutável com igualdade e hash.",
"FAÇA: complete <code>mover</code> que devolve o novo estado (ou null se não pode).",
"Crie desfazer e refazer com duas pilhas, e os contadores de passos e empurrões.",
"Desenhe com o tileset do Ateliê: piso, parede, marca, caixa, caixa na marca e o caramelo.",
"Escreva testes: empurrar contra parede não move, não empurra duas caixas, desfazer volta exatamente.",
],
arquivos=[("lib/sokoban/estado.dart", r"""import 'dart:math';

class Fase {
  Fase(this.paredes, this.marcas, this.largura, this.altura);
  final Set<Point<int>> paredes, marcas;
  final int largura, altura;
}

class Estado {
  Estado(this.caramelo, Set<Point<int>> caixas) : caixas = Set.unmodifiable(caixas);
  final Point<int> caramelo;
  final Set<Point<int>> caixas;

  bool resolvido(Fase f) => caixas.every(f.marcas.contains);

  /// Novo estado após andar em [d], ou null se bloqueado. [empurrou] diz se moveu caixa.
  (Estado, bool)? mover(Fase f, Point<int> d) {
    // FAÇA
    return null;
  }

  // FAÇA: operator == e hashCode (caramelo e caixas, a ordem das caixas não importa)
}
""")],
gabarito=[("mover, == e hashCode", r"""  (Estado, bool)? mover(Fase f, Point<int> d) {
    final alvo = caramelo + d;
    if (f.paredes.contains(alvo)) return null;
    if (caixas.contains(alvo)) {
      final atras = alvo + d;
      if (f.paredes.contains(atras) || caixas.contains(atras)) return null;
      final novas = {...caixas}..remove(alvo)..add(atras);
      return (Estado(alvo, novas), true);
    }
    return (Estado(alvo, caixas), false);
  }

  @override
  bool operator ==(Object o) =>
      o is Estado && o.caramelo == caramelo && o.caixas.length == caixas.length && o.caixas.containsAll(caixas);

  @override
  int get hashCode => Object.hash(caramelo, Object.hashAllUnordered(caixas));

// Desfazer: pilhaDesfazer.add(atual); atual = novo; pilhaRefazer.clear();
//           desfazer: pilhaRefazer.add(atual); atual = pilhaDesfazer.removeLast();""")],
pronto=["As fases abrem do formato de texto clássico", "Mover cria um novo estado e respeita as regras de empurrar", "Desfazer e refazer funcionam sem limite", "Passos e empurrões são contados e os testes passam"],
quiz=[
("Por que o estado do Sokoban é imutável?", ["Desfazer vira voltar ao anterior, e estados podem ser comparados e guardados num conjunto", "Porque o Dart não permite alterar listas", "Para ocupar menos tela"], 0,
 "Cada movimento cria um estado novo; os antigos ficam intactos."),
("O que faz parte do estado?", ["Paredes, marcas, caramelo e caixas", "Só o caramelo e as caixas", "Só as caixas"], 1,
 "Paredes e marcas nunca mudam: ficam na fase, não no estado."),
("Por que o hash das caixas não depende da ordem?", ["Porque as mesmas caixas em outra ordem são o mesmo estado", "Para ser mais rápido", "Porque conjuntos não têm ordem no Dart"], 0,
 "Object.hashAllUnordered trata o conjunto como conjunto."),
]
)

aula(
id=78, parte=17, titulo="Resolver e gerar fases com busca",
resumo="Um resolvedor por busca em largura sobre estados, cortes de impasse (caixa presa no canto), e um gerador que cria fases garantidamente solucionáveis jogando ao contrário.",
usa=["Aulas 44, 67 e 77"],
teoria=r"""
<p>Com estados imutáveis e comparáveis, o computador pode <b>resolver</b> uma fase: busca em largura sobre estados, como no labirinto da Aula 67, só que cada "casa" agora é um estado inteiro do jogo.</p>
<h4>O resolvedor</h4>
<ol>
<li>coloca o estado inicial numa fila e num conjunto de "já vistos";</li>
<li>tira um estado, gera os 4 movimentos;</li>
<li>cada estado novo, ainda não visto, entra na fila, lembrando de onde veio;</li>
<li>quando achar um estado resolvido, reconstrói o caminho voltando pelos "de onde veio".</li>
</ol>
<p>A busca em largura acha a solução com <b>menos passos</b>. Ela serve para a dica ("qual o próximo movimento?") e para conferir se uma fase tem solução.</p>
<h4>Cortar impasses</h4>
<p>O número de estados explode rápido. O corte mais simples e poderoso: uma caixa num <b>canto</b> (duas paredes perpendiculares) que não está numa marca nunca mais sai de lá. Qualquer estado assim é descartado na hora. Esse corte sozinho torna fases pequenas resolvíveis em milissegundos.</p>
<h4>Gerar fases que têm solução</h4>
<p>Gerar aleatório e torcer não funciona. O truque é <b>jogar ao contrário</b>:</p>
<ol>
<li>comece com as caixas <b>em cima</b> das marcas (estado resolvido);</li>
<li>faça o caramelo andar e <b>puxar</b> caixas (o movimento inverso de empurrar) por centenas de passos aleatórios;</li>
<li>onde as caixas pararem é o começo da fase.</li>
</ol>
<p>Toda fase gerada assim tem solução: basta desfazer os puxões. Depois, o resolvedor mede a solução mais curta, que vira a <b>dificuldade</b> da fase.</p>
<p class="nota">Limite a busca (por exemplo, 200 mil estados). Fases grandes de verdade pedem algoritmos melhores (A* com heurística de distância das caixas às marcas), um ótimo desafio extra para a turma.</p>
""",
passos=[
"FAÇA: complete o resolvedor por busca em largura com reconstrução do caminho.",
"FAÇA: complete o corte de caixa presa no canto fora da marca.",
"Use o resolvedor para o botão Dica (próximo movimento da solução mais curta).",
"Crie o gerador que joga ao contrário puxando caixas a partir do estado resolvido.",
"Meça a dificuldade de 50 fases geradas pela solução mais curta e ordene.",
"Rode o resolvedor nas fases clássicas pequenas e anote quantos estados ele visita com e sem o corte.",
],
arquivos=[("lib/sokoban/resolvedor.dart", r"""import 'dart:collection';
import 'dart:math';

import 'estado.dart';

const direcoes = [Point(1, 0), Point(-1, 0), Point(0, 1), Point(0, -1)];

bool cantoMorto(Fase f, Point<int> caixa) {
  // FAÇA: fora da marca e com parede em cima ou embaixo E à esquerda ou à direita
  return false;
}

/// Lista de direções da solução mais curta, ou null (até [limite] estados).
List<Point<int>>? resolver(Fase f, Estado inicio, {int limite = 200000}) {
  // FAÇA: fila, mapa veioDe (estado -> (anterior, direção)), corte de canto morto
  return null;
}
""")],
gabarito=[("cantoMorto e resolver", r"""bool cantoMorto(Fase f, Point<int> caixa) {
  if (f.marcas.contains(caixa)) return false;
  bool p(int dx, int dy) => f.paredes.contains(Point(caixa.x + dx, caixa.y + dy));
  return (p(0, -1) || p(0, 1)) && (p(-1, 0) || p(1, 0));
}

List<Point<int>>? resolver(Fase f, Estado inicio, {int limite = 200000}) {
  final fila = Queue<Estado>()..add(inicio);
  final veioDe = <Estado, (Estado, Point<int>)?>{inicio: null};
  while (fila.isNotEmpty && veioDe.length < limite) {
    final e = fila.removeFirst();
    if (e.resolvido(f)) {
      final caminho = <Point<int>>[];
      var atual = e;
      while (veioDe[atual] != null) {
        final (ant, d) = veioDe[atual]!;
        caminho.add(d);
        atual = ant;
      }
      return caminho.reversed.toList();
    }
    for (final d in direcoes) {
      final r = e.mover(f, d);
      if (r == null) continue;
      final (novo, empurrou) = r;
      if (veioDe.containsKey(novo)) continue;
      if (empurrou && cantoMorto(f, novo.caramelo + d)) continue;   // a caixa empurrada foi para lá
      veioDe[novo] = (e, d);
      fila.add(novo);
    }
  }
  return null;
}
// Gerador: puxar = caramelo anda de c para c-d e, se havia caixa em c+d, ela vai para c.""")],
pronto=["O resolvedor acha a solução mais curta das fases pequenas", "O corte de canto morto reduz muito os estados visitados", "O botão Dica mostra o próximo movimento", "O gerador cria fases sempre solucionáveis, ordenadas por dificuldade"],
quiz=[
("O que a busca em largura garante sobre a solução?", ["Que é a de menos passos", "Que é a mais bonita", "Que é encontrada em 1 segundo"], 0,
 "Ela explora por camadas de distância."),
("Por que descartar estados com caixa presa no canto fora da marca?", ["Essa caixa nunca mais sai de lá, então o estado não leva à solução", "Para economizar tela", "Porque cantos são proibidos"], 0,
 "Cortar impasses evita explorar milhares de estados inúteis."),
("Por que gerar jogando ao contrário garante solução?", ["Começa do estado resolvido; desfazer os puxões resolve a fase", "Porque o gerador é inteligente", "Não garante"], 0,
 "A solução existe por construção."),
]
)

aula(
id=79, parte=17, titulo="Mapa de fases, objetivos e editor",
resumo="Objetivos de fase no match-3 (coletar, limpar, em N jogadas), estrelas, o mapa de fases com progresso salvo, retorno tátil e sonoro, e um editor de fases de empurra-caixas para a turma.",
usa=["Aulas 10, 15, 28 e 78"],
teoria=r"""
<p>Um puzzle vira um jogo com <b>progresso</b>: fases que liberam outras, estrelas para caçar e um motivo para voltar amanhã.</p>
<h4>Objetivos no match-3</h4>
<table class="tab"><thead><tr><th>Objetivo</th><th>Exemplo</th></tr></thead><tbody>
<tr><td>Coletar</td><td>20 ossos e 15 queijos em 25 jogadas</td></tr>
<tr><td>Limpar</td><td>remover todas as poças de lama (casas que somem ao combinar em cima)</td></tr>
<tr><td>Descer</td><td>levar 3 brinquedos até a última linha</td></tr>
<tr><td>Pontos</td><td>15.000 pontos em 20 jogadas</td></tr>
</tbody></table>
<p>A fase é um JSON: tamanho, casas bloqueadas, tipos de petiscos, objetivo e jogadas. Jogadas que sobram viram cascatas finais de bônus (a parte mais divertida de vencer).</p>
<h4>Estrelas</h4>
<ul>
<li><b>Match-3:</b> 1 estrela ao cumprir o objetivo; 2 e 3 por pontos.</li>
<li><b>Empurra-caixas:</b> 1 por resolver, 2 com até 1,5× os empurrões da solução ótima, 3 com o ótimo (calculado pelo resolvedor da Aula 78).</li>
</ul>
<h4>O mapa de fases</h4>
<p>Uma trilha rolável (um <code>ListView</code> com o caminho desenhado), cada fase um botão com as estrelas conquistadas. A fase seguinte libera ao vencer. O progresso salvo é só um mapa <code>fase → melhor resultado</code>.</p>
<h4>Retorno</h4>
<p>Em puzzles, o retorno é o que dá prazer: som com tom subindo a cada nível da cascata, vibração leve (<code>HapticFeedback.lightImpact</code>) ao combinar, a caixa "encaixando" na marca com um brilho, e a fase resolvida com confete.</p>
<h4>Editor de fases</h4>
<p>Uma tela de grade onde se pinta parede, marca, caixa e caramelo, com um botão <b>Testar</b> e um botão <b>Verificar</b> que roda o resolvedor e mostra se a fase tem solução e com quantos empurrões. Exporta o formato de texto da Aula 77. A turma faz um campeonato de fases.</p>
<p class="nota">O editor pode reaproveitar o Ateliê de Mapas: a camada de objetos com caixa, marca e início, exportando para o texto clássico.</p>
""",
passos=[
"Escreva 10 fases de match-3 em JSON com objetivos diferentes.",
"FAÇA: complete a avaliação do objetivo e as estrelas dos dois modos.",
"Crie o mapa de fases rolável, com liberação e progresso salvo.",
"Acrescente sons com tom crescente, vibração leve e os brilhos de encaixe.",
"FAÇA: crie o editor de empurra-caixas com Testar, Verificar e exportar texto.",
"Faça o campeonato: cada aluno cria uma fase, o resolvedor confere, a turma joga.",
],
arquivos=[("lib/progresso/estrelas.dart", r"""class Objetivo {
  Objetivo({this.coletar = const {}, this.pontosMin = 0, required this.jogadas});
  final Map<int, int> coletar;         // tipo -> quantidade
  final int pontosMin, jogadas;
}

class Partida {
  final coletados = <int, int>{};
  int pontos = 0, jogadasUsadas = 0;
}

/// Estrelas do match-3: 0 se não cumpriu; 1, 2 ou 3 pelos limites de pontos [p2] e [p3].
int estrelasMatch3(Objetivo o, Partida p, int p2, int p3) {
  // FAÇA
  return 0;
}

/// Estrelas do empurra-caixas pela comparação com a solução ótima.
int estrelasSokoban({required bool resolveu, required int empurroes, required int otimo}) {
  // FAÇA
  return 0;
}
""")],
gabarito=[("estrelas", r"""int estrelasMatch3(Objetivo o, Partida p, int p2, int p3) {
  final coletou = o.coletar.entries.every((e) => (p.coletados[e.key] ?? 0) >= e.value);
  final cumpriu = coletou && p.pontos >= o.pontosMin && p.jogadasUsadas <= o.jogadas;
  if (!cumpriu) return 0;
  if (p.pontos >= p3) return 3;
  if (p.pontos >= p2) return 2;
  return 1;
}

int estrelasSokoban({required bool resolveu, required int empurroes, required int otimo}) {
  if (!resolveu) return 0;
  if (empurroes <= otimo) return 3;
  if (empurroes <= (otimo * 1.5).floor()) return 2;
  return 1;
}
// Obs.: o resolvedor da Aula 78 minimiza passos; para o ótimo em empurrões, rode a busca
// contando só empurrões como custo (Dijkstra com custo 0 para andar e 1 para empurrar).""")],
pronto=["As 10 fases de match-3 têm objetivos diferentes e bônus de jogadas sobrando", "As estrelas dos dois modos são calculadas certo", "O mapa de fases libera a próxima e salva o progresso", "O editor testa, verifica com o resolvedor e exporta, e o campeonato aconteceu"],
quiz=[
("O que acontece com as jogadas que sobram ao vencer no match-3?", ["Somem", "Viram cascatas de bônus", "Passam para a próxima fase"], 1,
 "O fim da fase vira uma festa de pontos."),
("Como dar 3 estrelas no empurra-caixas de forma justa?", ["Comparando com a solução ótima calculada pelo resolvedor", "Pelo tempo gasto", "Sorteando"], 0,
 "O computador sabe qual é o melhor possível."),
("Para que serve o botão Verificar do editor?", ["Rodar o resolvedor e garantir que a fase tem solução", "Salvar a fase", "Mudar as cores"], 0,
 "Ninguém publica uma fase impossível."),
]
)
