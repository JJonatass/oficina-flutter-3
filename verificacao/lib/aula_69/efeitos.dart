// Copiado de uma aula anterior do mesmo projeto.
enum TipoDano { impacto, agua, som }
enum Armadura { comum, capacete, ave }

const tabelaDano = {
  TipoDano.impacto: {Armadura.comum: 1.0, Armadura.capacete: 0.5, Armadura.ave: 0.0},
  TipoDano.agua: {Armadura.comum: 1.0, Armadura.capacete: 1.0, Armadura.ave: 0.5},
  TipoDano.som: {Armadura.comum: 1.0, Armadura.capacete: 1.5, Armadura.ave: 1.0},
};

class Lentidao { Lentidao(this.fracao, this.restante); final double fracao; double restante; }
class Veneno { Veneno(this.danoPorSegundo, this.restante); final double danoPorSegundo; double restante; }

class Estados {
  final lentidoes = <Lentidao>[];
  final venenos = <Veneno>[];
  static const maxVenenos = 5;

  int dano(int base, TipoDano tipo, Armadura armadura) {
    // FAÇA
    return base;
  }

  void envenenar(Veneno v) {
    // FAÇA: se já tem o máximo, substitui o de menor tempo restante
  }

  /// Avança os efeitos e devolve (fator de velocidade, dano de veneno neste quadro).
  (double, double) update(double dt) {
    // FAÇA: diminui restantes e remove os vencidos; fator = 1 - maior fração; veneno soma tudo * dt
    return (1, 0);
  }
}
