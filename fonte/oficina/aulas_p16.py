from aulas_p1p2 import aula

# ---------------------------------------------------------------- PARTE 16 · NAVE (SHMUP)
aula(
id=70, parte=16, titulo="Caramelo no Espaço: nave, tiro e fundo infinito",
resumo="Uma nave com movimento preciso e modo foco, tiro com cadência, fundo em camadas com rolagem infinita e uma hitbox pequena que é a regra mais importante do gênero.",
usa=["Aulas 3, 24 e 30"],
teoria=r"""
<p>O décimo segundo jogo, <b>Caramelo no Espaço</b>, é um jogo de nave com rolagem vertical (shmup): o caramelo pilota um foguete feito de caixa de papelão contra a frota dos gatos alienígenas. O gênero é famoso pelas telas cheias de balas, e por ser justo mesmo assim.</p>
<h4>Movimento sem inércia</h4>
<p>Ao contrário do kart, a nave para na hora: precisão vale mais que física. Velocidade fixa nas 8 direções (diagonal normalizada), presa dentro da tela. Segurar o botão de foco (Shift, ou um segundo dedo no celular) deixa a nave <b>mais lenta</b> para desviar de balas apertadas.</p>
<h4>A hitbox minúscula</h4>
<p>A nave tem 48×48 pixels, mas só um <b>círculo de 3 pixels</b> no centro leva dano. Isso parece trapaça, mas é o que torna possível desviar de padrões densos. No modo foco, o círculo aparece desenhado, para o jogador saber exatamente o que precisa proteger.</p>
<h4>Tiro com cadência</h4>
<p>Segurar o tiro dispara a cada 0,08 s. No celular, o tiro é automático e o dedo só move a nave (relativo: o dedo arrasta, a nave segue o deslocamento, sem ficar embaixo do dedo).</p>
<h4>O fundo que nunca acaba</h4>
<p>A nave não sobe; é o fundo que desce. Três camadas de estrelas e nuvens descem em velocidades diferentes (paralaxe), e cada camada é desenhada duas vezes, uma em cima da outra: quando a de baixo sai da tela, ela volta para cima.</p>
<pre data-lang="dart">y = (y + velocidade * dt) % alturaImagem;
canvas.drawImage(img, Offset(0, y));
canvas.drawImage(img, Offset(0, y - alturaImagem));</pre>
<p class="nota">A Flame tem <code>ParallaxComponent</code>, que faz isso pronto. Faça uma vez à mão para entender e depois use o componente.</p>
""",
passos=[
"Crie o projeto <code>caramelo_no_espaco</code> com câmera de resolução fixa em retrato (Aula 4) e passo fixo (Aula 30).",
"FAÇA: complete o movimento em 8 direções com foco e limite da tela.",
"FAÇA: complete o tiro com cadência e o arraste relativo no celular.",
"Desenhe o círculo da hitbox no modo foco.",
"Monte o fundo de 3 camadas com rolagem infinita e depois troque por <code>ParallaxComponent</code>.",
"Use a luz da Aula 24 para o brilho dos motores e dos tiros.",
],
arquivos=[("lib/nave.dart", r"""import 'dart:ui';

import 'package:flame/components.dart';

class Nave extends PositionComponent {
  static const velocidade = 260.0, velocidadeFoco = 110.0, raioHitbox = 3.0, cadencia = 0.08;
  final entrada = Vector2.zero();      // direção dos controles (-1 a 1)
  bool foco = false, atirando = false;
  double _recarga = 0;
  late Rect limite;                    // área da tela onde a nave pode ficar
  void Function(Vector2 origem)? atirar;

  @override
  void update(double dt) {
    // FAÇA: normaliza a entrada (diagonal não é mais rápida), aplica velocidade ou velocidadeFoco,
    //       prende position dentro de limite; cadência de tiro
  }

  /// Arraste relativo do dedo: a nave anda o mesmo deslocamento do dedo.
  void arrastar(Vector2 delta) {
    // FAÇA
  }
}
""")],
gabarito=[("update e arrastar", r"""  @override
  void update(double dt) {
    final dir = entrada.length2 > 1 ? entrada.normalized() : entrada;
    position += dir * (foco ? velocidadeFoco : velocidade) * dt;
    _prender();
    _recarga -= dt;
    if (atirando && _recarga <= 0) {
      _recarga = cadencia;
      atirar?.call(position + Vector2(0, -24));
    }
  }

  void arrastar(Vector2 delta) {
    position += delta;
    _prender();
  }

  void _prender() {
    position.x = position.x.clamp(limite.left, limite.right);
    position.y = position.y.clamp(limite.top, limite.bottom);
  }""")],
pronto=["A nave anda nas 8 direções sem ficar mais rápida na diagonal e respeita a tela", "O foco deixa a nave lenta e mostra a hitbox de 3 pixels", "O tiro tem cadência e o celular usa arraste relativo com tiro automático", "O fundo de 3 camadas rola sem emendas"],
quiz=[
("Por que a hitbox da nave é tão menor que o desenho?", ["Para ser possível desviar de padrões densos de balas", "Por erro de programação", "Para economizar memória"], 0,
 "É a regra que torna o gênero justo."),
("Como funciona o arraste relativo no celular?", ["A nave pula para baixo do dedo", "A nave anda o mesmo deslocamento do dedo, sem ficar escondida sob ele", "O dedo atira"], 1,
 "O dedo não cobre a nave e o controle fica preciso."),
("Como o fundo rola sem acabar?", ["Uma imagem enorme", "Cada camada é desenhada duas vezes e volta para cima ao sair da tela", "Gerando estrelas aleatórias sem parar"], 1,
 "Com o resto da divisão (%), a posição dá a volta."),
]
)

