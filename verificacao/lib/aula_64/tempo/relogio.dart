// Copiado de uma aula anterior do mesmo projeto.
import 'dart:async';

enum Estacao { primavera, verao, outono, inverno }

sealed class EventoTempo {}
class NovaHora extends EventoTempo { NovaHora(this.minutos); final int minutos; }
class NovoDia extends EventoTempo { NovoDia(this.dia, this.estacao); final int dia; final Estacao estacao; }
class NovaEstacao extends EventoTempo { NovaEstacao(this.estacao); final Estacao estacao; }

class Relogio {
  static const segundosPorPasso = 7.0;
  int minutos = 6 * 60;             // minutos desde a meia-noite (pode passar de 24h até 26h = 2h)
  int dia = 1;                      // 1 a 28
  Estacao estacao = Estacao.primavera;
  int ano = 1;
  bool pausado = false;
  double _acumulado = 0;

  final _eventos = StreamController<EventoTempo>.broadcast();
  Stream<EventoTempo> get eventos => _eventos.stream;

  /// Chamado pelo update do jogo.
  void avancar(double dt) {
    // FAÇA: se não pausado, acumula dt; a cada 7 s soma 10 minutos e publica NovaHora;
    //       às 26h00 (2h da manhã) chama desmaiar()
  }

  /// Vai para o próximo dia às 6h; publica NovoDia e, se virou a estação, NovaEstacao.
  void proximoDia() {
    // FAÇA
  }

  void desmaiar() => proximoDia();     // a perda de ossos fica com quem escuta NovoDia

  String get texto {
    const dias = ['Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sáb', 'Dom'];
    final h = (minutos ~/ 60) % 24, m = minutos % 60;
    return '${dias[(dia - 1) % 7]} $dia · ${estacao.name} · $h:${m.toString().padLeft(2, '0')}';
  }
}
