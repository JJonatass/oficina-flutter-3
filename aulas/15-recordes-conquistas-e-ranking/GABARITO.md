# Gabarito da Aula 15

## lib/dados/recordes.dart

```dart
static Future<bool> salvarSeMelhor(int ossos) async {
    final prefs = await SharedPreferences.getInstance();
    final atual = prefs.getInt(_chaveOssos) ?? 0;
    if (ossos <= atual) return false;
    await prefs.setInt(_chaveOssos, ossos);
    return true;
  }
```

## lib/telas/tela_menu.dart (recorde)

```dart
FutureBuilder<int>(
  future: Recordes.lerOssos(),
  builder: (context, snap) => Text(
    'Recorde: ${snap.data ?? 0} ossos',
    style: const TextStyle(fontSize: 18),
  ),
),
// O menu precisa ser StatefulWidget e chamar setState(() {}) ao voltar do jogo,
// para o FutureBuilder ler o recorde novo.
```

## lib/telas/overlays.dart (PainelFim)

```dart
FutureBuilder<bool>(
  future: Recordes.salvarSeMelhor(context.read<JogoCubit>().state.ossos),
  builder: (context, snap) => snap.data == true
      ? const Text('Novo recorde!', style: TextStyle(fontSize: 20, color: Colors.orange))
      : const SizedBox.shrink(),
),
```
