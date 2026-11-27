# Aula 1 · Ambiente e primeiro projeto Flame

_Sair do simulador: criar um projeto Flutter de verdade, instalar a Flame e rodar o jogo na web e no Android._

Usa: Oficina Flutter 2 · Parte 4 (Flame simplificado)

## Teoria

Na Oficina Flutter 2 o código rodava num simulador dentro do navegador, com uma Flame simplificada. Agora o jogo roda no **Flutter de verdade**: o código é compilado, usa a Flame completa e pode virar um app na loja.

#### O que muda

- **Ferramentas:** Flutter SDK, um editor (VS Code com as extensões Dart e Flutter) e o Chrome para testar na web. Para Android: Android Studio com um emulador, ou o celular com depuração USB.

- **Pacotes:** a Flame é um pacote do pub.dev. Você instala com `flutter pub add flame`, e o comando escreve a versão no `pubspec.yaml`.

- **Assets:** imagens ficam em `assets/images/` e precisam ser declaradas no `pubspec.yaml`. A Flame procura imagens nessa pasta por padrão.

- **Hot reload × hot restart:** o hot reload (`r`) troca o código sem reiniciar, mas o `onLoad` do jogo já rodou. Mudou algo que é montado no `onLoad`? Use o hot restart (`R`).

#### A menor estrutura de um jogo Flame

Um jogo Flame é uma classe que estende `FlameGame`, colocada na tela por um `GameWidget`. O `FlameGame` já traz um `world` (onde ficam as coisas do jogo) e uma `camera` (que decide o que aparece na tela).

```
void main() {
  runApp(GameWidget(game: CarameloGame()));
}

class CarameloGame extends FlameGame {
  @override
  Future<void> onLoad() async {
    world.add(TextComponent(text: 'Olá, Flame!'));
  }
}
```

#### Estrutura de pastas do projeto da oficina

```
caramelo_corre/
├─ pubspec.yaml
├─ assets/images/      ← sprites do caramelo (os mesmos da Oficina 2)
├─ lib/
│  ├─ main.dart
│  ├─ caramelo_game.dart
│  └─ componentes/     ← um arquivo por componente
└─ test/
```

O projeto inicial da oficina já vem com `lib/`, `assets/` e o `pubspec.yaml`. As pastas de plataforma (`web/`, `android/`) são geradas por você com `flutter create .`, que não apaga o que já existe.

Desde o Flutter 3.47, os widgets do Material (`Scaffold`, `ElevatedButton`, `MaterialApp`) saíram do SDK e viraram o pacote `material_ui`. Nas aulas que usam esses widgets, instale com `flutter pub add material_ui` e importe `package:material_ui/material_ui.dart`. O antigo `package:flutter/material.dart` ainda funciona, mas aparece como obsoleto no analisador.

## Prática

1. Instale o Flutter SDK e confira com `flutter doctor`. Para esta aula bastam o Flutter e o Chrome.
2. Baixe o **projeto inicial** (botão no topo da página) e descompacte numa pasta chamada `caramelo_corre`.
3. Dentro da pasta, gere as plataformas: `flutter create --platforms=web,android .`
4. Rode `flutter pub get` e depois `flutter run -d chrome`.
5. FAÇA: mude a cor do céu e o texto do título em `caramelo_game.dart`. Teste com hot reload e depois com hot restart, e repare na diferença.

## Arquivos do exercício

- [`lib/caramelo_game.dart`](exercicio/lib/caramelo_game.dart)

## Pronto quando

- [ ] O jogo abre no Chrome com o chão verde e o título
- [ ] Você sabe quando usar hot reload e quando usar hot restart
- [ ] As pastas web/ e android/ foram geradas pelo flutter create

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

