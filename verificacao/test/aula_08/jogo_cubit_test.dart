import 'package:verificacao/aula_08/estado/jogo_cubit.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('começa com 3 vidas e 0 ossos', () {
    final c = JogoCubit();
    expect(c.state.vidas, 3);
    expect(c.state.ossos, 0);
  });

  test('perder 3 vidas termina o jogo', () {
    // FAÇA
  });

  test('depois de perder, chegar não vira vitória', () {
    // FAÇA
  });
}
