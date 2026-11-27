# Gabarito da Aula 44

## porcentagem e pegarPedaco

```dart
int porcentagem(SaveDoMundo s) {
    final chefes = s.mudancas.where((m) => m.startsWith('chefe:')).length;
    final feito = s.visitadas.length + s.pegos.length + chefes;
    final total = totalSalas + totalItens + totalChefes;
    return total == 0 ? 0 : (feito * 100 / total).floor();
  }

  bool pegarPedaco(SaveDoMundo s, String id) {
    if (!s.pegos.add(id)) return false;               // já tinha
    final pedacos = s.pegos.where((p) => p.contains('pedaco_coracao')).length;
    if (pedacos % 4 == 0) {
      s.vidaMax++;
      return true;                                   // o jogo enche a vida e mostra o aviso
    }
    return false;
  }
```

## Chefe que guarda habilidade

```dart
// ao entrar na sala do chefe (se 'chefe:morcego' não está em save.mudancas):
trancarPortas();                 // portas da sala viram sólidas
world.add(ChefeMorcego(aoVencer: () {
  save.mudancas.add('chefe:morcego');
  save.habilidades.add('pulo_duplo');
  destrancarPortas();
  mostrarAviso('Pulo duplo! Aperte pulo no ar.');
}));
```
