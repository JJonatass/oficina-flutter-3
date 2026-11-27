# Caramelo Corre

Projeto inicial da Oficina Flutter 3 (Flame de verdade).

## Primeiros passos

1. Instale o Flutter SDK e rode `flutter doctor`.
2. Dentro desta pasta, gere as plataformas:

       flutter create --platforms=web,android .

3. Baixe os pacotes e rode no Chrome:

       flutter pub get
       flutter run -d chrome

As versões dos pacotes estão como `any` no pubspec.yaml: o `flutter pub get`
escolhe as mais novas compatíveis com o seu Flutter. Para fixar as versões,
rode `flutter pub add flame` (ele escreve a versão exata).

## Sprites

Os sprites em `assets/images/` são os mesmos da Oficina Flutter 2
(o vira-lata caramelo, ossos, gato, pombo, céu e cenário), em quadros de 16×16.

## Créditos de som

(Anote aqui a origem e a licença dos sons que você usar na Aula 10.)
