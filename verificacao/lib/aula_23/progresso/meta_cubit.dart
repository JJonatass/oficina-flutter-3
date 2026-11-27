import 'dart:convert';

import 'package:flutter_bloc/flutter_bloc.dart';
import 'package:shared_preferences/shared_preferences.dart';

class MetaEstado {
  const MetaEstado({this.moedas = 0, this.liberados = const {}});
  final int moedas;
  final Set<String> liberados;   // 'vida_extra', 'ima', 'caramelo_preto'

  Map<String, dynamic> toJson() => {'moedas': moedas, 'liberados': liberados.toList()};
  factory MetaEstado.fromJson(Map<String, dynamic> j) =>
      MetaEstado(moedas: j['moedas'] ?? 0, liberados: Set<String>.from(j['liberados'] ?? const []));
}

class MetaCubit extends Cubit<MetaEstado> {
  MetaCubit() : super(const MetaEstado());

  static const precos = {'vida_extra': 30, 'ima': 20, 'caramelo_preto': 60};

  // FAÇA: carregar(), ganhar(moedas), bool comprar(item) e _salvar()
}
