# Aula 77 · Empurra-caixas: estados, desfazer e fases em texto

_O Sokoban do caramelo empurrando caixas de ossos até as marcas, fases no formato de texto clássico, o estado como valor imutável e desfazer e refazer com uma pilha._

Usa: Aulas 8 e 75

## Teoria

No segundo modo, o caramelo empurra caixas até as marcas no chão do depósito. Regras curtas: anda nas 4 direções, empurra uma caixa se o espaço atrás dela estiver livre, não puxa, não empurra duas. A fase acaba quando todas as caixas estão nas marcas.

#### Fases em texto

O formato clássico de Sokoban é texto puro, fácil de escrever e de trocar com a turma:

```
  #####
###   #
#.@$  #     # parede   @ caramelo   $ caixa
### $.#     . marca    * caixa na marca
#.##$ #     + caramelo na marca
# # . ##
#$ *$$.#
#   .  #
########
```

Existem milhares de fases públicas nesse formato. Um leitor de 20 linhas abre todas.

#### O estado como valor

O mapa (paredes e marcas) nunca muda. O que muda é só a posição do caramelo e o conjunto de caixas. Esse **estado** é um objeto pequeno e **imutável**: mover não altera o estado atual, cria um novo. Vantagens:

- **desfazer** é voltar ao estado anterior de uma pilha;

- **refazer** usa uma segunda pilha;

- estados podem ser comparados e guardados num conjunto, o que permite resolver a fase por busca (Aula 78).

#### Contadores

Mostre **passos** e **empurrões**. Jogadores de Sokoban competem pelos dois: menos empurrões é a medida mais respeitada.

Desfazer ilimitado muda o jogo: o jogador experimenta sem medo. Num puzzle, punir a experimentação só causa frustração.

## Prática

1. Crie `lib/sokoban/fase.dart` com o leitor do formato de texto.
2. FAÇA: complete o `Estado` imutável com igualdade e hash.
3. FAÇA: complete `mover` que devolve o novo estado (ou null se não pode).
4. Crie desfazer e refazer com duas pilhas, e os contadores de passos e empurrões.
5. Desenhe com o tileset do Ateliê: piso, parede, marca, caixa, caixa na marca e o caramelo.
6. Escreva testes: empurrar contra parede não move, não empurra duas caixas, desfazer volta exatamente.

## Arquivos do exercício

- [`lib/sokoban/estado.dart`](exercicio/lib/sokoban/estado.dart)

## Pronto quando

- [ ] As fases abrem do formato de texto clássico
- [ ] Mover cria um novo estado e respeita as regras de empurrar
- [ ] Desfazer e refazer funcionam sem limite
- [ ] Passos e empurrões são contados e os testes passam

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

