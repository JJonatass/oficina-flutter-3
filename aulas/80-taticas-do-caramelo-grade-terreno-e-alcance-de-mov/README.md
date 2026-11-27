# Aula 80 · Táticas do Caramelo: grade, terreno e alcance de movimento

_Unidades numa grade com terrenos de custos diferentes, o alcance de movimento por Dijkstra, as casas alcançáveis destacadas e o caminho animado até o destino._

Usa: Aulas 28, 50 e 67

## Teoria

O décimo quarto jogo, **Táticas do Caramelo**, é estratégia por turnos em grade, no estilo Advance Wars e Fire Emblem: a matilha do caramelo (o caramelo, a vira-lata ágil, o pastor tanque e a salsicha arqueira) enfrenta o exército dos gatos num mapa de bairro. Aqui o raciocínio vale mais que o reflexo.

#### Terreno com custo

Terreno | Custo para andar | Defesa | 

Rua | 1 | 0 | 

Grama | 1 | +1 | 

Arbusto | 2 | +2 | 

Lama | 3 | −1 | 

Muro, água | não passa | - | 

O terreno vem do Ateliê de Mapas: cada bloco do tileset tem as propriedades `custo` e `defesa`.

#### Onde a unidade pode ir?

Cada unidade tem pontos de movimento (vira-lata 6, pastor 4). As casas alcançáveis são as que têm **custo acumulado** até ela menor ou igual a esse valor. Com custos diferentes, a busca em largura não serve (ela supõe custo 1); usa-se **Dijkstra**: uma fila de prioridade que sempre expande a casa de menor custo acumulado.

#### Regras de passagem

- Pode atravessar casas de aliados, mas não parar nelas.

- Não atravessa inimigos.

- Opcional (zona de controle): entrar numa casa vizinha a um inimigo encerra o movimento.

#### Mostrar e andar

Tocar numa unidade pinta de azul as casas alcançáveis. Passar o dedo por elas desenha uma seta com o caminho (refeito pelo "veio de" do Dijkstra). Confirmar faz a unidade andar casa a casa com animação.

É a mesma família de algoritmos do labirinto (Aula 67) e do A* da Oficina 2. Dijkstra é a busca em largura que respeita custos; A* é Dijkstra com uma estimativa de distância que o apressa.

## Prática

1. Crie o projeto `taticas_do_caramelo` e um mapa de bairro no Ateliê de Mapas com custo e defesa por bloco.
2. Crie as 4 unidades da matilha e 4 tipos de gato com movimento, vida, ataque, defesa e alcance.
3. FAÇA: complete o Dijkstra que devolve o custo e o "veio de" de cada casa alcançável.
4. FAÇA: complete a reconstrução do caminho até a casa escolhida.
5. Pinte as casas alcançáveis, desenhe a seta do caminho e anime a unidade casa a casa.
6. Implemente as regras de passar por aliados e não parar sobre eles.
7. Arquivos prontos desta aula (no fim da lista abaixo): `lib/unidade.dart`. Eles completam o que a aula usa; leia, mas não precisa reescrever.

## Arquivos do exercício

- [`lib/movimento.dart`](exercicio/lib/movimento.dart)
- [`lib/unidade.dart`](exercicio/lib/unidade.dart)

## Pronto quando

- [ ] O terreno do mapa tem custo e defesa por bloco
- [ ] O Dijkstra mostra exatamente as casas alcançáveis com cada movimento
- [ ] A seta mostra o caminho e a unidade anda casa a casa
- [ ] Aliados podem ser atravessados mas não ocupados; inimigos bloqueiam

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

