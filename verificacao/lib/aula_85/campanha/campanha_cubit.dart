import 'dart:convert';

import 'package:flutter_bloc/flutter_bloc.dart';
import 'package:shared_preferences/shared_preferences.dart';

class Campanha {
  const Campanha({this.fases = const {}, this.habilidades = const {}, this.moedas = 0, this.missao = 0});
  final Set<int> fases;              // fases de plataforma concluídas
  final Set<String> habilidades;     // 'pulo_duplo', 'corrida'
  final int moedas;
  final int missao;

  Map<String, dynamic> toJson() => {
        'fases': fases.toList(), 'habilidades': habilidades.toList(),
        'moedas': moedas, 'missao': missao,
      };
  factory Campanha.fromJson(Map<String, dynamic> j) => Campanha(
        fases: Set<int>.from(j['fases'] ?? const []),
        habilidades: Set<String>.from(j['habilidades'] ?? const []),
        moedas: j['moedas'] ?? 0,
        missao: j['missao'] ?? 0,
      );
}

class CampanhaCubit extends Cubit<Campanha> {
  CampanhaCubit() : super(const Campanha());

  static const recompensas = {1: 'pulo_duplo', 2: 'corrida'};

  // FAÇA: carregar(), _salvar(), concluirFase(n, ossos), ganharMoedas(m)
}
