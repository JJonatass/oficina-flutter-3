class Pontuacao {
  int pontos = 0;
  int combo = 0;
  int maiorCombo = 0;
  int _semAcertar = 0;      // quadros desde o último acerto

  void acerto() {
    // FAÇA: soma o combo, guarda o maior e soma 10 × combo (até ×10)
  }

  void derrotou(String tipo) {
    pontos += switch (tipo) {
      'gato' => 100,
      'grandao' => 300,
      'pombo' => 150,
      'lider' => 500,
      'chefe' => 5000,
      _ => 100,
    };
  }

  /// Chamado a cada quadro de lógica.
  void quadro() {
    // FAÇA: depois de 60 quadros sem acertar, o combo volta a 0
  }
}
