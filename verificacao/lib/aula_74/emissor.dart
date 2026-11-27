// Copiado de uma aula anterior do mesmo projeto.
import 'dart:math';

import 'balas.dart';

class Emissor {
  Emissor({this.balas = 1, this.abertura = 0, this.angulo = 90, this.giro = 0, this.intervalo = 0.5,
      this.velocidade = 140, this.mirar = false, this.ondaAmplitude = 0, this.ondaFrequencia = 0, this.tipo = 0});
  final int balas, tipo;
  final double abertura, angulo, giro, intervalo, velocidade, ondaAmplitude, ondaFrequencia;   // graus
  final bool mirar;
  double _t = 0, _recarga = 0, _giroAcumulado = 0;

  void update(double dt, double ex, double ey, double nx, double ny, CampoDeBalas campo) {
    _t += dt;
    _recarga -= dt;
    if (_recarga > 0) return;
    _recarga += intervalo;
    // FAÇA: base = mirar ? atan2(ny - ey, nx - ex) : rad(angulo);
    //       base += rad(_giroAcumulado) + rad(ondaAmplitude) * sin(_t * ondaFrequencia);
    //       com 1 bala: só a base; com N: espalha de base - abertura/2 até base + abertura/2
    //       (se abertura >= 360, distribui sem repetir a primeira e a última)
    //       _giroAcumulado += giro
  }
}

double rad(double g) => g * pi / 180;
