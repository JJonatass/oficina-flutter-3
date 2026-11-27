# Gabarito da Aula 39

## Pontuacao

```dart
void acerto() {
    combo++;
    _semAcertar = 0;
    if (combo > maiorCombo) maiorCombo = combo;
    pontos += 10 * combo.clamp(1, 10);
  }

  void quadro() {
    if (combo == 0) return;
    _semAcertar++;
    if (_semAcertar > 60) combo = 0;
  }
```

## Câmera e borda com dois jogadores

```dart
double get jogadoresX => jogadores.map((j) => j.chao.x).reduce(max);

// depois de mover a câmera (Trechos), segura os dois na tela:
for (final j in jogadores) {
  j.chao.x = j.chao.x.clamp(trechos.cameraX - 450, trechos.cameraX + 450);
}

// inimigo escolhe o alvo mais perto:
Brigao alvoMaisPerto(Brigao inimigo) => jogadores.where((j) => j.vida > 0)
    .reduce((a, b) => a.chao.distanceTo(inimigo.chao) < b.chao.distanceTo(inimigo.chao) ? a : b);
```
