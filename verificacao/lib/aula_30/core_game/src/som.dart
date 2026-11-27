// Copiado de uma aula anterior do mesmo projeto.
import 'package:flame_audio/flame_audio.dart';

class Som {
  static bool mudo = false;

  static Future<void> carregar() {
    // FAÇA: pré-carregue os 4 arquivos
    throw UnimplementedError();
  }

  static void efeito(String nome, {double volume = 0.7}) {
    // FAÇA: toque, a menos que esteja mudo
  }

  static void tocarTema() {
    // FAÇA
  }

  static void pararTema() => FlameAudio.bgm.stop();

  static void alternarMudo() {
    mudo = !mudo;
    mudo ? FlameAudio.bgm.pause() : FlameAudio.bgm.resume();
  }
}
