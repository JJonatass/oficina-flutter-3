# Gabarito da Aula 43

## salvar e carregar

```dart
Future<void> salvar(int espaco) async {
    final p = await SharedPreferences.getInstance();
    await p.setString(chave(espaco), jsonEncode(toJson()));
  }

  static Future<SaveDoMundo?> carregar(int espaco) async {
    final p = await SharedPreferences.getInstance();
    final t = p.getString(chave(espaco));
    return t == null ? null : SaveDoMundo.fromJson(jsonDecode(t));
  }

  /// Cópia independente, para a morte voltar ao estado do último banco.
  SaveDoMundo copia() => SaveDoMundo.fromJson(jsonDecode(jsonEncode(toJson())));
```

## Itens já pegos e morte

```dart
// ao montar a sala, no callback objeto:
final id = '$nomeSala:${props['id'] ?? '$tipo@${pos.x.toInt()},${pos.y.toInt()}'}';
if (save.pegos.contains(id)) return;           // já foi pego: não cria
world.add(ItemDoMundo(id: id, tipo: tipo, position: pos));

// ao pegar: save.pegos.add(id) (só fica de vez quando o jogador salvar)

// no banco:
ultimoBanco = save.copia();
await save.salvar(espacoAtual);

// na morte:
save = ultimoBanco.copia();
await entrarNaSala(save.sala, save.banco);
```
