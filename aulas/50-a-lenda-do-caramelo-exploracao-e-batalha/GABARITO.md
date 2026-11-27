# Gabarito da Aula 50

## Batalha (métodos) e ações

```dart
void comecar() {
    ordem = [...herois, ...inimigos].where((l) => l.vivo).toList()
      ..sort((a, b) => b.velocidade.compareTo(a.velocidade));
    vez = 0;
    fase = Fase.escolhendo;
  }

  Future<void> executar(Acao a) async {
    if (fase != Fase.escolhendo) return;          // ignora toque duplo
    fase = Fase.executando;
    await a.executar(this);
    if (inimigos.every((i) => !i.vivo)) { fase = Fase.vitoria; return; }
    if (herois.every((h) => !h.vivo)) { fase = Fase.derrota; return; }
    avancar();
    fase = Fase.escolhendo;
  }

  void avancar() {
    do {
      vez++;
      if (vez >= ordem.length) comecar();         // nova rodada, nova ordem
    } while (!atual.vivo);
    atual.defendendo = false;
  }

class Atacar extends Acao {
  Atacar(super.autor, super.alvos);
  @override
  Future<void> executar(Batalha b) async {
    final alvo = alvos.first;
    final dano = calcularDano(autor, alvo);        // fórmula da Aula 51
    alvo.vida = (alvo.vida - dano).clamp(0, alvo.vidaMax);
    b.registro.add('${autor.nome} atacou ${alvo.nome}: $dano de dano');
  }
}

class Defender extends Acao {
  Defender(Lutador autor) : super(autor, [autor]);
  @override
  Future<void> executar(Batalha b) async {
    autor.defendendo = true;                      // dano recebido pela metade até a próxima vez dele
    b.registro.add('${autor.nome} se defende');
  }
}
// A tela espera a animação (await) dentro de executar: a lógica pura só calcula; a TelaBatalha
// escuta o registro e anima golpe, número de dano e barra de vida.
```
