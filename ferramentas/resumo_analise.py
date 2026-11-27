"""Resume a saída do flutter analyze da pasta verificacao/ por aula.

    python3 ferramentas/resumo_analise.py analise.txt verificacao            # Markdown para o resumo do Actions
    python3 ferramentas/resumo_analise.py analise.txt verificacao --checar   # sai com erro se houver erros no código

Separa os problemas em três grupos:
  - no código: erros nos arquivos da própria aula, que não vêm de arquivo faltando;
  - arquivo sem modelo: erros num arquivo que importa outro que nenhuma aula entrega pronto
    (o aluno escreve a partir do texto, ou traz de outra parte, como o core_game da Parte 8);
  - exercício: nomes que a própria aula pede para o aluno criar (lista em ferramentas/esperados.txt);
  - sugestões: avisos e dicas de estilo do analisador.
Arquivos copiados de aulas anteriores (só para o analisador achar as classes) não entram na contagem.
"""
import collections, os, re, sys

LINHA = re.compile(r"^\s*(error|warning|info) (?:•|-) (.*?) (?:•|-) ((?:lib|test)/aula_(\d+)/\S+):(\d+):\d+ (?:•|-) (\w+)\s*$")
MARCA_COPIA = "// Copiado de uma aula anterior"

args = [a for a in sys.argv[1:] if not a.startswith("--")]
saida, raiz = args[0], (args[1] if len(args) > 1 else "verificacao")


def copiado(caminho):
    try:
        with open(os.path.join(raiz, caminho), encoding="utf-8") as fh:
            return fh.readline().startswith(MARCA_COPIA)
    except OSError:
        return False


itens = []
for l in open(saida, encoding="utf-8", errors="replace"):
    m = LINHA.match(l)
    if m:
        nivel, msg, arq, aula, lin, cod = m.groups()
        if not copiado(arq):
            itens.append({"nivel": nivel, "aula": int(aula), "arq": arq.split("/", 2)[2], "lin": int(lin), "msg": msg, "cod": cod, "caminho": arq})

ESPERADOS = collections.defaultdict(set)
_arq_esp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "esperados.txt")
for l in open(_arq_esp, encoding="utf-8"):
    if l.strip() and not l.startswith("#"):
        a, nome, _ = [x.strip() for x in l.split("|", 2)]
        ESPERADOS[int(a)].add(nome)


def esperado(i):
    return any(f"'{n}'" in i["msg"] for n in ESPERADOS.get(i["aula"], ()))


com_import_faltando = {i["caminho"] for i in itens if i["cod"] == "uri_does_not_exist"}
for i in itens:
    if i["nivel"] != "error":
        i["grupo"] = "sugestao"
    elif i["caminho"] in com_import_faltando:
        i["grupo"] = "dependencia"
    elif esperado(i):
        i["grupo"] = "exercicio"
    else:
        i["grupo"] = "codigo"

codigo = [i for i in itens if i["grupo"] == "codigo"]
dep = [i for i in itens if i["grupo"] == "dependencia"]
sug = [i for i in itens if i["grupo"] == "sugestao"]
exe = [i for i in itens if i["grupo"] == "exercicio"]

if "--checar" in sys.argv:
    print(f"{len(codigo)} erros no código · {len(exe)} partes do exercício · {len(dep)} erros por arquivo sem modelo · {len(sug)} sugestões")
    for i in codigo:
        print(f"::error file=verificacao/{i['caminho']},line={i['lin']}::Aula {i['aula']}: {i['msg']}")
    sys.exit(1 if codigo else 0)

print("## Código das aulas\n")
print(f"**{len(codigo)} erros no código · {len(exe)} partes do exercício · {len(dep)} erros por arquivo sem modelo · {len(sug)} sugestões**\n")


def lista(titulo, grupo, explicacao):
    if not grupo:
        return
    print(f"### {titulo}\n\n{explicacao}\n")
    for i in sorted(grupo, key=lambda i: (i["aula"], i["arq"], i["lin"])):
        print(f"- Aula {i['aula']} · `{i['arq']}:{i['lin']}` · {i['msg']} (`{i['cod']}`)")
    print()


lista("Erros no código", codigo, "Erros em arquivos que têm tudo de que precisam. Precisam ser corrigidos.")
lista("Partes do exercício", exe, "Nomes que a própria aula pede para o aluno criar (ferramentas/esperados.txt). Somem quando o exercício é feito.")
faltando = collections.Counter()
for i in dep:
    if i["cod"] == "uri_does_not_exist":
        m = re.search(r"exist: '([^']+)'", i["msg"])
        faltando[(i["aula"], m.group(1) if m else i["msg"])] += 1
if faltando:
    print("### Arquivos importados que nenhuma aula entrega pronto\n")
    print("O aluno escreve estes arquivos a partir do texto da aula ou os traz de outra parte (como o `core_game` da Parte 8). Os erros de quem os importa não entram em \"erros no código\".\n")
    for (aula, uri), _ in sorted(faltando.items()):
        print(f"- Aula {aula}: `{uri}`")
    print()
lista("Sugestões do analisador", sug, "Dicas de estilo e avisos. Não impedem o código de rodar.")
