# Aula 50 · A Lenda do Caramelo: exploração e batalha

_Dois modos no mesmo jogo: andar pelo mundo top-down e lutar numa tela de batalha por turnos, controlada por uma máquina de estados e por ações como objetos._

Usa: Aulas 6, 7, 17 e 19

## Teoria

O oitavo jogo, **A Lenda do Caramelo**, é um RPG de turnos clássico: o caramelo e seus amigos exploram o bairro, encontram inimigos e lutam escolhendo ações em menus. É o gênero em que o Flutter mais brilha: menus, listas, textos e animações de interface são o forte dele.

#### Dois modos

Modo | O que é | Feito com | 

Exploração | Andar pelo mapa, falar com vizinhos, abrir baús | O top-down da Parte 5 (Flame + Tiled + jenny) | 

Batalha | Heróis de um lado, inimigos do outro, turnos e menus | Uma tela própria: Flame para os personagens, Flutter para os menus | 

O encontro troca de modo com uma transição (tela piscando e girando, como nos clássicos). Ao fim da batalha, o jogo volta exatamente onde o caramelo estava.

#### A batalha é uma máquina de estados

```
início → ordem dos turnos → [vez de herói: escolher ação → escolher alvo]
       → executar ação (animação + números) → próximo da ordem
       → todos os inimigos caídos? vitória · todos os heróis caídos? derrota
```

Cada estado tem um dono claro: na escolha, os menus do Flutter estão ativos; na execução, nada aceita toque até a animação acabar. Isso evita o erro clássico de apertar duas ações no mesmo turno.

#### Ações como objetos

Atacar, usar habilidade, usar item, defender e fugir são classes que seguem a mesma interface (o padrão **Command**): cada ação sabe quem age, em quem, e como se executa. Heróis e inimigos usam as mesmas ações; só muda quem escolhe (o jogador ou a IA da Aula 53). E ações são fáceis de testar sem tela nenhuma.

```
abstract class Acao {
  Acao(this.autor, this.alvos);
  final Lutador autor;
  final List<Lutador> alvos;
  Future<void> executar(Batalha b);   // anima e aplica o efeito
}
```

A lógica da batalha não deve depender da Flame: uma classe `Batalha` pura em Dart, e a tela só mostra o que ela decide. Assim, a Aula 54 roda mil batalhas sem desenhar nada.

## Prática

1. Crie o projeto `lenda_do_caramelo` com o top-down da Parte 5 como modo de exploração.
2. Crie `lib/batalha/batalha.dart` (lógica pura) e `lib/batalha/tela_batalha.dart` (Flame + menus Flutter).
3. FAÇA: complete a máquina de estados da `Batalha` com as fases do esquema.
4. FAÇA: crie as ações `Atacar` e `Defender` seguindo a interface `Acao`.
5. Faça um gato no mapa iniciar a batalha ao encostar, com transição, e voltar ao mapa no fim.
6. Monte o menu de ações (Atacar, Habilidade, Item, Defender, Fugir) e a escolha de alvo tocando no inimigo.

## Arquivos do exercício

- [`lib/batalha/batalha.dart`](exercicio/lib/batalha/batalha.dart)

## Pronto quando

- [ ] Encostar num gato no mapa abre a batalha e o fim volta ao mesmo lugar
- [ ] A ordem dos turnos segue a velocidade e é recalculada a cada rodada
- [ ] Tocar duas vezes rápido não faz duas ações no mesmo turno
- [ ] Atacar e Defender funcionam como ações independentes da tela

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

