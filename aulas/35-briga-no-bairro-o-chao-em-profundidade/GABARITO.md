# Gabarito da Aula 35

## Brigao.quadro e acerta

```dart
void quadro() {
    final c = controle;
    if (!noAr) {
      final vx = ((c.dir ? 1 : 0) - (c.esq ? 1 : 0)) * 4.0;
      final vp = ((c.baixo ? 1 : 0) - (c.cima ? 1 : 0)) * 2.5;
      chao.x += vx;
      chao.y += vp;
      if (vx != 0 && (vx > 0) != olhaDireita) { olhaDireita = vx > 0; flipHorizontally(); }
      if (c.atual.chute && !noAr) vz = 14;        // pulo no botão de pulo (L na Briga)
    }
    if (noAr || vz > 0) {
      z += vz;
      vz -= 0.9;
      if (z <= 0) { z = 0; vz = 0; }
    }
    chao.y = chao.y.clamp(pMin, pMax);
    position.setValues(chao.x, chao.y - z);
    priority = chao.y.toInt();
  }

  bool acerta(Brigao alvo, Rect caixaGolpe, Rect caixaDano) {
    if ((chao.y - alvo.chao.y).abs() > faixa) return false;
    return caixaGolpe.overlaps(caixaDano);
  }
// Na Briga, cima/baixo andam em profundidade; o pulo vai para um botão (L).
```
