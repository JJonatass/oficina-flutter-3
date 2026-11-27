// Copiado de uma aula anterior do mesmo projeto.
import 'dart:convert';

import 'package:shared_preferences/shared_preferences.dart';

class SaveDoMundo {
  SaveDoMundo({
    this.sala = 'entrada',
    this.banco = 'banco_entrada',
    Set<String>? habilidades,
    this.vidaMax = 3,
    Set<String>? pegos,
    Set<String>? mudancas,
    Set<String>? visitadas,
  })  : habilidades = habilidades ?? {},
        pegos = pegos ?? {},
        mudancas = mudancas ?? {},
        visitadas = visitadas ?? {'entrada'};

  String sala, banco;
  int vidaMax;
  final Set<String> habilidades, pegos, mudancas, visitadas;

  Map<String, dynamic> toJson() => {
        'sala': sala, 'banco': banco, 'vidaMax': vidaMax,
        'habilidades': habilidades.toList(), 'pegos': pegos.toList(),
        'mudancas': mudancas.toList(), 'visitadas': visitadas.toList(),
      };

  factory SaveDoMundo.fromJson(Map<String, dynamic> j) => SaveDoMundo(
        sala: j['sala'] ?? 'entrada',
        banco: j['banco'] ?? 'banco_entrada',
        vidaMax: j['vidaMax'] ?? 3,
        habilidades: Set<String>.from(j['habilidades'] ?? const []),
        pegos: Set<String>.from(j['pegos'] ?? const []),
        mudancas: Set<String>.from(j['mudancas'] ?? const []),
        visitadas: Set<String>.from(j['visitadas'] ?? const ['entrada']),
      );

  static String chave(int espaco) => 'tuneis.save.$espaco';

  Future<void> salvar(int espaco) async {
    // FAÇA
  }

  static Future<SaveDoMundo?> carregar(int espaco) async {
    // FAÇA: null se o espaço estiver vazio
    return null;
  }
}
