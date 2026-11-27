"""Lista, sem precisar do Flutter, os imports de verificacao/ que apontam para arquivos inexistentes."""
import os, re, sys
raiz = sys.argv[1] if len(sys.argv) > 1 else "verificacao"
faltam = {}
for base, _, arqs in os.walk(raiz):
    for f in arqs:
        if not f.endswith(".dart"):
            continue
        cam = os.path.join(base, f)
        txt = open(cam, encoding="utf-8").read()
        if txt.startswith("// Copiado"):
            continue
        for uri in re.findall(r"^(?:import|export) '([^']+)'", txt, re.M):
            if uri.startswith("dart:") or (uri.startswith("package:") and not uri.startswith("package:verificacao/")):
                continue
            alvo = os.path.join(raiz, "lib", uri[len("package:verificacao/"):]) if uri.startswith("package:") else os.path.normpath(os.path.join(base, uri))
            if not os.path.exists(alvo):
                faltam.setdefault(os.path.relpath(cam, raiz), []).append(uri)
for c in sorted(faltam):
    print(c, "->", ", ".join(faltam[c]))
print(len(faltam), "arquivos com imports faltando")
