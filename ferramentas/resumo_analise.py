"""Resume a saída do flutter analyze da pasta verificacao/ por aula.

    python3 ferramentas/resumo_analise.py analise.txt verificacao            # Markdown para o resumo do Actions
    python3 ferramentas/resumo_analise.py analise.txt verificacao --checar   # sai com erro se houver erros no código

Separa os problemas em três grupos:
  - no código: erros nos arquivos da própria aula, que não vêm de arquivo faltando;
  - dependência: erros num arquivo que importa algo de outra parte da oficina (não existe na pasta);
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

com_import_faltando = {i["caminho"] for i in itens if i["cod"] == "uri_does_not_exist"}
for i in itens:
    if i["nivel"] != "error":
        i["grupo"] = "sugestao"
    elif i["caminho"] in com_import_faltando:
        i["grupo"] = "dependencia"
    else:
        i["grupo"] = "codigo"

codigo = [i for i in itens if i["grupo"] == "codigo"]
dep = [i for i in itens if i["grupo"] == "dependencia"]
sug = [i for i in itens if i["grupo"] == "sugestao"]

if "--checar" in sys.argv:
    print(f"{len(codigo)} erros no código · {len(dep)} erros por dependência de outra parte · {len(sug)} sugestões")
    for i in codigo:
        print(f"::error file=verificacao/{i['caminho']},line={i['lin']}::Aula {i['aula']}: {i['msg']}")
    sys.exit(1 if codigo else 0)

print("## Código das aulas\n")
print(f"**{len(codigo)} erros no código · {len(dep)} erros por dependência de outra parte · {len(sug)} sugestões**\n")


def lista(titulo, grupo, explicacao):
    if not grupo:
        return
    print(f"### {titulo}\n\n{explicacao}\n")
    for i in sorted(grupo, key=lambda i: (i["aula"], i["arq"], i["lin"])):
        print(f"- Aula {i['aula']} · `{i['arq']}:{i['lin']}` · {i['msg']} (`{i['cod']}`)")
    print()


lista("Erros no código", codigo, "Erros em arquivos que têm tudo de que precisam. Precisam ser corrigidos.")
faltando = collections.Counter()
for i in dep:
    if i["cod"] == "uri_does_not_exist":
        m = re.search(r"'([^']+)'", i["msg"])
        faltando[(i["aula"], m.group(1) if m else i["msg"])] += 1
if faltando:
    print("### Arquivos de outras partes que as aulas importam\n")
    print("O aluno traz estes arquivos de projetos anteriores (por exemplo, o `core_game` da Parte 8). Os erros desses arquivos não entram em \"erros no código\".\n")
    for (aula, uri), _ in sorted(faltando.items()):
        print(f"- Aula {aula}: `{uri}`")
    print()
lista("Sugestões do analisador", sug, "Dicas de estilo e avisos. Não impedem o código de rodar.")
