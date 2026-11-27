// Copiado de uma aula anterior do mesmo projeto.
// Modelo pronto: as fichas das culturas. Para uma cultura nova, basta uma linha.
import '../tempo/relogio.dart';

class Cultura {
  const Cultura(this.nome,
      {required this.estacoes,
      required this.estagios,
      required this.preco,
      required this.precoSemente,
      this.rebrota = false,
      this.diasParaRebrotar = 0});
  final String nome;
  final Set<Estacao> estacoes;
  final List<int> estagios;          // dias de cada estágio
  final int preco, precoSemente;
  final bool rebrota;
  final int diasParaRebrotar;

  int get diasParaColher => estagios.fold(0, (a, b) => a + b);
}

const cenoura = Cultura('cenoura', estacoes: {Estacao.primavera}, estagios: [1, 1, 2], preco: 35, precoSemente: 15);
const batata = Cultura('batata', estacoes: {Estacao.primavera}, estagios: [1, 2, 2, 1], preco: 80, precoSemente: 50);
const tomate = Cultura('tomate',
    estacoes: {Estacao.verao}, estagios: [2, 2, 2, 2], preco: 60, precoSemente: 50, rebrota: true, diasParaRebrotar: 3);
const abobora = Cultura('abóbora', estacoes: {Estacao.outono}, estagios: [1, 2, 3, 4, 3], preco: 320, precoSemente: 100);
