# Aula 22 · Níveis e upgrades

_Experiência, subida de nível com a escolha de 1 entre 3 upgrades sorteados por peso, e atributos que mudam o jogo._

Usa: Aulas 6, 7 e 21

## Teoria

O coração de um roguelike moderno é a **escolha**: a cada nível, o jogador escolhe 1 entre 3 melhorias, e cada partida vira um personagem diferente.

#### Atributos no estado

Velocidade, dano, tempo de recarga, alcance e ímã (raio para atrair ossos) ficam num objeto `Atributos` dentro do cubit da partida. O caramelo e os tiros **leem** esses valores em vez de constantes. Um upgrade é só uma função que recebe atributos e devolve atributos novos.

```
class Upgrade {
  const Upgrade(this.nome, this.descricao, this.peso, this.aplicar);
  final String nome, descricao;
  final double peso;                       // raridade: maior sai mais
  final Atributos Function(Atributos) aplicar;
}
```

#### Sorteio com peso

Some os pesos, sorteie um número entre 0 e o total e ande pela lista subtraindo os pesos até passar do número. Upgrades raros têm peso pequeno. Para 3 opções diferentes, retire o escolhido antes do próximo sorteio.

#### Curva de experiência

Cada osso dá 1 de experiência, e o nível n precisa de 5 + 3n. Ou seja: o primeiro nível vem rápido, e os seguintes pedem cada vez mais.

Ao subir de nível, pause o jogo e abra o overlay. O jogador decide com calma, e o sorteio usa o mesmo `Random(semente)` da masmorra: a partida inteira fica reproduzível.

## Prática

1. Crie `lib/progresso/atributos.dart`, `upgrades.dart` e o `PartidaCubit`.
2. FAÇA: complete o `sortear` por peso, sem repetir.
3. Inimigos derrotados deixam um osso; o ímã puxa ossos dentro do raio.
4. FAÇA: ao subir de nível, pause e mostre o overlay com 3 cartas; tocar numa aplica o upgrade e retoma o jogo.
5. Faça o caramelo e os tiros lerem os atributos do cubit.
6. Escreva um teste: com a semente 7, o sorteio sempre devolve 3 upgrades diferentes.

## Arquivos do exercício

- [`lib/progresso/upgrades.dart`](exercicio/lib/progresso/upgrades.dart)
- [`lib/progresso/atributos.dart`](exercicio/lib/progresso/atributos.dart)

## Pronto quando

- [ ] Ossos dão experiência e a barra de nível aparece no Hud
- [ ] Subir de nível pausa e mostra 3 upgrades diferentes
- [ ] Os upgrades mudam de verdade a velocidade, o dano e os tiros
- [ ] O teste do sorteio passa

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

