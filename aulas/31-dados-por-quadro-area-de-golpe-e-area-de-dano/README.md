# Aula 31 · Dados por quadro: área de golpe e área de dano

_Cada golpe vira uma tabela de quadros (preparação, ativo, recuperação) com área de golpe, dano, atordoamento e empurrão, e o acerto é checado quadro a quadro._

Usa: Aulas 11 e 30

## Teoria

Nos jogos de luta profissionais, os golpes não são programados com `if` espalhados: são **dados**. Cada golpe tem uma ficha, e a ficha decide tudo.

#### As três fases de um golpe

Fase | O que acontece | Soco fraco | Soco forte | 

Preparação | O braço sobe; ainda não machuca | 4 quadros | 9 quadros | 

Ativo | A área de golpe existe e pode acertar | 3 quadros | 4 quadros | 

Recuperação | Voltando; o lutador fica vulnerável | 7 quadros | 18 quadros | 

É isso que equilibra o jogo: o soco forte dá mais dano, mas demora para sair e deixa quem errou exposto.

#### Duas caixas diferentes

- **Área de dano** (hurtbox): onde o lutador **pode ser atingido**. Muda com o estado: agachado, ela fica mais baixa.

- **Área de golpe** (hitbox): onde o golpe **machuca**. Só existe nos quadros ativos e fica na frente do lutador.

Um golpe acerta quando a área de golpe de um encosta na área de dano do outro. Não usamos a colisão da Flame aqui: são poucos retângulos, testados no passo fixo, na ordem certa, para o resultado ser sempre o mesmo.

#### O que acontece no acerto

- **Atordoamento** (hitstun): quadros em que quem apanhou não pode agir. Se for maior que a recuperação de quem bateu, sobra tempo para outro golpe: é assim que nascem os **combos**.

- **Defesa**: segurando para trás, toma só um arranhão (dano pequeno) e um atordoamento menor (blockstun). Golpes baixos só são defendidos agachado.

- **Parada de impacto**: os dois congelam alguns quadros (Aula 11). É o que dá "peso" ao soco.

Ligue o modo depuração para desenhar as caixas: azul para a área de dano, vermelho para a de golpe. Todo jogo de luta profissional tem essa tela.

## Prática

1. Crie `lib/golpes.dart` com a classe `Golpe` e a tabela de golpes.
2. FAÇA: complete a ficha do chute e do chute baixo (o baixo só é defendido agachado).
3. Ligue os botões: J soco fraco, K soco forte, L chute (com S segurado, L vira chute baixo).
4. FAÇA: complete `verificarAcerto` no jogo: hitbox ativa contra hurtbox, defesa, dano, atordoamento, empurrão e parada de impacto.
5. Desenhe as caixas no modo depuração e confira cada golpe quadro a quadro (deixe o jogo em câmera lenta com um multiplicador no passo).
6. Encontre um combo: um golpe cujo atordoamento seja maior que a recuperação do golpe seguinte.

## Arquivos do exercício

- [`lib/golpes.dart`](exercicio/lib/golpes.dart)

**lib/luta_game.dart (acertos)**

```
int _congelado = 0;

  void quadroDeLuta() {
    if (_congelado > 0) { _congelado--; return; }   // parada de impacto
    p1.quadro();
    p2.quadro();
    verificarAcerto(p1, p2);
    verificarAcerto(p2, p1);
  }

  /// Retângulo de uma caixa local no mundo, espelhado se o lutador olha para a esquerda.
  Rect noMundo(Lutador l, Rect r) {
    final x = l.olhaDireita ? r.left : -r.right;
    return Rect.fromLTWH(l.position.x + x, l.position.y + r.top, r.width, r.height);
  }

  void verificarAcerto(Lutador a, Lutador d) {
    final g = a.golpeAtual;
    if (g == null || a.jaAcertou || !g.estaAtivo(a.quadroNoEstado)) return;
    // FAÇA: se noMundo(a, g.caixa) sobrepõe noMundo(d, areaDeDano(d.agachado)):
    //   - defendeu? (segurando para trás e, se g.baixo, agachado) -> blockstun + dano/8
    //   - senão -> dano, atordoa, empurrão, _congelado = 6, tremer()
    //   - a.jaAcertou = true
  }
```

## Pronto quando

- [ ] Soco fraco, soco forte, chute e chute baixo seguem suas fichas de quadros
- [ ] As caixas aparecem no modo depuração e acertam só nos quadros ativos
- [ ] Defender em pé para golpes altos e agachado para o chute baixo funciona
- [ ] A turma achou pelo menos um combo de 2 golpes

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

