// Copiado de uma aula anterior do mesmo projeto.
class Porta {
  const Porta(this.nome, this.destino, this.chegada);
  final String nome;       // nome desta porta (objeto no mapa)
  final String destino;    // sala para onde leva
  final String chegada;    // porta onde o caramelo aparece na outra sala
}

class Sala {
  const Sala(this.nome, this.arquivo, this.portas);
  final String nome;
  final String arquivo;    // .tmx exportado pelo Ateliê de Mapas
  final List<Porta> portas;
}

const salas = {
  'entrada': Sala('entrada', 'entrada.tmx', [Porta('leste', 'corredor', 'oeste')]),
  'corredor': Sala('corredor', 'corredor.tmx', [
    Porta('oeste', 'entrada', 'leste'),
    Porta('leste', 'poco', 'oeste'),
    Porta('baixo', 'cisterna', 'cima'),
  ]),
  // FAÇA: poco, cisterna e galeria
};
