// Copiado de uma aula anterior do mesmo projeto.
enum AlvoCarta { inimigo, proprio, todos }
enum TipoEfeito { dano, bloqueio, comprar, aplicar, forca }

class Efeito {
  const Efeito(this.tipo, this.valor, {this.estado});
  final TipoEfeito tipo;
  final int valor;
  final String? estado;       // 'fraco', 'vulneravel' para TipoEfeito.aplicar
}

class Carta {
  Carta(this.nome, this.custo, this.alvo, this.efeitos, {this.exila = false, this.raridade = 0})
      : id = _proximo++;
  static int _proximo = 0;
  final int id;
  final String nome;
  final int custo;
  final AlvoCarta alvo;
  final List<Efeito> efeitos;
  final bool exila;
  final int raridade;         // 0 comum, 1 incomum, 2 rara
}

Carta mordida() => Carta('Mordida', 1, AlvoCarta.inimigo, const [Efeito(TipoEfeito.dano, 6)]);
Carta rolar() => Carta('Rolar no Chão', 1, AlvoCarta.proprio, const [Efeito(TipoEfeito.bloqueio, 5)]);
// FAÇA: latidoAssustador(), abocanhadaDupla(), uivoDaLua()
