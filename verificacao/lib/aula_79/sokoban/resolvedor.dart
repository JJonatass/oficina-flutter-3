// Copiado de uma aula anterior do mesmo projeto.
import 'dart:collection';
import 'dart:math';

import 'estado.dart';

const direcoes = [Point(1, 0), Point(-1, 0), Point(0, 1), Point(0, -1)];

bool cantoMorto(Fase f, Point<int> caixa) {
  // FAÇA: fora da marca e com parede em cima ou embaixo E à esquerda ou à direita
  return false;
}

/// Lista de direções da solução mais curta, ou null (até [limite] estados).
List<Point<int>>? resolver(Fase f, Estado inicio, {int limite = 200000}) {
  // FAÇA: fila, mapa veioDe (estado -> (anterior, direção)), corte de canto morto
  return null;
}
