# Aula 33 · Vida, rounds e a tela de luta

_Barra de vida com dano atrasado, relógio de 99, melhor de 3 rounds, anúncios de ROUND e LUTE!, câmera lenta no nocaute e a interface em Flutter._

Usa: Aulas 6, 7, 10 e 31

## Teoria

A tela de luta tem uma linguagem visual que todo jogador conhece. Seguir essa linguagem faz o jogo parecer profissional na hora.

#### A barra de vida que "derrete"

Quando o lutador apanha, a barra amarela cai na hora, mas um pedaço vermelho atrás dela demora meio segundo para acompanhar. O jogador vê **quanto** o golpe tirou. São dois valores: `vida` e `vidaMostrada`, que desce devagar até alcançar a outra.

#### Rounds no estado

O `LutaCubit` guarda vidas, relógio, rounds ganhos e a **fase** da luta:

```
apresentando ("ROUND 1") → lutando → nocaute ou tempo esgotado → fim do round
→ próximo round ou fim da luta (melhor de 3)
```

Só na fase **lutando** os comandos valem e o relógio anda. Isso evita golpe depois do KO e luta começando antes do "LUTE!".

#### O nocaute

- **Câmera lenta:** por 1 segundo, o passo fixo roda a um quarto da velocidade (multiplicador no acumulado).

- **Tela branca de 2 quadros** e o tremor mais forte (Aulas 9 e 11).

- Quem venceu faz a animação de vitória; o perdedor fica caído.

#### Interface em Flutter

A barra, o relógio, os rounds e os anúncios são um overlay Flutter com `BlocBuilder` (Aula 7). Os anúncios usam animação de escala e opacidade do próprio Flutter, sem tocar no jogo.

Tempo esgotado: vence quem tem mais vida. Empate de vida dá round para os dois; empate na luta toda pede um round extra.

## Prática

1. Crie o `LutaCubit` com vidas, relógio, rounds e fase.
2. FAÇA: complete `fimDoRound` com melhor de 3 e as regras de tempo esgotado.
3. Crie o overlay `TelaLuta`: duas barras espelhadas com dano atrasado, relógio no meio e bolinhas de rounds.
4. Mostre ROUND 1 e LUTE! antes de liberar os comandos, e K.O. no nocaute.
5. FAÇA: câmera lenta de 1 segundo no nocaute.
6. Ao fim da luta, mostre vencedor, botão Revanche e botão Menu.

## Arquivos do exercício

- [`lib/estado/luta_cubit.dart`](exercicio/lib/estado/luta_cubit.dart)

## Pronto quando

- [ ] A barra amarela cai na hora e a vermelha acompanha depois
- [ ] ROUND e LUTE! aparecem antes dos comandos valerem
- [ ] Relógio, tempo esgotado e melhor de 3 funcionam, inclusive empates
- [ ] O nocaute tem câmera lenta, tremor e animação de vitória

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

