# Gabarito da Aula 18

## lib/ia/grade.dart (trechos)

```dart
if (atual == fim) {
      final caminho = [atual];
      var c = atual;
      while (veioDe.containsKey(c)) {
        c = veioDe[c]!;
        caminho.add(c);
      }
      return caminho.reversed.toList();
    }
    for (final (dx, dy) in const [(1, 0), (-1, 0), (0, 1), (0, -1)]) {
      final viz = (atual.$1 + dx, atual.$2 + dy);
      if (viz.$2 < 0 || viz.$2 >= parede.length) continue;
      if (viz.$1 < 0 || viz.$1 >= parede[0].length) continue;
      if (parede[viz.$2][viz.$1]) continue;
      final novo = custo[atual]! + 1;
      if (novo < (custo[viz] ?? 1 << 30)) {
        custo[viz] = novo;
        veioDe[viz] = atual;
        aberta.add((novo + h(viz), viz));
      }
    }
```

## lib/ia/perseguir.dart (estados)

```dart
case EstadoGato.patrulha:
        if (dist < 80) { estado = EstadoGato.alerta; _relogio = 0; }
        break;
      case EstadoGato.alerta:
        if (_relogio > 0.4) { estado = EstadoGato.persegue; _relogio = 1; }
        break;
      case EstadoGato.persegue:
        if (_relogio > 0.5) {
          _relogio = 0;
          _caminho = aEstrela(game.grade, _celula(parent.position), _celula(game.caramelo.position));
        }
        _andar(dt);
        if (dist > 140) { estado = EstadoGato.volta; _caminho = []; _relogio = 1; }
        break;
      case EstadoGato.volta:
        if (_caminho.isEmpty || _relogio > 1) {
          _relogio = 0;
          _caminho = aEstrela(game.grade, _celula(parent.position), _celula(_origem!));
        }
        _andar(dt);
        if (parent.position.distanceTo(_origem!) < 4) estado = EstadoGato.patrulha;
        break;
// A PatrulhaBehavior do núcleo só deve andar quando estado == patrulha:
// no Gato, troque a ordem ou crie a patrulha dentro deste comportamento.
```

## bairro_game.dart (grade)

```dart
late List<List<bool>> grade;

  void montarGrade(TiledComponent mapa, List<Parede> paredes) {
    final w = mapa.tileMap.map.width, h = mapa.tileMap.map.height;
    grade = List.generate(h, (_) => List.filled(w, false));
    for (final p in paredes) {
      for (var y = (p.y / 16).floor(); y < ((p.y + p.height) / 16).ceil(); y++) {
        for (var x = (p.x / 16).floor(); x < ((p.x + p.width) / 16).ceil(); x++) {
          if (y >= 0 && y < h && x >= 0 && x < w) grade[y][x] = true;
        }
      }
    }
  }
```
