# Gabarito da Aula 10

## lib/som.dart

```dart
static Future<void> carregar() => FlameAudio.audioCache
      .loadAll(['pulo.wav', 'osso.wav', 'dano.wav', 'tema.mp3']);

  static void efeito(String nome, {double volume = 0.7}) {
    if (!mudo) FlameAudio.play(nome, volume: volume);
  }

  static void tocarTema() {
    if (!mudo) FlameAudio.bgm.play('tema.mp3', volume: 0.35);
  }
```

## lib/main.dart

```dart
Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  FlameAudio.bgm.initialize();
  await Som.carregar();
  runApp(/* ... igual à Aula 7 ... */);
}

// TelaMenu, no botão Jogar:
onPressed: () async {
  Som.tocarTema();
  await Navigator.push(context, MaterialPageRoute(builder: (_) => const TelaJogo()));
  Som.pararTema();   // voltou ao menu
},
```

## pubspec.yaml (trecho)

```dart
assets:
    - assets/images/
    - assets/audio/
```
