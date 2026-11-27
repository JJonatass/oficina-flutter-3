// Modelo pronto para esta aula. Na Aula 56 a carta ganha a lista de efeitos.
enum AlvoCarta { inimigo, proprio, todos }

class Carta {
  Carta(this.nome, this.custo, this.alvo) : id = _proximo++;
  static int _proximo = 0;

  /// Único por carta: duas Mordidas no baralho são cartas diferentes.
  final int id;
  final String nome;
  final int custo;
  final AlvoCarta alvo;
}

List<Carta> baralhoInicial() => [
      for (var i = 0; i < 5; i++) Carta('Mordida', 1, AlvoCarta.inimigo),
      for (var i = 0; i < 4; i++) Carta('Rolar no Chão', 1, AlvoCarta.proprio),
      Carta('Latido Assustador', 1, AlvoCarta.inimigo),
    ];
