import 'dart:convert';

import 'package:flutter_bloc/flutter_bloc.dart';
import 'package:shared_preferences/shared_preferences.dart';

class BairroEstado {
  const BairroEstado({this.itens = const [], this.missao = 0});
  final List<String> itens;   // 'chave', 'osso_dourado'
  final int missao;           // 0 nada, 1 aceitou, 2 achou a chave, 3 concluída

  Map<String, dynamic> toJson() => {'itens': itens, 'missao': missao};
  factory BairroEstado.fromJson(Map<String, dynamic> j) => BairroEstado(
        itens: List<String>.from(j['itens'] ?? const []),
        missao: j['missao'] ?? 0,
      );
}

class BairroCubit extends Cubit<BairroEstado> {
  BairroCubit() : super(const BairroEstado());

  // FAÇA: carregar(), _salvar(), pegar(item), entregar(item), avancarMissao(n)
}