aula(
id=71, parte=16, titulo="Milhares de balas: reaproveitamento e colisão barata",
resumo="Por que criar e destruir um componente por bala trava o jogo, a piscina de objetos, um único componente que guarda todas as balas em listas e desenha com drawAtlas, e a colisão por círculos.",
usa=["Aulas 16, 26 e 70"],
teoria=r"""
<p>Um padrão de chefe pode ter 1.500 balas na tela. Se cada bala for um <code>SpriteComponent</code> com <code>CircleHitbox</code>, criado ao disparar e removido ao sair, o jogo engasga: são milhares de objetos alocados por segundo, o coletor de lixo do Dart para tudo de vez em quando, e o sistema de colisão compara pares demais.</p>
<h4>Piscina de objetos (pooling)</h4>
<p>Em vez de criar e destruir, guarda-se uma quantidade fixa de balas. Disparar = pegar uma bala inativa e reativar. Sair da tela = marcar como inativa. Nenhuma alocação durante o jogo.</p>
<h4>Melhor ainda: dados em listas</h4>
<p>Para balas, nem componentes por bala são necessários. Um único <code>CampoDeBalas</code> guarda tudo em listas paralelas (<code>Float32List</code> para x, y, vx, vy, e um tipo), atualiza num laço simples e desenha todas com <b>uma única chamada</b> <code>canvas.drawAtlas</code>, que recebe a folha de sprites e a lista de posições. É o mesmo truque dos motores profissionais.</p>
<table class="tab"><thead><tr><th>Abordagem</th><th>1.500 balas</th></tr></thead><tbody>
<tr><td>Um componente + hitbox por bala</td><td>quadros perdidos e engasgos</td></tr>
<tr><td>Piscina de componentes</td><td>melhor, mas colisão ainda pesa</td></tr>
<tr><td>Listas + drawAtlas + círculos</td><td>folga para muito mais</td></tr>
</tbody></table>
<p class="nota">A tabela é qualitativa: os números reais dependem do aparelho. Medir no celular da turma é parte do exercício.</p>
<h4>Colisão por círculos</h4>
<p>A nave é um círculo de 3 pixels e cada bala é um círculo. Colidem se <code>dx² + dy² &lt; (r1 + r2)²</code>. Para 1.500 balas contra 1 nave, são 1.500 contas por quadro: nada. Para os <b>tiros do jogador</b> contra inimigos, use a grade espacial da Aula 16.</p>
<h4>Remover sem buraco</h4>
<p>Ao desativar a bala <i>i</i>, copia-se a última bala ativa para a posição <i>i</i> e diminui-se a contagem. A lista fica sempre compacta, sem procurar espaços livres.</p>
""",
passos=[
"Meça: dispare 1.500 balas como componentes e anote o tempo de quadro no celular.",
"Crie <code>lib/balas.dart</code> com as listas paralelas.",
"FAÇA: complete disparar, atualizar (removendo as que saem da tela sem deixar buraco) e a colisão com a nave.",
"FAÇA: complete o desenho com uma única chamada <code>drawAtlas</code>.",
"Meça de novo com 1.500 e 5.000 balas e compare.",
"Mostre na tela, com F3, a quantidade de balas e o tempo de quadro.",
],
arquivos=[("lib/balas.dart", r"""import 'dart:typed_data';
import 'dart:ui';

import 'package:flame/components.dart';

class CampoDeBalas extends Component {
  CampoDeBalas(this.atlas, this.recortes, {this.capacidade = 6000});
  final Image atlas;
  final List<Rect> recortes;             // um recorte da folha por tipo de bala
  final int capacidade;
  late final x = Float32List(capacidade), y = Float32List(capacidade);
  late final vx = Float32List(capacidade), vy = Float32List(capacidade);
  late final tipo = Uint8List(capacidade);
  int ativas = 0;
  Rect area = const Rect.fromLTWH(0, 0, 360, 640);

  void disparar(double px, double py, double pvx, double pvy, int t) {
    // FAÇA: se couber, escreve na posição 'ativas' e incrementa
  }

  /// Avança as balas; devolve true se alguma tocou o círculo (nx, ny, raio).
  bool atualizar(double dt, double nx, double ny, double raio) {
    // FAÇA: move; remove as que saíram de area (copiando a última para i); testa colisão (raio da bala = 4)
    return false;
  }

  @override
  void render(Canvas canvas) {
    // FAÇA: monte RSTransform.fromComponents para cada bala e chame canvas.drawAtlas
  }
}
""")],
gabarito=[("disparar, atualizar e render", r"""  void disparar(double px, double py, double pvx, double pvy, int t) {
    if (ativas >= capacidade) return;
    x[ativas] = px; y[ativas] = py; vx[ativas] = pvx; vy[ativas] = pvy; tipo[ativas] = t;
    ativas++;
  }

  bool atualizar(double dt, double nx, double ny, double raio) {
    var acertou = false;
    final r2 = (raio + 4) * (raio + 4);
    var i = 0;
    while (i < ativas) {
      x[i] += vx[i] * dt;
      y[i] += vy[i] * dt;
      if (!area.inflate(16).contains(Offset(x[i], y[i]))) {
        ativas--;                                  // copia a última para cá
        x[i] = x[ativas]; y[i] = y[ativas]; vx[i] = vx[ativas]; vy[i] = vy[ativas]; tipo[i] = tipo[ativas];
        continue;                                  // não avança i: a bala copiada ainda não foi movida
      }
      final dx = x[i] - nx, dy = y[i] - ny;
      if (dx * dx + dy * dy < r2) acertou = true;
      i++;
    }
    return acertou;
  }

  @override
  void render(Canvas canvas) {
    final transf = <RSTransform>[], rects = <Rect>[];
    for (var i = 0; i < ativas; i++) {
      final r = recortes[tipo[i]];
      transf.add(RSTransform.fromComponents(rotation: 0, scale: 1,
          anchorX: r.width / 2, anchorY: r.height / 2, translateX: x[i], translateY: y[i]));
      rects.add(r);
    }
    canvas.drawAtlas(atlas, transf, rects, null, null, null, Paint());
  }
// Atenção: a bala copiada é movida duas vezes neste quadro? Não: 'continue' sem i++ faz ela ser processada
// agora, e ela ainda não tinha sido movida, porque vinha do fim da lista.""")],
pronto=["A medida com componentes por bala foi anotada", "O campo de balas guarda tudo em listas e remove sem deixar buraco", "Todas as balas são desenhadas com uma única chamada drawAtlas", "O jogo aguenta milhares de balas e o F3 mostra a contagem"],
quiz=[
("Por que criar e destruir um componente por bala causa engasgos?", ["Muitas alocações acionam o coletor de lixo, e a colisão compara pares demais", "Porque balas são pesadas de desenhar", "Porque o Dart não tem listas"], 0,
 "Alocação constante e colisão genérica são o gargalo."),
("O que faz drawAtlas?", ["Desenha muitos recortes de uma imagem numa única chamada", "Carrega um atlas de mapas", "Desenha texto"], 0,
 "Uma chamada para todas as balas."),
("Como remover uma bala da lista sem deixar buraco?", ["Copiar a última bala ativa para a posição dela e diminuir a contagem", "Apagar e mover todas uma posição", "Deixar o buraco"], 0,
 "A lista continua compacta e a remoção é instantânea."),
]
)

