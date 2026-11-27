class Nivel {
  const Nivel(this.nome, this.atraso, this.defesa, this.punicao);
  final String nome;
  final int atraso;          // quadros
  final double defesa, punicao;
}

const niveis = [
  Nivel('Fácil', 24, 0.2, 0.1),
  Nivel('Médio', 16, 0.5, 0.4),
  Nivel('Difícil', 8, 0.8, 0.75),
];
