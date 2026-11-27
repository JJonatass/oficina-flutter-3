// Copiado de uma aula anterior do mesmo projeto.
import 'item.dart';

class Pilha {
  Pilha(this.item, this.qtd, {this.qualidade = 0});
  final Item item;
  int qtd;
  final int qualidade;           // 0 normal, 1 prata, 2 ouro
  bool combina(Pilha o) => o.item.id == item.id && o.qualidade == qualidade;
}

class Inventario {
  Inventario([int tamanho = 36]) : espacos = List<Pilha?>.filled(tamanho, null);
  final List<Pilha?> espacos;
  int selecionado = 0;            // índice na barra rápida (0 a 11)

  /// Devolve quanto NÃO coube (0 = coube tudo).
  int adicionar(Pilha nova) {
    // FAÇA
    return nova.qtd;
  }

  /// Move o espaço [de] para [para]: junta se combinam, senão troca.
  void mover(int de, int para) {
    // FAÇA
  }

  void dividir(int i) {
    // FAÇA: metade (arredondada para baixo) vai para o primeiro espaço vazio
  }
}
