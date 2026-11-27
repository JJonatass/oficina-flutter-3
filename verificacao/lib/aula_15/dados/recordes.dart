import 'package:shared_preferences/shared_preferences.dart';

class Recordes {
  static const _chaveOssos = 'recorde_ossos';

  static Future<int> lerOssos() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getInt(_chaveOssos) ?? 0;
  }

  /// Salva se for melhor e devolve true quando bateu o recorde.
  static Future<bool> salvarSeMelhor(int ossos) async {
    // FAÇA
    return false;
  }
}
