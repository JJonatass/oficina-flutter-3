# Gabarito da Aula 7

## lib/telas/overlays.dart (Hud e ControlesToque)

```dart
class Hud extends StatelessWidget {
  // ...
  @override
  Widget build(BuildContext context) {
    return SafeArea(
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Row(children: [
          BlocBuilder<JogoCubit, JogoEstado>(
            builder: (context, s) => Text('♥ ${s.vidas}    Ossos ${s.ossos}',
                style: const TextStyle(color: Colors.white, fontSize: 20,
                    shadows: [Shadow(blurRadius: 3)])),
          ),
          const Spacer(),
          IconButton(
            icon: const Icon(Icons.pause, color: Colors.white),
            tooltip: 'Pausar',
            onPressed: () {
              game.pauseEngine();
              game.overlays.add('pausa');
            },
          ),
        ]),
      ),
    );
  }
}

// ControlesToque.build
  @override
  Widget build(BuildContext context) {
    final c = game.caramelo;
    return SafeArea(
      child: Align(
        alignment: Alignment.bottomCenter,
        child: Row(children: [
          _botao(Icons.arrow_back, () => c.direcao = -1, () => c.direcao = 0),
          _botao(Icons.arrow_forward, () => c.direcao = 1, () => c.direcao = 0),
          const Spacer(),
          _botao(Icons.arrow_upward, () => c.querPular = true, () {}),
        ]),
      ),
    );
  }
```

## lib/telas/overlays.dart (pausa e fim)

```dart
class PainelPausa extends StatelessWidget {
  const PainelPausa({super.key, required this.game});
  final CarameloGame game;

  @override
  Widget build(BuildContext context) => Center(
        child: Card(
          child: Padding(
            padding: const EdgeInsets.all(24),
            child: Column(mainAxisSize: MainAxisSize.min, children: [
              const Text('Pausado', style: TextStyle(fontSize: 24)),
              const SizedBox(height: 16),
              FilledButton(
                onPressed: () {
                  game.overlays.remove('pausa');
                  game.resumeEngine();
                },
                child: const Text('Continuar'),
              ),
              TextButton(onPressed: () => Navigator.pop(context), child: const Text('Menu')),
            ]),
          ),
        ),
      );
}

class PainelFim extends StatelessWidget {
  const PainelFim({super.key, required this.game, required this.aoReiniciar});
  final CarameloGame game;
  final VoidCallback aoReiniciar;

  @override
  Widget build(BuildContext context) {
    final venceu = context.read<JogoCubit>().state.status == StatusJogo.venceu;
    return Center(
      child: Card(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Column(mainAxisSize: MainAxisSize.min, children: [
            Text(venceu ? 'Chegou em casa!' : 'Fim de jogo', style: const TextStyle(fontSize: 24)),
            const SizedBox(height: 16),
            FilledButton(onPressed: aoReiniciar, child: const Text('Jogar de novo')),
            TextButton(onPressed: () => Navigator.pop(context), child: const Text('Menu')),
          ]),
        ),
      ),
    );
  }
}

// No ObservadorFim.onNewState:  game.pauseEngine(); game.overlays.add('fim');
```

## lib/telas/tela_menu.dart

```dart
import 'package:material_ui/material_ui.dart';
import 'tela_jogo.dart';

class TelaMenu extends StatelessWidget {
  const TelaMenu({super.key});

  @override
  Widget build(BuildContext context) => Scaffold(
        backgroundColor: const Color(0xFF8FD3F0),
        body: Center(
          child: Column(mainAxisSize: MainAxisSize.min, children: [
            const Text('Caramelo Corre', style: TextStyle(fontSize: 40, fontWeight: FontWeight.w800)),
            const SizedBox(height: 24),
            FilledButton(
              onPressed: () => Navigator.push(
                  context, MaterialPageRoute(builder: (_) => const TelaJogo())),
              child: const Text('Jogar'),
            ),
          ]),
        ),
      );
}
```