aula(
id=72, parte=16, titulo="Padrões de balas: matemática que vira dança",
resumo="Leque, anel, espiral, mira no jogador e ondas com seno e cosseno; emissores combináveis descritos como dados; e como criar padrões que são difíceis mas legíveis.",
usa=["Aulas 3 e 71"],
teoria=r"""
<p>Os padrões de bala são o coração do gênero, e são pura trigonometria: uma bala com ângulo <i>θ</i> e velocidade <i>v</i> tem <code>vx = cos(θ)·v</code> e <code>vy = sin(θ)·v</code>. Variar <i>θ</i> com regras simples gera desenhos lindos.</p>
<table class="tab"><thead><tr><th>Padrão</th><th>Regra</th></tr></thead><tbody>
<tr><td>Anel</td><td>N balas com θ = i · 2π/N</td></tr>
<tr><td>Leque</td><td>N balas espalhadas num arco em torno de uma direção</td></tr>
<tr><td>Mira</td><td>θ = atan2(nave − emissor)</td></tr>
<tr><td>Espiral</td><td>a cada disparo, θ += um passo fixo</td></tr>
<tr><td>Flor</td><td>dois anéis girando em sentidos opostos</td></tr>
<tr><td>Onda</td><td>θ base + amplitude · sin(tempo · frequência)</td></tr>
</tbody></table>
<h4>Emissores como dados</h4>
<p>Um <b>emissor</b> é um conjunto de parâmetros: quantas balas por disparo, abertura do arco, ângulo inicial, giro por disparo, intervalo, velocidade, mirar ou não. Combinando emissores, um inimigo ganha um padrão novo sem uma linha de código nova:</p>
<pre data-lang="json">{ "balas": 5, "abertura": 60, "angulo": 90, "giro": 0, "intervalo": 0.6, "velocidade": 140, "mirar": true }</pre>
<h4>Difícil, mas legível</h4>
<ul>
<li><b>Contraste:</b> balas com contorno claro e núcleo forte, sempre por cima de tudo; o fundo fica escuro e calmo.</li>
<li><b>Aviso:</b> antes de um padrão forte, o emissor brilha por meio segundo.</li>
<li><b>Caminho:</b> todo padrão denso precisa ter um caminho possível; o modo foco existe para ele.</li>
<li><b>Velocidades:</b> balas lentas e densas, ou rápidas e esparsas. Densas e rápidas ao mesmo tempo é injusto.</li>
</ul>
<p class="nota">Monte com a turma um "laboratório de padrões": uma tela com controles deslizantes para cada parâmetro do emissor, mostrando o resultado ao vivo e copiando o JSON. É a melhor forma de entender seno e cosseno que existe.</p>
""",
passos=[
"Crie <code>lib/emissor.dart</code> com os parâmetros do emissor.",
"FAÇA: complete o disparo com abertura, giro acumulado e mira na nave.",
"Monte os padrões da tabela só mudando parâmetros.",
"FAÇA: acrescente a onda (seno) ao ângulo base.",
"Crie o laboratório de padrões com sliders do Flutter e o botão Copiar JSON.",
"Acrescente o brilho de aviso antes dos padrões fortes.",
],
arquivos=[("lib/emissor.dart", r"""import 'dart:math';

import 'balas.dart';

class Emissor {
  Emissor({this.balas = 1, this.abertura = 0, this.angulo = 90, this.giro = 0, this.intervalo = 0.5,
      this.velocidade = 140, this.mirar = false, this.ondaAmplitude = 0, this.ondaFrequencia = 0, this.tipo = 0});
  final int balas, tipo;
  final double abertura, angulo, giro, intervalo, velocidade, ondaAmplitude, ondaFrequencia;   // graus
  final bool mirar;
  double _t = 0, _recarga = 0, _giroAcumulado = 0;

  void update(double dt, double ex, double ey, double nx, double ny, CampoDeBalas campo) {
    _t += dt;
    _recarga -= dt;
    if (_recarga > 0) return;
    _recarga += intervalo;
    // FAÇA: base = mirar ? atan2(ny - ey, nx - ex) : rad(angulo);
    //       base += rad(_giroAcumulado) + rad(ondaAmplitude) * sin(_t * ondaFrequencia);
    //       com 1 bala: só a base; com N: espalha de base - abertura/2 até base + abertura/2
    //       (se abertura >= 360, distribui sem repetir a primeira e a última)
    //       _giroAcumulado += giro
  }
}

double rad(double g) => g * pi / 180;
""")],
gabarito=[("Emissor.update (disparo)", r"""    var base = mirar ? atan2(ny - ey, nx - ex) : rad(angulo);
    base += rad(_giroAcumulado) + rad(ondaAmplitude) * sin(_t * ondaFrequencia);
    final ab = rad(abertura);
    for (var i = 0; i < balas; i++) {
      double a;
      if (balas == 1) {
        a = base;
      } else if (abertura >= 360) {
        a = base + i * 2 * pi / balas;                 // anel: não repete a primeira na última
      } else {
        a = base - ab / 2 + ab * i / (balas - 1);       // leque
      }
      campo.disparar(ex, ey, cos(a) * velocidade, sin(a) * velocidade, tipo);
    }
    _giroAcumulado += giro;
// Espiral: Emissor(balas: 1, giro: 13, intervalo: 0.03)
// Flor: dois emissores de anel (balas 12, abertura 360) com giro 7 e -7""")],
pronto=["Anel, leque, mira e espiral saem do mesmo emissor mudando parâmetros", "A onda com seno funciona", "O laboratório de padrões mostra o resultado ao vivo e copia o JSON", "Os padrões fortes avisam antes e sempre têm caminho"],
quiz=[
("Uma bala com ângulo θ e velocidade v tem velocidade horizontal...", ["sin(θ)·v", "cos(θ)·v", "θ·v"], 1,
 "vx = cos(θ)·v e vy = sin(θ)·v."),
("Como se faz uma espiral?", ["Somando um passo fixo ao ângulo a cada disparo", "Sorteando ângulos", "Com balas mais rápidas"], 0,
 "O giro acumulado faz cada disparo sair um pouco mais girado."),
("O que torna um padrão denso justo?", ["Balas rápidas e densas", "Contraste, aviso antes e sempre um caminho possível", "Fundo colorido e agitado"], 1,
 "Difícil sim, ilegível não."),
]
)

