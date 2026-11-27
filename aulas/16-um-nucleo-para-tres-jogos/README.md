# Aula 16 · Um núcleo para três jogos

_Extrair do Caramelo Corre um pacote core_game com som, recordes, shader, comportamentos e game feel, para reaproveitar no top-down e no roguelike._

Usa: Aulas 5, 9, 10, 11 e 15

## Teoria

Os próximos dois jogos (uma aventura top-down e um roguelike) precisam de muita coisa que o Caramelo Corre já tem: a classe `Som`, os `Recordes`, o shader de tela, a patrulha, o tremor e a parada de impacto. Copiar e colar cria três versões que vão divergir. O caminho profissional é um **pacote local**.

#### A pasta da oficina

```
oficina3/
├─ core_game/          ← pacote: flutter create --template=package core_game
│  ├─ lib/core_game.dart          (só exports)
│  ├─ lib/src/som.dart, recordes.dart, efeito_tela.dart, sensacao.dart
│  ├─ lib/src/comportamentos/patrulha.dart, onda.dart
│  └─ shaders/tela.frag
├─ caramelo_corre/     ← plataforma (Partes 1 a 4)
├─ caramelo_bairro/    ← top-down (Parte 5)
└─ caramelo_masmorra/  ← roguelike (Parte 6)
```

Cada jogo usa o núcleo por caminho, sem publicar nada no pub.dev:

```
dependencies:
  core_game:
    path: ../core_game
```

#### O que entra no núcleo

- Só o que é **igual nos três jogos**. O caramelo de plataforma e o top-down se movem diferente: ficam em cada jogo.

- Coisas que variam por jogo viram **parâmetro**: `Recordes('corre')` e `Recordes('bairro')` salvam com chaves diferentes.

- O game feel do jogo (`tremer` e `congelar`) vira um **mixin** sobre `FlameGame`: cada jogo ganha os dois métodos com um `with Sensacao`.

Assets de pacote são acessados com o prefixo `packages/core_game/`. O shader passa a ser carregado de `packages/core_game/shaders/tela.frag`.

## Prática

1. Crie a pasta `oficina3/`, mova o `caramelo_corre` para dentro e crie o pacote com `flutter create --template=package core_game`.
2. No pacote, rode `flutter pub add flame flame_audio flame_behaviors shared_preferences`.
3. Mova `som.dart`, `efeito_tela.dart`, os comportamentos e o shader para o núcleo.
4. FAÇA: transforme `Recordes` numa classe com o nome do jogo como prefixo das chaves.
5. FAÇA: crie o mixin `Sensacao` com `tremer` e `congelar`.
6. Ligue o `caramelo_corre` ao núcleo, apague as cópias locais e confira que o jogo e o `flutter test` continuam funcionando.

## Arquivos do exercício


**core_game/lib/core_game.dart**

```
library core_game;

export 'src/comportamentos/onda.dart';
export 'src/comportamentos/patrulha.dart';
export 'src/efeito_tela.dart';
export 'src/recordes.dart';
export 'src/sensacao.dart';
export 'src/som.dart';
```

**core_game/lib/src/sensacao.dart**

```
import 'package:flame/components.dart';
import 'package:flame/effects.dart';
import 'package:flame/game.dart';

mixin Sensacao on FlameGame {
  double _congelado = 0;

  // FAÇA: congelar(segundos) e tremer({forca}) como na Aula 11

  @override
  void update(double dt) {
    // FAÇA: enquanto congelado, só desconte o tempo e não chame super.update
    super.update(dt);
  }
}
```

**core_game/lib/src/recordes.dart**

```
import 'package:shared_preferences/shared_preferences.dart';

class Recordes {
  const Recordes(this.jogo);
  final String jogo;          // 'corre', 'bairro', 'masmorra'

  String _chave(String nome) => '$jogo.$nome';

  // FAÇA: Future<int> ler(String nome)
  // FAÇA: Future<bool> salvarSeMelhor(String nome, int valor)
}
```

## Pronto quando

- [ ] O pacote core_game existe e o Caramelo Corre depende dele por caminho
- [ ] Não sobrou cópia de Som, Recordes, shader ou comportamentos no jogo
- [ ] flutter test continua passando
- [ ] O mixin Sensacao dá tremer e congelar ao jogo

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

