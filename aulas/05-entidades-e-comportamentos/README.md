# Aula 5 · Entidades e comportamentos

_Separar o que uma coisa é do que ela faz, com flame_behaviors, criando inimigos a partir de peças reutilizáveis._

Usa: Aula 3, Oficina Flutter 2 · inimigos com máquina de estados

## Teoria

O `Caramelo` da Aula 3 já tem mais de 100 linhas fazendo tudo: entrada, física, animação e colisão. Num jogo real, cada inimigo novo copiaria metade disso. O pacote `flame_behaviors`, da Very Good Ventures, propõe outra organização:

- uma **entidade** (`Entity` ou `PositionedEntity`) é a coisa no jogo: o gato, o pombo;

- um **comportamento** (`Behavior`) é um componente filho que faz uma coisa só: patrulhar, voar em onda, machucar ao encostar.

Um inimigo novo vira uma lista de comportamentos que já existem.

```
class Gato extends PositionedEntity {
  Gato({required super.position}) : super(
    size: Vector2.all(16), anchor: Anchor.bottomCenter,
    behaviors: [
      PatrulhaBehavior(distancia: 48, velocidade: 30),
      PropagatingCollisionBehavior(RectangleHitbox()),
      MachucaCarameloBehavior(),
    ],
  );
}
```

#### Comportamento genérico ou específico

`Behavior<PositionedEntity>` serve para qualquer entidade com posição. `Behavior<Gato>` só pode ser adicionado ao gato. Dentro do comportamento, `parent` é a entidade.

#### Colisão por comportamento

O `PropagatingCollisionBehavior` recebe o hitbox e repassa as colisões. Um `CollisionBehavior<Caramelo, Gato>` só é chamado quando o gato colide com o caramelo, sem `if (other is ...)`.

Comportamentos pequenos também são fáceis de testar sozinhos, que é o tema da Aula 8.

## Prática

1. Instale: `flutter pub add flame_behaviors`.
2. Crie `lib/comportamentos/patrulha.dart`, `onda.dart` e `machuca_caramelo.dart`.
3. FAÇA: complete a `PatrulhaBehavior` (anda até a distância, vira e volta).
4. FAÇA: crie a `OndaBehavior` para o pombo voar subindo e descendo.
5. No caramelo, crie o método `levarDano()`: um quique para cima, um empurrão para trás e 1 segundo sem levar dano.
6. Crie as entidades `Gato` e `Pombo` e coloque 2 gatos no chão e 2 pombos no ar.

## Arquivos do exercício

- [`lib/comportamentos/patrulha.dart`](exercicio/lib/comportamentos/patrulha.dart)
- [`lib/comportamentos/machuca_caramelo.dart`](exercicio/lib/comportamentos/machuca_caramelo.dart)
- [`lib/entidades/gato.dart`](exercicio/lib/entidades/gato.dart)

## Pronto quando

- [ ] Gatos patrulham o chão e pombos voam em onda
- [ ] Encostar num inimigo faz o caramelo quicar e piscar
- [ ] Nenhum inimigo tem código de movimento próprio: tudo vem dos comportamentos
- [ ] O Pombo foi montado só reaproveitando comportamentos

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

