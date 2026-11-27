# Gabarito da Aula 54

## simular (laço) e nível

```dart
while (b.fase != Fase.vitoria && b.fase != Fase.derrota && t < 200) {
      final eu = b.atual;
      final acao = eu.heroi ? iaHeroi(eu, b, rnd) : iaInimigo(eu, b, rnd);
      await b.executar(acao);
      t++;
    }
    if (b.fase == Fase.vitoria) vitorias++;
    turnos += t;
    final total = b.herois.fold<int>(0, (s, h) => s + h.vidaMax);
    final resto = b.herois.fold<int>(0, (s, h) => s + h.vida);
    vida += resto / total;

// Experiência e nível
int expParaNivel(int n) => 10 * n * n;

void ganharExp(Heroi h, int exp) {
  h.exp += exp;
  while (h.exp >= expParaNivel(h.nivel + 1)) {
    h.nivel++;
    final c = h.crescimento;            // ex.: caramelo: vida +8, ataque +3, defesa +2, velocidade +1
    h.vidaMax += c.vida; h.ataque += c.ataque; h.defesa += c.defesa; h.velocidade += c.velocidade;
    h.vida = h.vidaMax;                 // subir de nível cura
  }
}
// Rodar no teste: print(await simular(1000, criarEsgotoNivel7, iaHeroiSimples, iaRegrasDoTipo));
```