aula(
id=73, parte=16, titulo="Fases roteirizadas, formações e power-ups",
resumo="A fase como uma linha do tempo de eventos, inimigos que voam em formação por curvas de Bézier, itens que melhoram o tiro e a regra de perder parte deles ao ser atingido.",
usa=["Aulas 72 e 49"],
teoria=r"""
<p>Diferente do roguelike, uma fase de nave é <b>roteirizada</b>: os mesmos inimigos aparecem nos mesmos momentos, e o jogador melhora decorando a fase. A fase é uma lista de eventos com horário.</p>
<pre data-lang="json">[ { "t": 2.0, "formacao": "v", "inimigo": "gato_disco", "caminho": "curva_esquerda" },
  { "t": 6.5, "formacao": "linha", "inimigo": "gato_disco", "caminho": "reto" },
  { "t": 14.0, "texto": "Cuidado: asteroides!" },
  { "t": 60.0, "chefe": "gato_mae" } ]</pre>
<h4>Curvas de Bézier</h4>
<p>Inimigos entram em curvas suaves. Uma curva de Bézier cúbica tem 4 pontos: começo, dois de controle e fim. A posição no tempo <i>t</i> (de 0 a 1) é:</p>
<pre data-lang="dart">B(t) = (1-t)³·P0 + 3(1-t)²t·P1 + 3(1-t)t²·P2 + t³·P3</pre>
<p>Uma <b>formação</b> é a mesma curva para vários inimigos, cada um com um atraso e um deslocamento: em "V", o do meio sai primeiro e os laterais um pouco depois e para os lados. O caminho pode ser desenhado no Ateliê de Mapas como pontos de controle.</p>
<h4>Velocidade constante na curva</h4>
<p>Avançar <i>t</i> igualmente não dá velocidade constante: a curva tem trechos esticados. Solução prática: pré-calcular 50 pontos da curva e o comprimento acumulado (como a polilinha da Aula 65) e andar por distância.</p>
<h4>Power-ups</h4>
<ul>
<li><b>Osso azul:</b> sobe o nível do tiro (1 a 4: um tiro, dois paralelos, três em leque, cinco com dois mísseis guiados).</li>
<li><b>Estrela:</b> uma bomba extra (limpa as balas da tela, Aula 74).</li>
<li><b>Coração:</b> uma vida, raro.</li>
</ul>
<p>Ser atingido derruba um nível de tiro, que cai como item recuperável por alguns segundos. Isso pune o erro sem tirar tudo do jogador.</p>
<p class="nota">A linha do tempo com o tempo da fase também facilita depurar: um atalho de teclado pula para qualquer segundo da fase, e o professor mostra o chefe sem jogar a fase inteira.</p>
""",
passos=[
"Escreva a fase 1 como JSON de eventos com horário.",
"FAÇA: complete o leitor de fase que dispara os eventos quando o tempo chega.",
"FAÇA: complete a curva de Bézier com pré-cálculo por distância.",
"Monte as formações em V, linha e círculo com atraso e deslocamento por inimigo.",
"Crie os 4 níveis de tiro, os power-ups e a queda de um nível ao ser atingido.",
"Crie o atalho para pular para um segundo da fase.",
],
arquivos=[("lib/bezier.dart", r"""import 'package:flame/components.dart';

class CurvaBezier {
  CurvaBezier(this.p0, this.p1, this.p2, this.p3, {int amostras = 50}) {
    // FAÇA: pré-calcula 'amostras + 1' pontos com t de 0 a 1 e os comprimentos acumulados
  }
  final Vector2 p0, p1, p2, p3;
  final pontos = <Vector2>[];
  final acumulado = <double>[];
  double get comprimento => acumulado.last;

  Vector2 em(double t) {
    final u = 1 - t;
    return p0 * (u * u * u) + p1 * (3 * u * u * t) + p2 * (3 * u * t * t) + p3 * (t * t * t);
  }

  /// Posição a [d] pixels do começo, com velocidade constante.
  Vector2 porDistancia(double d) {
    // FAÇA: acha o par de amostras em que d cai e interpola
    return p0.clone();
  }
}
""")],
gabarito=[("construtor e porDistancia", r"""  CurvaBezier(this.p0, this.p1, this.p2, this.p3, {int amostras = 50}) {
    var soma = 0.0;
    for (var i = 0; i <= amostras; i++) {
      final p = em(i / amostras);
      if (pontos.isNotEmpty) soma += pontos.last.distanceTo(p);
      pontos.add(p);
      acumulado.add(soma);
    }
  }

  Vector2 porDistancia(double d) {
    if (d <= 0) return pontos.first.clone();
    if (d >= comprimento) return pontos.last.clone();
    var i = 1;
    while (acumulado[i] < d) {
      i++;
    }
    final trecho = acumulado[i] - acumulado[i - 1];
    final t = trecho == 0 ? 0.0 : (d - acumulado[i - 1]) / trecho;
    return pontos[i - 1] + (pontos[i] - pontos[i - 1]) * t;
  }
// Formação em V: para o inimigo k, atraso = |k - meio| * 0.25 e deslocamento x = (k - meio) * 36.""")],
pronto=["A fase vem de JSON e os eventos disparam no horário", "Os inimigos voam por curvas de Bézier com velocidade constante", "As formações em V, linha e círculo funcionam", "Os 4 níveis de tiro, os power-ups e a perda de um nível ao ser atingido funcionam"],
quiz=[
("Por que uma fase de nave é roteirizada?", ["Para o jogador melhorar aprendendo a fase", "Porque não dá para gerar fases", "Para o jogo ser mais curto"], 0,
 "Decorar e dominar a fase faz parte do gênero."),
("Avançar t igualmente numa Bézier dá velocidade constante?", ["Sim, sempre", "Não: é preciso andar por distância usando pontos pré-calculados", "Só em linha reta"], 1,
 "Trechos esticados da curva seriam percorridos mais rápido."),
("Por que perder só um nível de tiro ao ser atingido?", ["Pune o erro sem tirar tudo, e o item pode ser recuperado", "Por limite técnico", "Para o jogo acabar logo"], 0,
 "Punição proporcional mantém o jogador motivado."),
]
)

