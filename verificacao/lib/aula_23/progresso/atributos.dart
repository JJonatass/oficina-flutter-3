// Copiado de uma aula anterior do mesmo projeto.
class Atributos {
  const Atributos({this.velocidade = 70, this.dano = 1, this.recarga = 0.35, this.ima = 24, this.vidaMax = 3});
  final double velocidade, recarga, ima;
  final int dano, vidaMax;

  Atributos copyWith({double? velocidade, int? dano, double? recarga, double? ima, int? vidaMax}) =>
      Atributos(
        velocidade: velocidade ?? this.velocidade,
        dano: dano ?? this.dano,
        recarga: recarga ?? this.recarga,
        ima: ima ?? this.ima,
        vidaMax: vidaMax ?? this.vidaMax,
      );
}
