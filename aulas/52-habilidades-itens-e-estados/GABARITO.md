# Gabarito da Aula 52

## comecoDoTurno e UsarHabilidade

```dart
bool comecoDoTurno(Lutador l) {
  var perdeVez = false;
  for (final e in [...l.estados]) {
    switch (e.tipo) {
      case TipoEstado.veneno:
        l.vida = (l.vida - (l.vidaMax * 0.08).ceil()).clamp(0, l.vidaMax);
      case TipoEstado.sono:
      case TipoEstado.atordoado:
        perdeVez = true;
      case TipoEstado.forca:
      case TipoEstado.escudo:
        break;   // agem na fórmula de dano
    }
    e.turnos--;
    if (e.turnos <= 0) l.estados.remove(e);
  }
  return perdeVez || !l.vivo;
}

class UsarHabilidade extends Acao {
  UsarHabilidade(super.autor, super.alvos, this.h, this.rnd);
  final Habilidade h;
  final Random rnd;

  @override
  Future<void> executar(Batalha b) async {
    autor.energia -= h.custo;
    for (final alvo in alvos.where((a) => a.vivo)) {
      if (h.poder > 0) {
        final r = calcularDano(autor, alvo, poder: h.poder, elemento: h.elemento, rnd: rnd);
        alvo.vida = (alvo.vida - r.dano).clamp(0, alvo.vidaMax);
        alvo.estados.removeWhere((e) => e.tipo == TipoEstado.sono);   // apanhou, acorda
        b.registro.add('${h.nome}: ${alvo.nome} perde ${r.dano}${r.fraqueza ? " (fraqueza!)" : ""}');
      }
      if (h.cura > 0) {
        final c = (alvo.vidaMax * h.cura).round();
        alvo.vida = (alvo.vida + c).clamp(0, alvo.vidaMax);
        b.registro.add('${alvo.nome} recupera $c');
      }
      if (h.estado != null && rnd.nextDouble() < h.chanceEstado) {
        alvo.estados.add(Estado(h.estado!, h.turnosEstado));
      }
    }
  }
}
// Na fórmula: ataque × 1,5 com força; defesa × 1,5 com escudo.
```
