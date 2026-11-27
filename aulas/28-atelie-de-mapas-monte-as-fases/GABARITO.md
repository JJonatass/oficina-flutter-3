# Gabarito da Aula 28

## objeto: (tipo, pos, props)

```dart
objeto: (tipo, pos, props) {
      switch (tipo) {
        case 'inicio':
          caramelo.position.setFrom(pos);   // os pontos vêm nos pés
        case 'osso':
        case 'dourado':
          world.add(Osso(position: pos - Vector2.all(bloco / 2)));
        case 'gato':
          world.add(Gato(position: pos, distancia: (props['distancia'] as num?)?.toDouble() ?? b(3)));
        case 'pombo':
          world.add(Pombo(position: pos));
        case 'fim':
          world.add(Chegada(position: pos, size: Vector2(bloco, bloco * 2)));
        case 'tocha':
          world.add(Tocha(position: pos));
      }
    },
// As distâncias dos inimigos já saem em pixels no .tmx (blocos × tamanho do bloco).
```
