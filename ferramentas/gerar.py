"""Gera tudo o que o repositório publica a partir de fonte/.

    python3 ferramentas/gerar.py

Saídas:
  site/                       Oficina, Ateliê de Sprites e Ateliê de Mapas (Vercel publica esta pasta)
  projeto_inicial/            o projeto Caramelo Corre da Aula 1
  aulas/NN-titulo/            enunciado, arquivos do exercício e gabarito de cada aula
  verificacao/                pacote Flutter com o código Dart de todas as aulas, para o flutter analyze
"""
import base64, contextlib, html, io, json, os, re, shutil, subprocess, sys, unicodedata

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTE = os.path.join(RAIZ, "fonte")
SITE = os.path.join(RAIZ, "site")

# Endereços dos Ateliês dentro do Claude, trocados pelos caminhos do site publicado.
LINKS = {
    "https://claude.ai/artifact/6pjEZXtJ4KGoUDuiYbRshS": "atelie-sprites/",
    "https://claude.ai/artifact/2aNGpoADLJKoHHPBZN6LnZ": "atelie-mapas/",
}

# Pacotes que aparecem nos imports das aulas como "o projeto do aluno".
PACOTES_DO_ALUNO = ["caramelo_corre", "caramelo_masmorra", "caramelo_fighter", "briga_no_bairro", "lenda_do_caramelo", "caramelo_bairro", "caramelo_nos_tuneis"]


def slug(s):
    s = unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:50].strip("-")


