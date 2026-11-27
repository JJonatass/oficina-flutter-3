// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

enum TipoNo { combate, elite, loja, fogueira, evento, chefe }

class No {
  No(this.andar, this.coluna, this.tipo);
  final int andar, coluna;
  TipoNo tipo;
  final ligacoes = <No>[];      // nós do andar de cima alcançáveis
}

/// 15 andares, 3 colunas por andar, chefe no topo. Mesma semente, mesmo mapa.
List<List<No>> gerarMapa(int semente) {
  final rnd = Random(semente);
  final andares = <List<No>>[];
  for (var a = 0; a < 15; a++) {
    andares.add([for (var c = 0; c < 3; c++) No(a, c, TipoNo.combate)]);
  }
  // FAÇA: tipos por andar com pesos (combate 50, evento 20, elite 12, loja 8, fogueira 10),
  //       andar 0 só combate, andar 13 só fogueira, sem loja ligada a loja
  // FAÇA: ligações: cada nó liga ao da mesma coluna e, às vezes, a uma vizinha (sem cruzar)
  // FAÇA: andar 14 vira um único nó de chefe ligado aos três do andar 13
  return andares;
}
