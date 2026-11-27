// Copiado de uma aula anterior do mesmo projeto.
import 'dart:ui';

class Golpe {
  const Golpe({
    required this.preparacao,
    required this.ativo,
    required this.recuperacao,
    required this.dano,
    required this.atordoa,
    required this.atordoaDefesa,
    required this.empurrao,
    required this.caixa,          // relativa aos pés, olhando para a direita
    this.baixo = false,
  });

  final int preparacao, ativo, recuperacao;
  final int dano, atordoa, atordoaDefesa;
  final double empurrao;
  final Rect caixa;
  final bool baixo;

  int get total => preparacao + ativo + recuperacao;
  bool estaAtivo(int q) => q > preparacao && q <= preparacao + ativo;
}

const golpes = {
  'soco_fraco': Golpe(preparacao: 4, ativo: 3, recuperacao: 7, dano: 40, atordoa: 14, atordoaDefesa: 9,
      empurrao: 6, caixa: Rect.fromLTWH(30, -120, 70, 24)),
  'soco_forte': Golpe(preparacao: 9, ativo: 4, recuperacao: 18, dano: 110, atordoa: 22, atordoaDefesa: 14,
      empurrao: 12, caixa: Rect.fromLTWH(30, -128, 92, 30)),
  // FAÇA: 'chute' (médio, alcance maior) e 'chute_baixo' (caixa perto do chão, baixo: true)
};

/// Área de dano por estado (relativa aos pés, olhando para a direita).
Rect areaDeDano(bool agachado) =>
    agachado ? const Rect.fromLTWH(-40, -100, 80, 100) : const Rect.fromLTWH(-36, -170, 72, 170);
