// Copiado de uma aula anterior do mesmo projeto.
// Modelo pronto: o que o caramelo e os inimigos têm em comum no combate de cartas.
class Combatente {
  Combatente(this.nome, {required this.vidaMax}) : vida = vidaMax;
  final String nome;
  final int vidaMax;
  int vida;
  int bloqueio = 0;
  int energia = 3;
  int forca = 0;

  /// Estados com contagem de turnos: 'fraco', 'vulneravel'.
  final estados = <String, int>{};

  /// Só o caramelo compra cartas; o combate liga esta função às pilhas.
  void Function(int quantidade)? comprar;

  bool get vivo => vida > 0;
  bool temEstado(String e) => (estados[e] ?? 0) > 0;
  void aplicar(String e, int turnos) => estados[e] = (estados[e] ?? 0) + turnos;

  /// No fim do turno de quem tem os estados, cada contagem diminui 1.
  void fimDoTurno() {
    estados.updateAll((_, v) => v - 1);
    estados.removeWhere((_, v) => v <= 0);
  }
}
