// Copiado de uma aula anterior do mesmo projeto.
// Modelo pronto: as fichas dos itens.
enum Categoria { ferramenta, semente, colheita, material, produto }

class Item {
  const Item(this.id, this.nome,
      {required this.preco, this.pilhaMax = 99, this.categoria = Categoria.material, this.icone = ''});
  final String id, nome;
  final int preco, pilhaMax;
  final Categoria categoria;
  final String icone;                // nome do sprite no Ateliê

  @override
  String toString() => nome;
}

const enxada = Item('enxada', 'Enxada', preco: 0, pilhaMax: 1, categoria: Categoria.ferramenta);
const regador = Item('regador', 'Regador', preco: 0, pilhaMax: 1, categoria: Categoria.ferramenta);
const sementeCenoura = Item('semente_cenoura', 'Semente de cenoura', preco: 15, categoria: Categoria.semente);
const cenouraItem = Item('cenoura', 'Cenoura', preco: 35, categoria: Categoria.colheita);
const madeira = Item('madeira', 'Madeira', preco: 2);
const pedra = Item('pedra', 'Pedra', preco: 2);
const carvao = Item('carvao', 'Carvão', preco: 15);
const fibra = Item('fibra', 'Fibra', preco: 1);
