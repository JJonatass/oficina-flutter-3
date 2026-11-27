# Aula 18 · Gatos que perseguem com A*

_O mapa vira uma grade, o A* acha o caminho e um comportamento com estados faz o gato patrulhar, perceber e perseguir._

Usa: Aulas 5, 8 e 17, Oficina Flutter 2 · busca de caminho

## Teoria

Na Oficina 2 você viu BFS e A* funcionando no simulador. Aqui eles entram no jogo real como um **comportamento** reaproveitável.

#### Do mapa para a grade

Cada bloco de 16 px vira uma célula. Uma célula é parede se algum retângulo da camada paredes a cobre. O resultado é uma matriz `parede[y][x]`, montada uma vez no carregamento.

#### A* em uma frase

Explore primeiro a célula com menor **custo até aqui + estimativa até o alvo**. A estimativa (heurística) é a distância de Manhattan: |dx| + |dy|. Uma fila de prioridade (`HeapPriorityQueue` do pacote `collection`) sempre entrega a melhor candidata.

#### Estados do gato

Estado | Faz | Muda quando | 

Patrulha | Anda de um lado para o outro | Caramelo a menos de 80 px → alerta | 

Alerta | Para 0,4 s e mostra um "!" | Tempo acabou → persegue | 

Persegue | Segue o caminho do A*, recalculado a cada 0,5 s | Caramelo a mais de 140 px → volta | 

Volta | Caminha de volta ao ponto de origem | Chegou → patrulha | 

Recalcular o caminho a cada quadro é desperdício: 60 buscas por segundo por gato. A cada meio segundo basta, e o gato ainda parece esperto.

## Prática

1. Instale: `flutter pub add collection`.
2. Crie `lib/ia/grade.dart` com a função `aEstrela` e um teste em `test/a_estrela_test.dart`.
3. FAÇA: complete o A* (vizinhos nas 4 direções, custo 1 por passo).
4. Monte a grade a partir das paredes no `onLoad` do jogo.
5. FAÇA: complete o `PerseguirBehavior` com os estados da tabela.
6. Coloque 3 gatos pelo mapa (objetos de nome gato) e faça o contato custar uma vida, reaproveitando a ideia do `MachucaCarameloBehavior`.

## Arquivos do exercício

- [`lib/ia/grade.dart`](exercicio/lib/ia/grade.dart)
- [`test/a_estrela_test.dart`](exercicio/test/a_estrela_test.dart)
- [`lib/ia/perseguir.dart`](exercicio/lib/ia/perseguir.dart)

## Pronto quando

- [ ] O teste do A* passa e o caminho nunca cruza parede
- [ ] O gato patrulha, para com um aviso e depois persegue
- [ ] Ele contorna casas em vez de travar na parede
- [ ] Fugindo para longe, o gato desiste e volta para casa

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

