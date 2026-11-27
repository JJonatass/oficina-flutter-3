// Copiado de uma aula anterior do mesmo projeto.
// Modelo pronto: a ficha de uma unidade da matilha ou do exército dos gatos.
import 'dart:math';

enum Lado { matilha, gatos }

enum EstadoUnidade { pronta, moveu, agiu }

class Unidade {
  Unidade(this.nome,
      {required this.lado,
      required this.pos,
      required this.vidaMax,
      required this.ataque,
      required this.defesa,
      required this.movimento,
      this.alcanceMin = 1,
      this.alcanceMax = 1,
      this.visao = 4,
      this.valor = 1})
      : vida = vidaMax;

  final String nome;
  final Lado lado;
  Point<int> pos;
  int vida, vidaMax, ataque, defesa, movimento;
  final int alcanceMin, alcanceMax, visao;

  /// Quanto vale derrotá-la (a IA da Aula 83 caça o caramelo).
  final double valor;
  int xp = 0, nivel = 1;
  EstadoUnidade estado = EstadoUnidade.pronta;

  bool get vivo => vida > 0;

  /// Cópia da unidade em outra casa, para prever um ataque sem mexer na original.
  Unidade em(Point<int> casa) => Unidade(nome,
      lado: lado,
      pos: casa,
      vidaMax: vidaMax,
      ataque: ataque,
      defesa: defesa,
      movimento: movimento,
      alcanceMin: alcanceMin,
      alcanceMax: alcanceMax,
      visao: visao,
      valor: valor)
    ..vida = vida;
}

Unidade caramelo(Point<int> p) =>
    Unidade('Caramelo', lado: Lado.matilha, pos: p, vidaMax: 20, ataque: 9, defesa: 3, movimento: 5, valor: 10);
Unidade viraLata(Point<int> p) =>
    Unidade('Vira-lata', lado: Lado.matilha, pos: p, vidaMax: 16, ataque: 7, defesa: 2, movimento: 6);
Unidade pastor(Point<int> p) =>
    Unidade('Pastor', lado: Lado.matilha, pos: p, vidaMax: 26, ataque: 8, defesa: 6, movimento: 4);
Unidade salsicha(Point<int> p) => Unidade('Salsicha arqueira',
    lado: Lado.matilha, pos: p, vidaMax: 14, ataque: 8, defesa: 1, movimento: 5, alcanceMin: 2, alcanceMax: 3);
Unidade gatoSoldado(Point<int> p) =>
    Unidade('Gato soldado', lado: Lado.gatos, pos: p, vidaMax: 15, ataque: 7, defesa: 2, movimento: 5);