def texto(h):
    """HTML simples das aulas para Markdown legível."""
    h = re.sub(r"<pre[^>]*>(.*?)</pre>", lambda m: "\n```\n" + m.group(1) + "\n```\n", h, flags=re.S)
    h = re.sub(r"<h4>(.*?)</h4>", r"\n#### \1\n", h)
    h = re.sub(r"<li>", "- ", h)
    h = re.sub(r"</(p|li|tr|ul|ol|table)>", "\n", h)
    h = re.sub(r"</t[dh]>", " | ", h)
    h = re.sub(r"<(b|strong)>(.*?)</\1>", r"**\2**", h)
    h = re.sub(r"<code>(.*?)</code>", r"`\1`", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = html.unescape(h)
    return re.sub(r"\n{3,}", "\n\n", h).strip()


def carregar_oficina():
    sys.path.insert(0, os.path.join(FONTE, "oficina"))
    with contextlib.redirect_stdout(io.StringIO()):
        import build  # noqa: E402  (gera fonte/oficina/index.html como efeito colateral)
    os.remove(os.path.join(FONTE, "oficina", "index.html"))
    return build


def gerar_site(build):
    if os.path.exists(SITE):
        shutil.rmtree(SITE)
    os.makedirs(SITE)
    subprocess.run([sys.executable, os.path.join(FONTE, "oficina", "build.py"), os.path.join(SITE, "index.html")],
                   check=True, stdout=subprocess.DEVNULL)
    pagina = open(os.path.join(SITE, "index.html"), encoding="utf-8").read()
    for de, para in LINKS.items():
        pagina = pagina.replace(de, para)
    open(os.path.join(SITE, "index.html"), "w", encoding="utf-8").write(pagina)

    def atelie(pasta, trocas):
        t = open(os.path.join(FONTE, pasta, "template.html"), encoding="utf-8").read()
        for marca, arq in trocas.items():
            t = t.replace(marca, open(os.path.join(FONTE, pasta, arq), encoding="utf-8").read().strip())
        os.makedirs(os.path.join(SITE, pasta))
        open(os.path.join(SITE, pasta, "index.html"), "w", encoding="utf-8").write(t)

    atelie("atelie-sprites", {"__BIB__": "biblioteca.json", "__PALETA__": "paleta.json"})
    atelie("atelie-mapas", {"__LIB__": "lib.json"})


def gerar_projeto_inicial(build):
    destino = os.path.join(RAIZ, "projeto_inicial")
    if os.path.exists(destino):
        shutil.rmtree(destino)
    for nome, conteudo in build.PROJETO:
        caminho = os.path.join(destino, nome)
        os.makedirs(os.path.dirname(caminho), exist_ok=True)
        open(caminho, "w", encoding="utf-8").write(conteudo)
    shutil.copytree(os.path.join(FONTE, "oficina", "sprites"), os.path.join(destino, "assets", "images"))


def caminho_dart(nome):
    """Caminho de um arquivo .dart completo da aula, sem o nome do projeto na frente.

    'lib/x.dart' -> 'lib/x.dart'; 'caramelo_bairro/lib/x.dart' -> 'lib/x.dart';
    'core_game/lib/src/x.dart' -> 'core/src/x.dart' (o pacote compartilhado);
    'lib/x.dart (trecho)' -> None (é só um pedaço de arquivo).
    """
    m = re.fullmatch(r"(?:([a-z_]+)/)?((?:lib|test)/[\w/]+\.dart)", nome.strip())
    if not m:
        return None
    proj, cam = m.groups()
    if proj == "core_game":
        return "core/" + cam.split("/", 1)[1] if cam.startswith("lib/") else None
    return cam


def gerar_aulas(build):
    destino = os.path.join(RAIZ, "aulas")
    if os.path.exists(destino):
        shutil.rmtree(destino)
    partes = {p["n"]: p["nome"] for p in build.PARTES}
    indice = ["# Aulas\n", "Cada pasta tem o enunciado (README.md), os arquivos do exercício e o gabarito.\n"]
    parte_atual = None
    for a in build.aulas:
        pasta = f"{a['id']:02d}-{slug(a['titulo'])}"
        base = os.path.join(destino, pasta)
        os.makedirs(base)
        if a["parte"] != parte_atual:
            parte_atual = a["parte"]
            indice.append(f"\n## Parte {parte_atual} · {partes[parte_atual]}\n")
        indice.append(f"- [Aula {a['id']} · {a['titulo']}]({pasta}/README.md)")

        md = [f"# Aula {a['id']} · {a['titulo']}\n", f"_{a['resumo']}_\n",
              f"Usa: {', '.join(a['usa'])}\n" if a["usa"] else "",
              "## Teoria\n", texto(a["teoria"]), "\n## Prática\n"]
        md += [f"{i}. {texto(p)}" for i, p in enumerate(a["passos"], 1)]
        if a["arquivos"]:
            md.append("\n## Arquivos do exercício\n")
            for nome, conteudo in a["arquivos"]:
                cam = nome.strip()
                if caminho_dart(nome):
                    arq = os.path.join(base, "exercicio", cam)
                    os.makedirs(os.path.dirname(arq), exist_ok=True)
                    open(arq, "w", encoding="utf-8").write(conteudo.strip() + "\n")
                    md.append(f"- [`{cam}`](exercicio/{cam})")
                else:
                    md.append(f"\n**{nome}**\n\n```\n{conteudo.strip()}\n```")
        md.append("\n## Pronto quando\n")
        md += [f"- [ ] {texto(p)}" for p in a["pronto"]]
        md.append("\n## Gabarito\n\nEstá em [GABARITO.md](GABARITO.md). Tente antes de abrir.\n")
        open(os.path.join(base, "README.md"), "w", encoding="utf-8").write("\n".join(x for x in md if x != "") + "\n")

        gab = [f"# Gabarito da Aula {a['id']}\n"]
        for nome, conteudo in a["gabarito"]:
            gab.append(f"## {nome}\n\n```dart\n{conteudo.strip()}\n```\n")
        open(os.path.join(base, "GABARITO.md"), "w", encoding="utf-8").write("\n".join(gab))
    open(os.path.join(destino, "README.md"), "w", encoding="utf-8").write("\n".join(indice) + "\n")


PUBSPEC_VERIFICACAO = """name: verificacao
description: Todo o código Dart das aulas da Oficina Flutter 3, reunido para o flutter analyze.
publish_to: 'none'
version: 1.0.0

environment:
  sdk: ^3.5.0

dependencies:
  flutter:
    sdk: flutter

dev_dependencies:
  flutter_test:
    sdk: flutter
  flutter_lints: any
"""

ANALISE_VERIFICACAO = """include: package:flutter_lints/flutter.yaml

analyzer:
  errors:
    # Arquivos de exercício têm parâmetros e variáveis que o aluno ainda vai usar.
    unused_local_variable: ignore
    unused_field: ignore
    unused_element: ignore
    unused_import: ignore
"""


# Na Aula 16, estes arquivos do Caramelo Corre vão para o pacote core_game.
MOVIDOS_PARA_O_NUCLEO = {
    "lib/som.dart": "core/src/som.dart",
    "lib/efeitos/efeito_tela.dart": "core/src/efeito_tela.dart",
    "lib/comportamentos/patrulha.dart": "core/src/comportamentos/patrulha.dart",
    "lib/comportamentos/onda.dart": "core/src/comportamentos/onda.dart",
}


# Arquivos que a aula manda copiar de outro projeto: aula -> [(parte de origem, caminho)].
COPIAS_DE_OUTRA_PARTE = {
    35: [(8, "lib/controle.dart"), (8, "lib/golpes.dart")],
}


# Aulas que formam o mesmo projeto: as Partes 1 a 4 constroem o Caramelo Corre; as outras, um jogo cada.
def projeto_da_parte(parte):
    return 1 if parte <= 4 else parte


def gerar_verificacao(build):
    """Um pacote com lib/aula_NN/... para cada aula.

    Cada pasta tem os arquivos .dart completos da aula e, por baixo, os das aulas anteriores do mesmo
    projeto (como o projeto do aluno estaria naquele momento). Assim o analisador encontra o que foi
    criado antes, e o que continua faltando é mesmo dependência de outra parte.
    """
    destino = os.path.join(RAIZ, "verificacao")
    if os.path.exists(destino):
        shutil.rmtree(destino)
    os.makedirs(destino)
    open(os.path.join(destino, "pubspec.yaml"), "w").write(PUBSPEC_VERIFICACAO)
    open(os.path.join(destino, "analysis_options.yaml"), "w").write(ANALISE_VERIFICACAO)
    pacotes = set()
    total = 0
    acumulado = {}          # projeto -> {caminho: conteúdo}
    nucleo = {}             # core_game, compartilhado por todos os jogos a partir da Aula 16
    for a in build.aulas:
        proj = projeto_da_parte(a["parte"])
        doProjeto = acumulado.setdefault(proj, {})
        proprios = {}
        # Gabaritos que são arquivos inteiros (começam com import) e não estão no exercício entram como modelo.
        nomes_exercicio = {caminho_dart(n) for n, _ in a["arquivos"]}
        completos = [(n, t) for n, t in a["gabarito"]
                     if caminho_dart(n) and caminho_dart(n) not in nomes_exercicio and t.lstrip().startswith("import ")]
        if a["id"] == 16:
            for origem, para in MOVIDOS_PARA_O_NUCLEO.items():
                if origem in acumulado.get(1, {}):
                    nucleo[para] = acumulado[1][origem]
        for parte, cam in COPIAS_DE_OUTRA_PARTE.get(a["id"], []):
            origem = acumulado.get(projeto_da_parte(parte), {})
            if cam in origem:
                doProjeto.setdefault(cam, origem[cam])
        for nome, conteudo in list(a["arquivos"]) + completos:
            cam = caminho_dart(nome)
            if cam and cam.startswith("core/"):
                nucleo[cam] = conteudo
                proprios[cam] = conteudo
            elif cam:
                proprios[cam] = conteudo
        doProjeto.update({c: t for c, t in proprios.items() if not c.startswith("core/")})
        tag = f"aula_{a['id']:02d}"
        arquivos = dict(doProjeto)
        if a["id"] >= 16:
            arquivos.update(nucleo)
        for cam, conteudo in arquivos.items():
            if cam.startswith("test/") and cam not in proprios:
                continue                      # testes antigos não precisam ser repetidos
            if cam.startswith("core/"):
                pasta, rel = "lib", "core_game/" + cam.split("/", 1)[1]
            else:
                pasta = "lib" if cam.startswith("lib/") else "test"
                rel = cam.split("/", 1)[1]
            alvo = os.path.join(destino, pasta, tag, rel)
            conteudo = conteudo.replace("package:core_game/", f"package:verificacao/{tag}/core_game/")
            for p in PACOTES_DO_ALUNO:
                conteudo = conteudo.replace(f"package:{p}/", f"package:verificacao/{tag}/")
            if cam not in proprios:
                conteudo = "// Copiado de uma aula anterior do mesmo projeto.\n" + conteudo
            pacotes.update(re.findall(r"import 'package:([a-z_0-9]+)/", conteudo))
            os.makedirs(os.path.dirname(alvo), exist_ok=True)
            open(alvo, "w", encoding="utf-8").write(conteudo.strip() + "\n")
            total += 1
    pacotes -= {"flutter", "flutter_test", "verificacao"}
    open(os.path.join(destino, "pacotes.txt"), "w").write("\n".join(sorted(pacotes)) + "\n")
    return total, sorted(pacotes)


if __name__ == "__main__":
    b = carregar_oficina()
    gerar_site(b)
    gerar_projeto_inicial(b)
    gerar_aulas(b)
    n, pacotes = gerar_verificacao(b)
    print(f"site, projeto_inicial e {len(b.aulas)} aulas gerados; {n} arquivos Dart em verificacao/ ({', '.join(pacotes)})")
