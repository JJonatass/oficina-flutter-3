// Copiado de uma aula anterior do mesmo projeto.
/// Tamanho de um bloco em pixels. Mude aqui para mudar a escala do jogo inteiro.
const double bloco = 16;   // FAÇA: depois da conversão, troque para 48

/// Converte blocos em pixels.
double b(double blocos) => blocos * bloco;

/// Resolução virtual: 20 × 11,25 blocos.
final double larguraTela = b(20);
final double alturaTela = b(11.25);
