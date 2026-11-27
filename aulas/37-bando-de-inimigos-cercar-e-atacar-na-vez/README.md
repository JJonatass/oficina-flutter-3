# Aula 37 · Bando de inimigos: cercar e atacar na vez

_Só dois inimigos atacam ao mesmo tempo (tickets de ataque), os outros cercam em posições em volta do caramelo, e cada tipo de inimigo tem seu jeito de brigar._

Usa: Aulas 22, 34 e 36

## Teoria

Com seis gatos na tela, se todos atacarem juntos, o jogador perde sem entender por quê. Os beat ’em ups clássicos resolvem isso com uma regra simples: **poucos atacam por vez**, e os outros fazem cena.

#### Tickets de ataque

Um componente `Diretor` distribui no máximo **2 tickets** por jogador. O inimigo só ataca se tiver um ticket; quando o ataque acaba ou ele apanha, devolve. Quem não tem ticket fica rondando, ameaça, recua. O jogador sente um bando perigoso, mas sempre consegue reagir.

#### Cercar em vagas

Em volta do caramelo existem **vagas**: duas na frente e duas atrás, a uns 140 px, em profundidades um pouco diferentes. Cada inimigo sem ticket vai para a vaga livre mais perto. Isso espalha o bando e evita o "trem de gatos" todos na mesma linha.

```
        vaga 3        vaga 1
            \          /
   vaga 4 — CARAMELO — vaga 2      (a frente muda com o lado para onde ele olha)
```

#### Tipos de inimigo

Inimigo | Jeito | Vida | 

Gato de rua | Arranhão rápido, foge depois de bater | 40 | 

Gato grandão | Lento, golpe forte, não é derrubado por golpe fraco | 120 | 

Pombo | Fica no ar (z alto) e mergulha em linha reta | 20 | 

Gata líder | Chama reforços com metade da vida | 90 | 

Todos usam a mesma base `Brigao` e o mesmo `Controle`, como a IA da Aula 34: o tipo muda só os pesos das decisões e a ficha dos golpes.

Teste com 8 inimigos na tela. Se o jogador apanha de vários ao mesmo tempo, o diretor está distribuindo tickets demais.

## Prática

1. Crie `lib/ia/diretor.dart` e `lib/ia/inimigo_briga.dart`.
2. FAÇA: complete o `Diretor` com no máximo 2 tickets por jogador.
3. FAÇA: complete a escolha de vaga livre mais próxima.
4. Faça o inimigo sem ticket rondar a vaga (pequenos passos e pausas) e o com ticket se aproximar e atacar.
5. Crie os quatro tipos da tabela mudando só vida, pesos e golpes.
6. Coloque 8 inimigos e jogue: ajuste até que o bando pareça perigoso sem ser injusto.

## Arquivos do exercício

- [`lib/ia/diretor.dart`](exercicio/lib/ia/diretor.dart)

## Pronto quando

- [ ] Nunca mais de 2 inimigos atacam o mesmo jogador ao mesmo tempo
- [ ] Os outros se espalham nas vagas em volta, sem fila
- [ ] Os quatro tipos brigam de jeitos diferentes
- [ ] Com 8 inimigos o bando assusta, mas dá para vencer

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

