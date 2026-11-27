# Aula 36 · Cadeia de golpes, derrubar e arremessar

_Soco, soco, soco e finalizador apertando o mesmo botão, inimigos derrubados e invencíveis ao levantar, e agarrar para arremessar um gato em cima dos outros._

Usa: Aulas 31, 32 e 35

## Teoria

No beat ’em up, o jogador aperta pouco botão e tem que se sentir forte. O combate é feito para isso.

#### Cadeia no mesmo botão

Apertar soco várias vezes encadeia golpes diferentes: jab, jab, gancho, **finalizador**. Cada golpe da cadeia só vira o próximo se o anterior acertou e se o botão foi apertado dentro de uma janela (buffer da Aula 32). O finalizador derruba e empurra para longe.

```
soco 1 (acertou) → soco 2 (acertou) → gancho (acertou) → finalizador: derruba
          errou em qualquer ponto → a cadeia volta ao começo
```

#### Derrubado e levantando

- O inimigo derrubado voa em arco (z sobe e cai) e fica no chão alguns quadros.

- Ao levantar, fica **invencível** por uns 30 quadros, piscando. Sem isso, dá para prender um inimigo no chão para sempre.

#### Agarrar e arremessar

Andar contra um inimigo atordoado e encostar nele **agarra**. Soco agarrado dá joelhadas; para trás + soco **arremessa** o inimigo por cima do ombro. O corpo arremessado vira um projétil com área de golpe: derruba quem estiver no caminho, na mesma faixa.

#### Contador de combo

Cada acerto soma 1 ao contador; se passar 60 quadros sem acertar, ele zera. O número grande na tela ("12 GOLPES!") é recompensa pura e entra na pontuação da Aula 39.

Inimigos também apanham em grupo: um golpe acerta **todos** que estiverem na área e na faixa. Uma lista `jaAcertou` por golpe evita acertar o mesmo inimigo duas vezes no mesmo golpe.

## Prática

1. Acrescente à tabela de golpes a cadeia `soco1`, `soco2`, `gancho` e `finalizador`.
2. FAÇA: complete a lógica da cadeia no `Caramelo` (só avança se acertou e o botão veio na janela).
3. FAÇA: estados derrubado e levantando no inimigo, com arco no ar e invencibilidade piscando.
4. Crie o agarrão e o arremesso; o corpo arremessado derruba outros gatos na mesma faixa.
5. Mostre o contador de combo grande no canto, sumindo depois de 1 segundo sem acertos.
6. Faça uma pessoa da turma jogar sem instruções e veja se ela descobre a cadeia sozinha.

## Arquivos do exercício


**lib/caramelo_briga.dart (cadeia)**

```
const cadeia = ['soco1', 'soco2', 'gancho', 'finalizador'];

class CarameloBriga extends Brigao {
  CarameloBriga({required super.x, required super.p});

  int _elo = 0;              // posição na cadeia
  bool _acertouElo = false;
  String? golpeNome;
  int quadroGolpe = 0;
  final jaAcertou = <Brigao>{};

  void apertouSoco() {
    final g = golpeNome == null ? null : golpes[golpeNome];
    // FAÇA:
    // - parado: começa em cadeia[0]
    // - no meio de um golpe que acertou, depois dos quadros ativos: vai para o próximo elo
    // - se errou ou já está no finalizador: ignora (o buffer da Aula 32 guarda o aperto)
  }

  void comecarGolpe(String nome) {
    golpeNome = nome;
    quadroGolpe = 0;
    _acertouElo = false;
    jaAcertou.clear();
  }

  void registrarAcerto(Brigao alvo) {
    jaAcertou.add(alvo);
    _acertouElo = true;
    // FAÇA: o finalizador derruba (alvo.derrubar(direcao)); os outros só atordoam
  }
}
```

## Pronto quando

- [ ] Apertar soco encadeia jab, jab, gancho e finalizador quando os golpes acertam
- [ ] Errar um golpe volta a cadeia ao começo
- [ ] Inimigos derrubados voam em arco e levantam invencíveis
- [ ] O arremesso derruba outros gatos e o contador de combo aparece

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

