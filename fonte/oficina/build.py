import base64, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import aulas_p1p2
import aulas_p3p4  # aulas 9-15
import aulas_p5p6  # aulas 16-23 e 29
import aulas_p7  # aulas 24-29
import aulas_p8  # aulas 30-34
import aulas_p9  # aulas 35-39
import aulas_p10  # aulas 40-44
import aulas_p11  # aulas 45-49
import aulas_p12  # aulas 50-54
import aulas_p13  # aulas 55-59
import aulas_p14  # aulas 60-64
import aulas_p15  # aulas 65-69
import aulas_p16  # aulas 70-74
import aulas_p17  # aulas 75-79
import aulas_p18  # aulas 80-84
from aulas_p1p2 import AULAS
import modelos  # arquivos prontos que completam as aulas
modelos.aplicar()

AQUI = os.path.dirname(os.path.abspath(__file__))

PARTES = [
    {"n": 1, "nome": "Do simulador ao projeto real", "desc": "Projeto Flutter de verdade, ciclo de vida dos componentes, o caramelo jogável e a câmera."},
    {"n": 2, "nome": "Arquitetura que escala", "desc": "Entidades e comportamentos, estado com Cubit, interface em Flutter e testes automáticos."},
    {"n": 3, "nome": "Acabamento de produto", "desc": "Shaders, áudio, game feel no código e desempenho medido."},
    {"n": 4, "nome": "Lançar o jogo", "desc": "Publicação na web e no Android, recordes, conquistas e ranking."},
    {"n": 5, "nome": "Segundo jogo: aventura top-down", "desc": "Um núcleo comum para os três jogos e o Caramelo no Bairro: mapa do Tiled, gatos que perseguem com A*, diálogos e missão."},
    {"n": 6, "nome": "Terceiro jogo: roguelike", "desc": "Caramelo na Masmorra: salas geradas com semente, hordas com pool de objetos, upgrades e desafio diário."},
    {"n": 7, "nome": "Acabamento visual", "desc": "Iluminação 2D, profundidade e sombras, brilho e cor, sprites e blocos no Ateliê, fases no Ateliê de Mapas e a migração para 48×48."},
    {"n": 8, "nome": "Quarto jogo: luta 2D", "desc": "Caramelo Fighter: passo fixo, dados por quadro, áreas de golpe e de dano, comandos especiais e combos, rounds e um oponente controlado pelo computador."},
    {"n": 9, "nome": "Quinto jogo: beat ’em up", "desc": "Briga no Bairro: chão em profundidade, cadeia de golpes, bandos que cercam e atacam na vez, trava de câmera, chefe, cooperativo e pontuação."},
    {"n": 10, "nome": "Sexto jogo: metroidvania", "desc": "Caramelo nos Túneis: salas interligadas, habilidades que abrem caminhos (com verificador do mundo), mapa que se revela, salvamento, atalhos, segredos e chefes de área."},
    {"n": 11, "nome": "Sétimo jogo: corrida", "desc": "Caramelo Kart: física arcade com derrapagem, voltas e checkpoints, fantasma da melhor volta, adversários pela linha ideal, pista falsa em 3D, turbo, itens e campeonato."},
    {"n": 12, "nome": "Oitavo jogo: RPG de turnos", "desc": "A Lenda do Caramelo: exploração e batalha por turnos, fórmulas e elementos, habilidades e estados, inimigos com estratégia, níveis, equipamentos e equilíbrio por simulação."},
    {"n": 13, "nome": "Nono jogo: cartas", "desc": "As Cartas do Caramelo: montar baralho em Flutter puro, mão em leque e arrastar, fila de efeitos, inimigos com intenções, relíquias, mapa de caminhos e equilíbrio por simulação."},
    {"n": 14, "nome": "Décimo jogo: fazendinha", "desc": "O Sítio do Caramelo: relógio e estações, horta com plantio e rega, inventário e baús, economia com loja e máquinas, e vizinhos com agenda, amizade e diálogos."},
    {"n": 15, "nome": "Décimo primeiro jogo: tower defense", "desc": "Caramelo Defende o Quintal: caminho e ondas, torres com alcance e alvo, labirinto feito pelo jogador com campo de fluxo, economia e tipos de dano, ondas geradas e equilibradas por simulação."},
    {"n": 16, "nome": "Décimo segundo jogo: nave", "desc": "Caramelo no Espaço: nave precisa com hitbox mínima, milhares de balas com drawAtlas, padrões com seno e cosseno, fases roteirizadas com Bézier e chefe em fases."},
    {"n": 17, "nome": "Décimo terceiro jogo: puzzle", "desc": "Caramelo Quebra-Cabeça: match-3 com cascatas e peças especiais, empurra-caixas com desfazer, resolvedor e gerador de fases por busca, mapa de fases e editor."},
    {"n": 18, "nome": "Décimo quarto jogo: tática por turnos", "desc": "Táticas do Caramelo: grade com terreno e Dijkstra, linha de visão e previsão de combate, turnos com comandos e replay, IA que avalia jogadas e névoa de guerra."},
    {"n": 19, "nome": "Projeto final: os três num só", "desc": "O bairro como mapa central, com portais para as fases de plataforma e para a masmorra."},
]

