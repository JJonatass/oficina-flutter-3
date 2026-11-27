// Copiado de uma aula anterior do mesmo projeto.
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
