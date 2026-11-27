// Copiado de uma aula anterior do mesmo projeto.
import 'package:shared_preferences/shared_preferences.dart';

class Recordes {
  const Recordes(this.jogo);
  final String jogo;          // 'corre', 'bairro', 'masmorra'

  String _chave(String nome) => '$jogo.$nome';

  // FAÇA: Future<int> ler(String nome)
  // FAÇA: Future<bool> salvarSeMelhor(String nome, int valor)
}
