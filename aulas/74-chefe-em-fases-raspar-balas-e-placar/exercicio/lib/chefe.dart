import 'emissor.dart';

enum FaseChefe { fase1, transicao, fase2, fase3, derrotado }

class Chefe {
  Chefe(this.vidaMax, this.emissores) : vida = vidaMax;
  final int vidaMax;
  final Map<FaseChefe, List<Emissor>> emissores;
  int vida;
  FaseChefe fase = FaseChefe.fase1;
  FaseChefe? _proxima;
  double _tTransicao = 0;
  void Function()? limparBalas;

  bool get invulneravel => fase == FaseChefe.transicao;

  void levarDano(int d) {
    // FAÇA: ignora se invulnerável; desconta; se cruzou 70% ou 35%, entra em transição para a fase seguinte;
    //       se chegou a 0, derrotado (e limpa as balas)
  }

  void update(double dt) {
    // FAÇA: na transição, conta 2 s e vai para _proxima
  }

  List<Emissor> get emissoresAtivos => emissores[fase] ?? const [];
}
