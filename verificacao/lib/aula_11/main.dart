// Copiado de uma aula anterior do mesmo projeto.
import 'package:material_ui/material_ui.dart';
import 'package:flutter_bloc/flutter_bloc.dart';

import 'estado/jogo_cubit.dart';
import 'telas/tela_menu.dart';

void main() {
  runApp(BlocProvider(
    create: (_) => JogoCubit(),
    child: const MaterialApp(debugShowCheckedModeBanner: false, home: TelaMenu()),
  ));
}
