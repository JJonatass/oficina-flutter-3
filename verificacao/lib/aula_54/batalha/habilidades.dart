// Copiado de uma aula anterior do mesmo projeto.
import 'formulas.dart';

enum Alvo { umInimigo, todosInimigos, umAliado, todosAliados, proprio }
enum TipoEstado { veneno, sono, forca, escudo, atordoado }

class Estado {
  Estado(this.tipo, this.turnos);
  final TipoEstado tipo;
  int turnos;
}

class Habilidade {
  const Habilidade(this.nome, {required this.custo, required this.alvo, this.poder = 0,
      this.cura = 0, this.elemento = Elemento.normal, this.estado, this.chanceEstado = 0, this.turnosEstado = 0});
  final String nome;
  final int custo;
  final Alvo alvo;
  final double poder;        // > 0 causa dano
  final double cura;         // fração da vida máxima
  final Elemento elemento;
  final TipoEstado? estado;
  final double chanceEstado;
  final int turnosEstado;
}

const habilidadesCaramelo = [
  Habilidade('Latido Trovão', custo: 6, alvo: Alvo.todosInimigos, poder: 0.8, elemento: Elemento.som,
      estado: TipoEstado.atordoado, chanceEstado: 0.4, turnosEstado: 1),
  Habilidade('Lambida Cura', custo: 4, alvo: Alvo.umAliado, cura: 0.3),
  // FAÇA: mais duas (uma de força em si mesmo e uma de água num inimigo)
];

/// Começo do turno de [l]: aplica veneno, decide se perde a vez, desconta duração.
/// Devolve true se o lutador perde a vez.
bool comecoDoTurno(dynamic l) {
  // FAÇA
  return false;
}
