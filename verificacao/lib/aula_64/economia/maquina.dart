// Copiado de uma aula anterior do mesmo projeto.
import '../itens/inventario.dart';
import '../itens/item.dart';

int precoVenda(Pilha p) {
  // FAÇA: preço base × (1; 1,25; 1,5) pela qualidade, arredondado para baixo, × quantidade
  return 0;
}

class Receita {
  const Receita(this.resultado, this.ingredientes);
  final Item resultado;
  final Map<Item, int> ingredientes;
}

bool podeFabricar(Inventario inv, Receita r) {
  // FAÇA: soma as quantidades de cada ingrediente no inventário (todas as qualidades)
  return false;
}

class Maquina {
  Maquina(this.processar);
  final ({Item saida, int minutos})? Function(Item entrada) processar;
  Item? produto;
  int? prontaEm;                    // minutos absolutos do jogo
  bool get pronta => produto != null && prontaEm == null;

  /// [agora] em minutos absolutos (dia * 1440 + minutos do dia).
  bool colocar(Item entrada, int agora) {
    // FAÇA: só se estiver vazia e aceitar a entrada
    return false;
  }

  void novaHora(int agora) {
    // FAÇA: se passou de prontaEm, prontaEm = null (o produto fica esperando a coleta)
  }

  Item? coletar() {
    if (!pronta) return null;
    final p = produto;
    produto = null;
    return p;
  }
}