PUBSPEC = """name: caramelo_corre
description: Jogo de plataforma da Oficina Flutter 3.
publish_to: 'none'
version: 1.0.0+1

environment:
  sdk: ^3.5.0

dependencies:
  flutter:
    sdk: flutter
  flame: any

dev_dependencies:
  flutter_test:
    sdk: flutter
  flutter_lints: any

flutter:
  uses-material-design: true
  assets:
    - assets/images/
"""

MAIN = """import 'package:flame/game.dart';
import 'package:flutter/widgets.dart';

import 'caramelo_game.dart';

void main() {
  runApp(GameWidget(game: CarameloGame()));
}
"""

GAME = AULAS[0]["arquivos"][0][1]

README = """# Caramelo Corre

Projeto inicial da Oficina Flutter 3 (Flame de verdade).

## Primeiros passos

1. Instale o Flutter SDK e rode `flutter doctor`.
2. Dentro desta pasta, gere as plataformas:

       flutter create --platforms=web,android .

3. Baixe os pacotes e rode no Chrome:

       flutter pub get
       flutter run -d chrome

As versões dos pacotes estão como `any` no pubspec.yaml: o `flutter pub get`
escolhe as mais novas compatíveis com o seu Flutter. Para fixar as versões,
rode `flutter pub add flame` (ele escreve a versão exata).

## Sprites

Os sprites em `assets/images/` são os mesmos da Oficina Flutter 2
(o vira-lata caramelo, ossos, gato, pombo, céu e cenário), em quadros de 16×16.

## Créditos de som

(Anote aqui a origem e a licença dos sons que você usar na Aula 10.)
"""

GITIGNORE = """.dart_tool/
.packages
build/
.flutter-plugins
.flutter-plugins-dependencies
*.iml
.idea/
android/key.properties
*.jks
"""

ANALYSIS = "include: package:flutter_lints/flutter.yaml\n"

PROJETO = [
    ["pubspec.yaml", PUBSPEC],
    ["lib/main.dart", MAIN],
    ["lib/caramelo_game.dart", GAME],
    ["README.md", README],
    [".gitignore", GITIGNORE],
    ["analysis_options.yaml", ANALYSIS],
]

sprites = {}
for f in sorted(os.listdir(os.path.join(AQUI, "sprites"))):
    if f.endswith(".png"):
        with open(os.path.join(AQUI, "sprites", f), "rb") as fh:
            sprites[f[:-4]] = base64.b64encode(fh.read()).decode()

aulas = []
for a in sorted(AULAS, key=lambda x: x['id']):
    aulas.append({
        "id": a["id"], "parte": a["parte"], "titulo": a["titulo"], "resumo": a["resumo"],
        "usa": a["usa"], "teoria": a["teoria"].strip(), "passos": a["passos"],
        "arquivos": [list(x) for x in a["arquivos"]], "gabarito": [list(x) for x in a["gabarito"]],
        "pronto": a["pronto"], "quiz": [list(q) for q in a["quiz"]], "baixar": a.get("baixar"),
    })
assert [a["id"] for a in aulas] == list(range(1, 86)), [a["id"] for a in aulas]

sprites48 = {}
for f in sorted(os.listdir(os.path.join(AQUI, "sprites48"))):
    if f.endswith(".png"):
        with open(os.path.join(AQUI, "sprites48", f), "rb") as fh:
            sprites48[f[:-4]] = base64.b64encode(fh.read()).decode()

arte48 = {}
for f in sorted(os.listdir(os.path.join(AQUI, "arte"))):
    if f.endswith(".png"):
        with open(os.path.join(AQUI, "arte", f), "rb") as fh:
            arte48[f[:-4]] = base64.b64encode(fh.read()).decode()

dados = json.dumps({"aulas": aulas, "partes": PARTES, "projeto": PROJETO, "sprites": sprites, "sprites48": sprites48}, ensure_ascii=False)
dados = dados.replace("</", "<\\/").replace("<!--", "<\\!--")

with open(os.path.join(AQUI, "template.html"), encoding="utf-8") as fh:
    html = fh.read().replace("__DADOS__", dados)
SAIDA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, "index.html")
with open(SAIDA, "w", encoding="utf-8") as fh:
    fh.write(html)
print("ok", len(html), "bytes")
