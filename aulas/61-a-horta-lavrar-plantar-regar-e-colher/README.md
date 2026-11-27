# Aula 61 · A horta: lavrar, plantar, regar e colher

_O solo como uma grade de estados, ferramentas que miram o bloco à frente, plantas com estágios por dia, rega, estações e colheita._

Usa: Aulas 4, 28 e 60

## Teoria

A horta é uma **grade** sobre o mapa do Ateliê de Mapas (Aula 28): alguns blocos da camada de chão são marcados como "cultivável". Cada bloco cultivável guarda um pequeno estado.

#### O ciclo de um bloco

Estado | Como chega | Na virada do dia | 

Grama | começo | nada | 

Lavrado | enxada | sem semente, 20% de chance de voltar a grama | 

Plantado | semente no lavrado | só cresce se foi regado | 

Regado | regador ou chuva | a água seca; precisa regar de novo | 

Pronto | último estágio | espera a colheita | 

#### Plantas como dados

Cada cultura é uma ficha: estações em que cresce, dias de cada estágio e se rebrota. Cenoura: primavera, estágios `[1, 1, 2]`, 4 dias no total. Tomate: verão, `[2, 2, 2, 2]` e rebrota a cada 3 dias. Na virada de estação, plantas fora da estação morrem: o jogador precisa planejar.

#### Mirar o bloco certo

A ferramenta age no bloco **à frente** do caramelo, calculado pela posição dele e pela direção em que olha. Um quadradinho translúcido marca o bloco alvo, para o jogador nunca errar. No celular, tocar num bloco perto também serve.

```
Point<int> blocoAlvo(Vector2 pos, Vector2 olhar) =>
    Point(((pos.x + olhar.x * 48) / 48).floor(), ((pos.y + olhar.y * 48) / 48).floor());
```

#### Guardar só o que importa

A horta não é feita de componentes Flame pesados: é um `Map<Point<int>, Bloco>` com os blocos que não são grama. Um único componente desenha todos os blocos da horta. Isso deixa o save pequeno e a horta pode ter centenas de plantas.

Pequenas animações fazem a horta parecer viva: terra voando ao lavrar, gotas ao regar, a planta "pulando" ao mudar de estágio e o legume subindo em arco até o inventário na colheita.

## Prática

1. No Ateliê de Mapas, marque com uma propriedade `cultivavel` os blocos da área da horta.
2. Crie `lib/horta/cultura.dart` com as fichas de cenoura, batata, tomate e abóbora.
3. FAÇA: complete a ação da enxada, da semente, do regador e da colheita no bloco alvo.
4. FAÇA: complete a virada do dia da horta (crescer se regado, secar, voltar a grama, morrer fora da estação).
5. Desenhe a horta num único componente e marque o bloco alvo com um quadrado translúcido.
6. Faça a chuva regar todos os blocos no começo do dia.
7. Arquivos prontos desta aula (no fim da lista abaixo): `lib/horta/cultura.dart`. Eles completam o que a aula usa; leia, mas não precisa reescrever.

## Arquivos do exercício

- [`lib/horta/horta.dart`](exercicio/lib/horta/horta.dart)
- [`lib/horta/cultura.dart`](exercicio/lib/horta/cultura.dart)

## Pronto quando

- [ ] Lavrar, plantar, regar e colher funcionam no bloco à frente, marcado na tela
- [ ] Plantas só crescem nos dias em que foram regadas
- [ ] Tomate rebrota; plantas fora da estação morrem na troca
- [ ] A chuva rega a horta e a horta inteira é desenhada por um só componente

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

