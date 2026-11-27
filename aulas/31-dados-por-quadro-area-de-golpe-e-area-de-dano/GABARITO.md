# Gabarito da Aula 31

## golpes.dart (chutes)

```dart
'chute': Golpe(preparacao: 7, ativo: 4, recuperacao: 14, dano: 80, atordoa: 18, atordoaDefesa: 12,
      empurrao: 10, caixa: Rect.fromLTWH(34, -96, 110, 26)),
  'chute_baixo': Golpe(preparacao: 6, ativo: 3, recuperacao: 13, dano: 60, atordoa: 16, atordoaDefesa: 10,
      empurrao: 8, caixa: Rect.fromLTWH(30, -30, 104, 26), baixo: true),
```

## verificarAcerto

```dart
void verificarAcerto(Lutador a, Lutador d) {
    final g = a.golpeAtual;
    if (g == null || a.jaAcertou || !g.estaAtivo(a.quadroNoEstado)) return;
    if (!noMundo(a, g.caixa).overlaps(noMundo(d, areaDeDano(d.agachado)))) return;

    a.jaAcertou = true;
    final defendeu = d.segurandoParaTras && d.podeDefender && (!g.baixo || d.agachado);
    if (defendeu) {
      d.levar(dano: g.dano ~/ 8, atordoa: g.atordoaDefesa, empurrao: g.empurrao, defendeu: true);
      _congelado = 3;
    } else {
      d.levar(dano: g.dano, atordoa: g.atordoa, empurrao: g.empurrao, defendeu: false);
      _congelado = 6;
      tremer(forca: g.dano > 90 ? 6 : 3);
    }
  }

// No Lutador:
  String? golpeNome;
  Golpe? get golpeAtual => estado == EstadoLuta.atacando ? golpes[golpeNome] : null;
  bool jaAcertou = false;
  int atordoado = 0;
  bool get agachado => estado == EstadoLuta.agachado || (golpeNome == 'chute_baixo' && estado == EstadoLuta.atacando);
  bool get segurandoParaTras => olhaDireita ? esq : dir;
  bool get podeDefender => estado == EstadoLuta.parado || estado == EstadoLuta.andando ||
      estado == EstadoLuta.agachado || estado == EstadoLuta.defendendo;

  void atacar(String nome) {
    golpeNome = nome; jaAcertou = false; vx = 0;
    mudar(EstadoLuta.atacando);
  }

  void levar({required int dano, required int atordoa, required double empurrao, required bool defendeu}) {
    vida = (vida - dano).clamp(0, 1000);
    atordoado = atordoa;
    vx = (olhaDireita ? -1 : 1) * empurrao;
    mudar(defendeu ? EstadoLuta.defendendo : EstadoLuta.atingido);
  }

// No quadro(): atacando termina em g.total quadros; atingido/defendendo contam atordoado até 0;
// o empurrão perde força: vx *= 0.8 enquanto atingido ou defendendo.
```
