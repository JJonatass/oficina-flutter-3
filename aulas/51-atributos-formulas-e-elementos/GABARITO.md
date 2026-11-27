# Gabarito da Aula 51

## calcularDano

```dart
Resultado calcularDano(Lutador a, Lutador alvo, {double poder = 1.0, Elemento elemento = Elemento.normal,
    required Random rnd}) {
  var dano = a.ataque * poder - alvo.defesa / 2;
  dano *= 0.9 + rnd.nextDouble() * 0.2;
  final critico = rnd.nextDouble() < (5 + a.sorte / 4) / 100;
  if (critico) dano *= 2;
  final fraqueza = alvo.fraquezas.contains(elemento);
  final resistiu = alvo.resistencias.contains(elemento);
  if (fraqueza) dano *= 2;
  if (resistiu) dano *= 0.5;
  if (alvo.defendendo) dano *= 0.5;
  return Resultado(max(1, dano.round()), critico: critico, fraqueza: fraqueza, resistiu: resistiu);
}
```

## teste (expects)

```dart
final media = soma / (n - criticos);
    expect(media, inInclusiveRange(14.5, 15.5));
    expect(criticos / n, inInclusiveRange(0.09, 0.11));
```
