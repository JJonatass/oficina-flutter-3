# Gabarito da Aula 22

## sortear

```dart
List<Upgrade> sortear(List<Upgrade> todos, Random rnd, {int n = 3}) {
  final restantes = [...todos];
  final escolhidos = <Upgrade>[];
  while (escolhidos.length < n && restantes.isNotEmpty) {
    final total = restantes.fold<double>(0, (s, u) => s + u.peso);
    var r = rnd.nextDouble() * total;
    var i = 0;
    while (i < restantes.length - 1 && r >= restantes[i].peso) {
      r -= restantes[i].peso;
      i++;
    }
    escolhidos.add(restantes.removeAt(i));
  }
  return escolhidos;
}
```

## PartidaCubit (experiência)

```dart
void ganharXp(int q) {
  var xp = state.xp + q, nivel = state.nivel;
  var subiu = false;
  while (xp >= 5 + 3 * nivel) {
    xp -= 5 + 3 * nivel;
    nivel++;
    subiu = true;
  }
  emit(state.copyWith(xp: xp, nivel: nivel,
      opcoes: subiu ? sortear(todosUpgrades, rnd) : null));
}

void escolher(Upgrade u) =>
    emit(state.copyWith(atributos: u.aplicar(state.atributos), opcoes: const []));

// No jogo: FlameBlocListenable com listenWhen (novo.opcoes.isNotEmpty)
//   -> pauseEngine(); overlays.add('upgrade');
// O overlay mostra 3 cartas; ao tocar: cubit.escolher(u); overlays.remove('upgrade'); resumeEngine();
```
