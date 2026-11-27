# Aula 41 · Habilidades que abrem caminhos

_Pulo duplo, corrida rápida, escalar paredes e latido que quebra rochas: cada habilidade é uma chave, cada obstáculo é uma fechadura, e um algoritmo confere que o mundo dá para terminar._

Usa: Aulas 3, 11 e 40, Oficina de Grafos · busca em largura

## Teoria

O coração do metroidvania é a sensação de "agora eu consigo!": aquela borda alta que era impossível no começo vira trivial com o pulo duplo. Isso é desenho de mundo com **chaves e fechaduras**.

Habilidade (chave) | Obstáculo que abre (fechadura) | Como funciona | 

Pulo duplo | Bordas altas, buracos largos | Um segundo pulo no ar | 

Corrida rápida (dash) | Vãos longos, portas que se fecham | Arrancada curta e horizontal, sem gravidade por 10 quadros | 

Escalar paredes | Poços verticais | Encostar na parede escorrega devagar; pular dela impulsiona para o outro lado | 

Latido forte | Rochas rachadas | O Latido Sônico da Parte 8 quebra blocos marcados como "rachado" | 

No Ateliê de Sprites, os blocos-fechadura ganham nome e propriedade (por exemplo, `rachado`). O jogo lê esse nome do tileset e decide o que cada habilidade faz.

#### O mundo dá para terminar?

Com muitas salas e habilidades, é fácil criar um mundo impossível: a habilidade que abre a sala B está atrás de uma porta que só abre com ela. Dá para verificar isso com uma **busca em largura** sobre o grafo de salas, carregando um conjunto de habilidades:

- comece na entrada, sem habilidades;

- visite todas as salas alcançáveis com as habilidades atuais (cada porta diz o que exige);

- pegue as habilidades encontradas nessas salas e repita;

- se a sala final foi alcançada, o mundo é completável. Se a busca parou antes, mostre quais salas ficaram fora.

Esse verificador vira um teste automático (Aula 8): sempre que a turma mexer nas salas, o `flutter test` avisa se o mundo quebrou.

## Prática

1. Acrescente ao caramelo o conjunto `habilidades`, vindo do estado salvo.
2. FAÇA: complete o pulo duplo e a corrida rápida, usando as constantes em blocos da Aula 29.
3. Crie o escalar paredes: escorregar devagar encostado e pular da parede para o lado oposto.
4. Marque blocos `rachado` no tileset e faça o Latido Sônico quebrá-los.
5. Escreva a exigência de cada porta (`exige: 'pulo_duplo'`) e onde fica cada habilidade.
6. FAÇA: complete o verificador `mundoCompletavel` e transforme-o num teste.

## Arquivos do exercício

- [`lib/mundo/verificador.dart`](exercicio/lib/mundo/verificador.dart)
- [`test/mundo_test.dart`](exercicio/test/mundo_test.dart)

## Pronto quando

- [ ] Pulo duplo, corrida rápida, escalar paredes e latido forte funcionam
- [ ] Cada habilidade abre obstáculos que antes eram impossíveis
- [ ] O verificador acha o caminho e detecta mundos impossíveis
- [ ] O teste do mundo roda no flutter test

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

