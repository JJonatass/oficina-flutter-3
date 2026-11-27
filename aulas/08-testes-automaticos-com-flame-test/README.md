# Aula 8 · Testes automáticos com flame_test

_Testar regras do cubit e comportamentos sem abrir o jogo, para mudar o código sem medo de quebrar._

Usa: Aulas 5 e 6

## Teoria

Cada mudança no jogo pode quebrar algo que funcionava: o pulo, a contagem de vidas, a patrulha. Testar tudo na mão a cada vez é lento. Testes automáticos rodam em segundos com `flutter test`.

#### Três níveis

Tipo | Ferramenta | Exemplo | 

Regra pura | `test()` | Perder a 3ª vida muda o status para perdeu | 

Componente num jogo | `testWithFlameGame()` | A patrulha anda 15 px em meio segundo | 

Imagem | `testGolden()` | A cena renderizada é igual à imagem salva | 

#### O jogo dentro do teste

`testWithFlameGame` entrega um `FlameGame` já inicializado. Você adiciona componentes, espera com `await game.ready()` e avança o tempo chamando `game.update(dt)` à mão. Nada depende do relógio real: 0,5 segundo de jogo roda em microssegundos.

```
testWithFlameGame('patrulha anda para a direita', (game) async {
  final e = EntidadeTeste(position: Vector2(100, 0),
      behaviors: [PatrulhaBehavior(distancia: 30, velocidade: 30)]);
  game.world.add(e);
  await game.ready();
  game.update(0.5);
  expect(e.position.x, closeTo(115, 0.01));
});
```

`PositionedEntity` é uma classe abstrata: no teste, crie uma subclasse mínima só para receber os comportamentos.

```
class EntidadeTeste extends PositionedEntity {
  EntidadeTeste({super.position, super.size, super.behaviors});
}
```

Por isso os comportamentos da Aula 5 são genéricos: dá para testá-los numa entidade vazia, sem carregar sprites.

## Prática

1. Instale: `flutter pub add dev:flame_test`.
2. Crie `test/jogo_cubit_test.dart` e `test/patrulha_test.dart`.
3. FAÇA: escreva os testes marcados com FAÇA.
4. Rode `flutter test` e veja todos passarem.
5. Quebre a regra de propósito (ex.: troque `vidas <= 0` por `vidas < 0`) e veja o teste falhar. Depois desfaça.

## Arquivos do exercício

- [`test/jogo_cubit_test.dart`](exercicio/test/jogo_cubit_test.dart)
- [`test/patrulha_test.dart`](exercicio/test/patrulha_test.dart)

## Pronto quando

- [ ] flutter test roda pelo menos 5 testes passando
- [ ] Você viu um teste falhar ao quebrar uma regra
- [ ] Os testes não carregam imagens nem abrem janela

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

