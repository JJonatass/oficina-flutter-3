# Aula 32 · Comandos especiais e combos

_Histórico de comandos dos últimos quadros, leitura de meia-lua (↓↘→ + soco), corrida com dois toques, cancelamento de golpes e o Latido Sônico como projétil._

Usa: Aulas 21 e 31

## Teoria

O golpe especial é a assinatura dos jogos de luta: uma sequência de direções seguida de um botão. O caramelo ganha o **Latido Sônico**, uma onda que atravessa a arena, com o comando **↓ ↘ → + soco** (a "meia-lua").

#### A notação numérica

Jogadores de luta escrevem direções com os números do teclado numérico, sempre do ponto de vista de quem **olha para a direita**:

```
7 8 9      ↖ ↑ ↗
4 5 6      ← · →        meia-lua para a frente = 2 3 6 + P
1 2 3      ↙ ↓ ↘        corrida = 6 6
```

Se o lutador olha para a esquerda, a direção é espelhada antes de ir para o histórico: assim o mesmo comando funciona dos dois lados.

#### O histórico de comandos

A cada quadro, o `Controle` guarda a direção atual (1 a 9) e os botões apertados naquele quadro numa fila dos últimos 30 quadros. Para reconhecer a meia-lua, procura-se de trás para frente: um 6, antes dele um 3, antes um 2, tudo dentro de uns 15 quadros, e um soco nos últimos 4. Essa folga é o que torna o comando possível para gente de verdade.

#### Cancelamento

Alguns golpes podem ser **cancelados** em outro durante os quadros ativos, se acertaram. Soco fraco cancelado no Latido Sônico vira o combo clássico: o fraco atordoa, e o especial sai antes de o oponente se recuperar.

#### Pequenas regras que fazem diferença

- **Buffer de botão:** um golpe apertado alguns quadros antes do fim do anterior é guardado e sai assim que der.

- **Prioridade:** se a leitura achar um especial e um golpe normal no mesmo quadro, o especial vence.

- **Toque:** no celular, um botão "especial" faz o comando direto, e a meia-lua desenhada no direcional também vale.

## Prática

1. Crie `lib/controle.dart` com o histórico de 30 quadros.
2. FAÇA: complete `leuMeiaLua` e `leuCorrida`.
3. Troque os booleanos do lutador pelo `Controle`, alimentado pelo teclado (P1) ou pela IA (Aula 34).
4. Crie o `LatidoSonico` com o pool da Aula 21: anda 9 px por quadro, some ao acertar ou sair da arena, só um por vez na tela.
5. FAÇA: permita cancelar o soco fraco no Latido Sônico quando ele acertar.
6. Teste o combo soco fraco → Latido Sônico até sair 5 vezes seguidas.

## Arquivos do exercício

- [`lib/controle.dart`](exercicio/lib/controle.dart)

## Pronto quando

- [ ] ↓↘→ + soco solta o Latido Sônico dos dois lados da arena
- [ ] Dois toques para a frente fazem o caramelo correr
- [ ] Soco fraco cancelado no especial vira combo
- [ ] Só um latido por vez na tela, reaproveitado pelo pool

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

