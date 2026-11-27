import 'package:caramelo_nos_tuneis/mundo/verificador.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('o mundo dá para terminar', () {
    final r = mundoCompletavel(
      inicio: 'entrada',
      fim: 'trono',
      ligacoes: const [
        Ligacao('entrada', 'corredor'),
        Ligacao('corredor', 'poco'),
        Ligacao('poco', 'galeria', exige: 'pulo_duplo'),
        Ligacao('corredor', 'cisterna'),
        Ligacao('galeria', 'trono', exige: 'latido_forte'),
      ],
      habilidadeNaSala: const {'cisterna': 'pulo_duplo', 'galeria': 'latido_forte'},
    );
    expect(r.completavel, isTrue);
  });

  test('detecta habilidade trancada atrás dela mesma', () {
    // FAÇA: ponha o pulo duplo numa sala que exige pulo duplo e espere completavel == false
  });
}
