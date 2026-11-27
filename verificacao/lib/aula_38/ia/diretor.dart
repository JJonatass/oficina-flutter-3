// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame/components.dart';

import '../brigao.dart';

class Diretor extends Component {
  Diretor({this.maxTickets = 2});
  final int maxTickets;
  final _tickets = <Brigao, Set<Brigao>>{};   // jogador -> inimigos com ticket

  bool pedir(Brigao inimigo, Brigao jogador) {
    // FAÇA: dá o ticket se o jogador tem menos de maxTickets atacantes
    return false;
  }

  void devolver(Brigao inimigo) {
    for (final s in _tickets.values) {
      s.remove(inimigo);
    }
  }

  /// Vagas em volta do jogador: frente perto/longe e trás perto/longe.
  List<Vector2> vagas(Brigao j) {
    final f = j.olhaDireita ? 1.0 : -1.0;
    return [
      Vector2(j.chao.x + 140 * f, j.chao.y - 25),
      Vector2(j.chao.x + 140 * f, j.chao.y + 25),
      Vector2(j.chao.x - 140 * f, j.chao.y - 25),
      Vector2(j.chao.x - 140 * f, j.chao.y + 25),
    ];
  }

  Vector2 vagaPara(Brigao inimigo, Brigao jogador, Iterable<Brigao> outros) {
    // FAÇA: vaga mais perto do inimigo que nenhum outro inimigo esteja usando (a menos de 40 px)
    return vagas(jogador).first;
  }
}
