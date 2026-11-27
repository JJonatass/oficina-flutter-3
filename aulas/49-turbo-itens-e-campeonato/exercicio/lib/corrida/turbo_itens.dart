import 'dart:math';

class Turbo {
  int derrapando = 0;       // quadros seguidos derrapando com velocidade
  int impulso = 0;          // quadros restantes de turbo

  int get nivel => derrapando >= 84 ? 2 : (derrapando >= 42 ? 1 : 0);

  /// A cada quadro. Devolve o multiplicador de velocidade máxima.
  double passo({required bool derrapa, required double velocidade}) {
    // FAÇA:
    // - derrapando com velocidade > 150: derrapando++
    // - soltou a derrapagem: impulso = nivel 1 -> 30 quadros, nivel 2 -> 55; derrapando = 0
    // - durante o impulso: impulso-- e devolve 1.35; senão 1.0
    return 1.0;
  }
}

enum Item { ossoTurbo, poca, latido, coleira }

/// Pesos por posição: 0 = primeiro, 1 = último (posição / (karts - 1)).
Item sortearItem(double posicaoRelativa, Random rnd) {
  // FAÇA: interpole os pesos entre as linhas 1º, meio e último da tabela e sorteie
  return Item.ossoTurbo;
}
