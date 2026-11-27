# Gabarito da Aula 63

## preço, fabricação e máquina

```dart
int precoVenda(Pilha p) {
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
// Ao dormir, chame novaHora com o horário das 6h do dia seguinte para as máquinas não perderem a noite.
```