aula(
id=74, parte=16, titulo="Chefe em fases, raspar balas e placar",
resumo="Um chefe com fases por vida e padrões novos em cada uma, a bomba que limpa a tela, pontos por raspar balas, multiplicador, tremor de tela e o placar da turma.",
usa=["Aulas 26, 33, 72 e 73"],
teoria=r"""
<p>O chefe, a <b>Gata-Mãe</b>, é a prova final de tudo que o jogador aprendeu na fase.</p>
<h4>Fases por vida</h4>
<table class="tab"><thead><tr><th>Vida</th><th>Fase</th><th>Padrões</th></tr></thead><tbody>
<tr><td>100% a 70%</td><td>1</td><td>leques mirados e anéis lentos</td></tr>
<tr><td>70% a 35%</td><td>2</td><td>espiral dupla e filhotes em formação</td></tr>
<tr><td>35% a 0%</td><td>3, desesperada</td><td>flor rápida e mira a cada 1 s</td></tr>
</tbody></table>
<p>Na troca de fase, todas as balas viram pontos (somem com um brilho), o chefe fica invulnerável por 2 segundos e muda de cor. É uma pausa para respirar e um aviso claro de que vem coisa nova. É uma máquina de estados (Aula 33).</p>
<h4>A bomba</h4>
<p>O jogador começa com 3 bombas. Usar uma limpa todas as balas inimigas, causa dano a todos os inimigos e dá 2 segundos de invulnerabilidade. Com as listas da Aula 71, limpar a tela é <code>ativas = 0</code>. Ao levar dano com uma bomba disponível, há meio segundo para usá-la ("bomba de pânico"): perdoa reflexos lentos.</p>
<h4>Raspar (graze)</h4>
<p>Passar <b>perto</b> de uma bala, sem tocar a hitbox, dá pontos e enche o multiplicador. Isso convida o jogador a se arriscar perto das balas, e só é possível por causa da hitbox pequena. Cada bala só pode ser raspada uma vez (um bit marcado nela).</p>
<h4>Multiplicador e placar</h4>
<ul>
<li>Pontos de abate × multiplicador (1 a 8). Raspar e abater em sequência sobem o multiplicador; ser atingido zera.</li>
<li>Bombas não usadas e vidas sobrando no fim da fase viram bônus.</li>
<li>O placar salva nome, pontos e semente; com a fase roteirizada, todos jogam exatamente a mesma partida.</li>
</ul>
<h4>Tremor e impacto</h4>
<p>Tremor de tela curto ao levar dano, ao usar bomba e ao destruir o chefe; congelamento de 3 quadros (hit stop, Aula 31) no golpe final. Com moderação: o jogador precisa enxergar as balas.</p>
<p class="nota">Ofereça uma opção de acessibilidade para desligar o tremor e diminuir o brilho das explosões. Jogos de nave piscam muito.</p>
""",
passos=[
"FAÇA: complete a máquina de estados do chefe com as três fases por vida e a transição.",
"Crie a bomba (limpa balas, dano em todos, invulnerabilidade) e a bomba de pânico.",
"FAÇA: complete o raspar com uma marca por bala e o multiplicador.",
"Acrescente tremor de tela e hit stop no golpe final, com opção para desligar.",
"Monte a tela de resultado com bônus e o placar da turma.",
"Jogue a fase inteira e ajuste os padrões do chefe para serem difíceis mas justos.",
],
arquivos=[("lib/chefe.dart", r"""import 'emissor.dart';

enum FaseChefe { fase1, transicao, fase2, fase3, derrotado }

class Chefe {
  Chefe(this.vidaMax, this.emissores) : vida = vidaMax;
  final int vidaMax;
  final Map<FaseChefe, List<Emissor>> emissores;
  int vida;
  FaseChefe fase = FaseChefe.fase1;
  FaseChefe? _proxima;
  double _tTransicao = 0;
  void Function()? limparBalas;

  bool get invulneravel => fase == FaseChefe.transicao;

  void levarDano(int d) {
    // FAÇA: ignora se invulnerável; desconta; se cruzou 70% ou 35%, entra em transição para a fase seguinte;
    //       se chegou a 0, derrotado (e limpa as balas)
  }

  void update(double dt) {
    // FAÇA: na transição, conta 2 s e vai para _proxima
  }

  List<Emissor> get emissoresAtivos => emissores[fase] ?? const [];
}
"""), ("lib/raspar.dart", r"""import 'balas.dart';

// No CampoDeBalas, acrescente: late final raspada = Uint8List(capacidade);  (zere ao disparar)

/// Confere raspões: balas a menos de [raioRaspar] da nave, ainda não raspadas.
int contarRaspoes(CampoDeBalas c, double nx, double ny, double raioRaspar) {
  // FAÇA
  return 0;
}
""")],
gabarito=[("levarDano, update e contarRaspoes", r"""  void levarDano(int d) {
    if (invulneravel || fase == FaseChefe.derrotado) return;
    final antes = vida / vidaMax;
    vida = (vida - d).clamp(0, vidaMax);
    final agora = vida / vidaMax;
    if (vida == 0) {
      fase = FaseChefe.derrotado;
      limparBalas?.call();
    } else if (antes > 0.7 && agora <= 0.7) {
      _entrar(FaseChefe.fase2);
    } else if (antes > 0.35 && agora <= 0.35) {
      _entrar(FaseChefe.fase3);
    }
  }

  void _entrar(FaseChefe f) {
    _proxima = f;
    fase = FaseChefe.transicao;
    _tTransicao = 0;
    limparBalas?.call();
  }

  void update(double dt) {
    if (fase != FaseChefe.transicao) return;
    _tTransicao += dt;
    if (_tTransicao >= 2) fase = _proxima!;
  }

int contarRaspoes(CampoDeBalas c, double nx, double ny, double raioRaspar) {
  var n = 0;
  final r2 = raioRaspar * raioRaspar;
  for (var i = 0; i < c.ativas; i++) {
    if (c.raspada[i] == 1) continue;
    final dx = c.x[i] - nx, dy = c.y[i] - ny;
    if (dx * dx + dy * dy < r2) {
      c.raspada[i] = 1;
      n++;
    }
  }
  return n;
}
// Lembre de copiar raspada[] junto com x, y, vx, vy ao remover uma bala no CampoDeBalas.""")],
pronto=["O chefe muda de padrão em 70% e 35% com transição invulnerável", "A bomba limpa a tela e a bomba de pânico perdoa reflexos lentos", "Raspar dá pontos uma vez por bala e o multiplicador sobe e zera certo", "Tremor e hit stop funcionam e podem ser desligados, e o placar da turma salva"],
quiz=[
("Por que limpar as balas na troca de fase do chefe?", ["Dá uma pausa e avisa claramente que vem um padrão novo", "Para facilitar o jogo de vez", "Por limite de memória"], 0,
 "Respiro e sinalização ao mesmo tempo."),
("O que é raspar (graze)?", ["Encostar na hitbox", "Passar perto de uma bala sem ser atingido, ganhando pontos", "Usar a bomba"], 1,
 "Recompensa o risco calculado."),
("Por que oferecer opção de desligar o tremor de tela?", ["Acessibilidade: tremor e brilho forte incomodam algumas pessoas", "Porque o tremor é um bug", "Para economizar bateria"], 0,
 "Jogos de nave piscam e tremem muito."),
]
)
