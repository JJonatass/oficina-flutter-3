"""Resume a saída do flutter analyze da pasta verificacao/ por aula.

    python3 ferramentas/resumo_analise.py analise.txt            # Markdown para o resumo do Actions
    python3 ferramentas/resumo_analise.py analise.txt --checar   # sai com erro se houver erros
"""
import collections, re, sys

LINHA = re.compile(r"^\s*(error|warning|info) - (.*?) - (?:lib|test)/aula_(\d+)/(\S+):(\d+):(\d+) - (\w+)\s*$")
# Formato novo: "  error • mensagem • lib/aula_01/x.dart:1:2 • codigo"
LINHA2 = re.compile(r"^\s*(error|warning|info) • (.*?) • (?:lib|test)/aula_(\d+)/(\S+):(\d+):(\d+) • (\w+)\s*$")

itens = []
for l in open(sys.argv[1], encoding="utf-8", errors="replace"):
    m = LINHA2.match(l) or LINHA.match(l)
    if m:
        nivel, msg, aula, arq, lin, col, cod = m.groups()
        itens.append((nivel, int(aula), arq, int(lin), msg, cod))

erros = [i for i in itens if i[0] == "error"]
if "--checar" in sys.argv:
    print(f"{len(erros)} erros, {sum(1 for i in itens if i[0] == 'warning')} avisos, {sum(1 for i in itens if i[0] == 'info')} sugestões")
    sys.exit(1 if erros else 0)

por_nivel = collections.Counter(i[0] for i in itens)
print("## Código das aulas\n")
print(f"**{por_nivel['error']} erros · {por_nivel['warning']} avisos · {por_nivel['info']} sugestões**\n")
if not itens:
    print("Nenhum problema encontrado.")
    sys.exit(0)
print("### Por tipo de erro\n\n| Código | Quantidade |\n|---|---|")
for cod, n in collections.Counter(i[5] for i in erros).most_common():
    print(f"| `{cod}` | {n} |")
print("\n### Por aula\n\n| Aula | Erros | Avisos | Sugestões |\n|---|---|---|---|")
aulas = sorted({i[1] for i in itens})
for a in aulas:
    c = collections.Counter(i[0] for i in itens if i[1] == a)
    print(f"| {a} | {c['error']} | {c['warning']} | {c['info']} |")
print("\n### Erros\n")
for nivel, aula, arq, lin, msg, cod in sorted(erros, key=lambda i: (i[1], i[2], i[3])):
    print(f"- Aula {aula} · `{arq}:{lin}` · {msg} (`{cod}`)")
