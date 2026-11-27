# Aula 14 · Android: ícone, assinatura e loja

_Tela cheia na horizontal, nome e ícone do app, chave de assinatura e o pacote .aab para a Play Store._

Usa: Aula 7

## Teoria

Para virar app no celular, o jogo precisa de identidade (nome, ícone, identificador único) e de uma **assinatura digital** que prova que as atualizações vêm de você.

#### Tela cheia e horizontal

```
Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await Flame.device.fullScreen();
  await Flame.device.setLandscape();
  runApp(...);
}
```

#### Identidade do app

- **applicationId** em `android/app/build.gradle.kts`: um nome único e permanente, como `br.com.seunome.caramelocorre`. Depois de publicado, não muda mais.

- **Nome visível**: `android:label` no `AndroidManifest.xml`.

- **Ícone**: o pacote `flutter_launcher_icons` gera todos os tamanhos a partir de uma imagem de 1024×1024.

#### Assinatura

A chave fica num arquivo `.jks` criado com o `keytool` (vem com o Java do Android Studio). As senhas ficam em `android/key.properties`, que **nunca vai para o GitHub**. Perdeu a chave? Sem o Play App Signing, não dá mais para atualizar o app.

#### APK ou AAB

- `flutter build apk --release`: um arquivo para instalar direto no celular dos colegas.

- `flutter build appbundle`: o formato que a Play Store pede. Comece pelo teste interno, que libera o app para até 100 testadores por e-mail.

A conta de desenvolvedor da Play Console tem uma taxa única. Para a turma, o APK compartilhado e o teste interno de uma conta da instituição costumam bastar.

## Prática

1. Ponha tela cheia e horizontal no `main`.
2. Troque o `applicationId` e o `android:label`.
3. FAÇA: gere o ícone com `flutter_launcher_icons` (veja o gabarito).
4. Crie a chave com o `keytool`, o `key.properties`, e ligue a assinatura no `build.gradle.kts`.
5. Adicione `android/key.properties` e `*.jks` ao `.gitignore`.
6. Gere o APK, instale num celular e jogue. Se tiver conta, envie o .aab para o teste interno.

## Arquivos do exercício


**Terminal**

```
keytool -genkey -v -keystore ~/caramelo.jks -keyalg RSA -keysize 2048 \
        -validity 10000 -alias caramelo
```

**android/key.properties**

```
storePassword=SUA_SENHA
keyPassword=SUA_SENHA
keyAlias=caramelo
storeFile=/caminho/para/caramelo.jks
```

## Pronto quando

- [ ] O app abre em tela cheia e na horizontal
- [ ] Nome e ícone são os do Caramelo Corre
- [ ] O APK de release instala e roda num celular
- [ ] key.properties e .jks estão fora do Git

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

