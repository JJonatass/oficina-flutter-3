// Copiado de uma aula anterior do mesmo projeto.
enum Fase { inicio, escolhendo, executando, vitoria, derrota }

class Lutador {
  Lutador(this.nome, {required this.vidaMax, required this.ataque, required this.defesa,
      required this.velocidade, this.heroi = false})
      : vida = vidaMax;
  final String nome;
  final bool heroi;
  int vida, vidaMax, ataque, defesa, velocidade;
  bool defendendo = false;
  bool get vivo => vida > 0;
}

abstract class Acao {
  Acao(this.autor, this.alvos);
  final Lutador autor;
  final List<Lutador> alvos;
  Future<void> executar(Batalha b);
}

class Batalha {
  Batalha(this.herois, this.inimigos);
  final List<Lutador> herois, inimigos;
  Fase fase = Fase.inicio;
  List<Lutador> ordem = [];
  int vez = 0;
  final registro = <String>[];          // texto que aparece na caixa de mensagens

  Lutador get atual => ordem[vez];

  void comecar() {
    // FAÇA: ordem = todos os vivos ordenados por velocidade (maior primeiro); vez = 0; fase = escolhendo
  }

  Future<void> executar(Acao a) async {
    // FAÇA: fase = executando; await a.executar(this); checar vitória/derrota; senão avançar a vez
  }

  void avancar() {
    // FAÇA: próximo vivo da ordem; no fim da rodada, recalcular a ordem; tirar 'defendendo' de quem vai agir
  }
}
