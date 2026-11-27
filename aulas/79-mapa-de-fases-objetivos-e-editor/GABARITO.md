# Gabarito da Aula 79

## estrelas

```dart
int estrelasMatch3(Objetivo o, Partida p, int p2, int p3) {
  final coletou = o.coletar.entries.every((e) => (p.coletados[e.key] ?? 0) >= e.value);
  final cumpriu = coletou && p.pontos >= o.pontosMin && p.jogadasUsadas <= o.jogadas;
  if (!cumpriu) return 0;
  if (p.pontos >= p3) return 3;
  if (p.pontos >= p2) return 2;
  return 1;
}

int estrelasSokoban({required bool resolveu, required int empurroes, required int otimo}) {
  if (!resolveu) return 0;
  if (empurroes <= otimo) return 3;
  if (empurroes <= (otimo * 1.5).floor()) return 2;
  return 1;
}
// Obs.: o resolvedor da Aula 78 minimiza passos; para o ótimo em empurrões, rode a busca
// contando só empurrões como custo (Dijkstra com custo 0 para andar e 1 para empurrar).
```
