import 'save.dart';

class Progresso {
  Progresso({required this.totalSalas, required this.totalItens, required this.totalChefes});
  final int totalSalas, totalItens, totalChefes;

  /// Porcentagem de 0 a 100.
  int porcentagem(SaveDoMundo s) {
    // FAÇA: (salas visitadas + itens pegos + chefes vencidos) / total
    return 0;
  }

  /// Pedaço de coração: a cada 4, +1 de vida máxima. Devolve true quando completou um coração.
  bool pegarPedaco(SaveDoMundo s, String id) {
    // FAÇA
    return false;
  }
}
