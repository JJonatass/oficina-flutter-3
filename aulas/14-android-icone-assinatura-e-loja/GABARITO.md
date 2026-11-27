# Gabarito da Aula 14

## pubspec.yaml (ícone)

```dart
dev_dependencies:
  flutter_launcher_icons: any

flutter_launcher_icons:
  android: true
  ios: false
  image_path: "assets/icone.png"

# depois: dart run flutter_launcher_icons
```

## android/app/build.gradle.kts (trechos)

```dart
import java.util.Properties
import java.io.FileInputStream

val keystoreProperties = Properties()
val keystorePropertiesFile = rootProject.file("key.properties")
if (keystorePropertiesFile.exists()) {
    keystoreProperties.load(FileInputStream(keystorePropertiesFile))
}

android {
    // ...
    defaultConfig {
        applicationId = "br.com.seunome.caramelocorre"
        // ...
    }

    signingConfigs {
        create("release") {
            keyAlias = keystoreProperties["keyAlias"] as String
            keyPassword = keystoreProperties["keyPassword"] as String
            storeFile = keystoreProperties["storeFile"]?.let { file(it) }
            storePassword = keystoreProperties["storePassword"] as String
        }
    }
    buildTypes {
        release {
            signingConfig = signingConfigs.getByName("release")
        }
    }
}
```

## .gitignore (acrescentar)

```dart
android/key.properties
*.jks
```
