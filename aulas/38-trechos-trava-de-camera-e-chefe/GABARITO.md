# Gabarito da Aula 38

## Trechos.update

```dart
@override
  void update(double dt) {
    final g = game;
    if (atual >= lista.length) return;
    final t = lista[atual];
    if (!travado) {
      cameraX = (g.jogadoresX - 200).clamp(cameraX, t.fimX - 480);   // só avança
      if (cameraX >= t.fimX - 480 - 1) {
        travado = true;
        onda = 0;
        g.soltarOnda(t.ondas[0]);
      }
    } else if (g.semInimigos) {
      onda++;
      if (onda < t.ondas.length) {
        g.soltarOnda(t.ondas[onda]);
      } else {
        travado = false;
        atual++;
        g.overlays.add('siga');           // some sozinho depois de 2 s
      }
    }
    g.camera.viewfinder.position = Vector2(cameraX, 270);
  }
// Os jogadores ficam presos à tela: chao.x entre cameraX - 450 e cameraX + 450.
```

## Chefe: aviso e padrões

```dart
enum PadraoChefe { investida, pisao, arranhoes }

int _aviso = 0;
PadraoChefe? _proximo;

void escolherAtaque() {
  final opcoes = metadeVida
      ? [PadraoChefe.investida, PadraoChefe.pisao, PadraoChefe.arranhoes, PadraoChefe.investida]
      : [PadraoChefe.arranhoes, PadraoChefe.pisao, PadraoChefe.investida];
  _proximo = opcoes[rnd.nextInt(opcoes.length)];
  _aviso = metadeVida ? 18 : 25;           // quadros piscando antes do golpe
}

// no quadro(): enquanto _aviso > 0 -> pisca (opacity alterna) e _aviso--;
// quando chega a 0 -> executa _proximo.
// Ao cair para metade da vida pela primeira vez: metadeVida = true; chamar 2 gatos; barra muda de cor.
```
