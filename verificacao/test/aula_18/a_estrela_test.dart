import 'package:verificacao/aula_18/ia/grade.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('contorna a parede', () {
    // . . . .
    // . # # .
    // . . . .
    final p = [
      [false, false, false, false],
      [false, true, true, false],
      [false, false, false, false],
    ];
    final c = aEstrela(p, (0, 1), (3, 1));
    expect(c.first, (0, 1));
    expect(c.last, (3, 1));
    expect(c.length, 6);          // 5 passos: sobe ou desce, anda 3, volta
    expect(c.any((x) => p[x.$2][x.$1]), isFalse);
  });
}
