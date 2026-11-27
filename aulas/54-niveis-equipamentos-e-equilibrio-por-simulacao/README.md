# Aula 54 · Níveis, equipamentos e equilíbrio por simulação

_Experiência e curva de níveis, equipamentos que mudam atributos, loja e salvamento, e mil batalhas simuladas para equilibrar a dificuldade antes de alguém jogar._

Usa: Aulas 12, 22, 43, 50 a 53

## Teoria

A progressão é o motor de vontade do RPG: cada batalha deixa o grupo um pouco mais forte, e cada área nova exige isso.

#### Experiência e níveis

Cada inimigo dá experiência; o nível n pede, por exemplo, `10 × n²` no total. A curva quadrática faz os primeiros níveis virem rápido e os seguintes exigirem mais. A cada nível, os atributos crescem por uma tabela de cada herói: o caramelo ganha mais ataque, o Totó mais vida, a Mimi mais energia.

#### Equipamentos

Lugar | Exemplo | Efeito | 

Coleira | Coleira de couro | +3 defesa | 

Bandana | Bandana vermelha | +4 ataque | 

Amuleto | Sino da sorte | +10 sorte, resistência a sono | 

O atributo final é **base do nível + equipamentos + estados**, calculado na hora. Na loja, mostre a diferença antes de comprar: "Ataque 24 → 28".

#### Equilíbrio por simulação

Como a `Batalha` é pura (Aula 50), dá para rodar **mil batalhas automáticas** em segundos: heróis controlados por uma IA simples contra cada grupo de inimigos, no nível em que o jogador deve estar naquela área. O resultado é uma tabela:

Área | Nível esperado | Vitórias | Turnos em média | Vida que sobra | 

Praça | 3 | 98% | 4,1 | 72% | 

Esgoto | 7 | 91% | 6,3 | 48% | 

Chefe do esgoto | 9 | 63% | 14,8 | 21% | 

Valores de exemplo, só para mostrar o formato. A meta é a turma decidir: batalhas comuns acima de 90%, chefes entre 50% e 70%. Ajuste atributos e repita a simulação até chegar lá. É como os estúdios equilibram RPGs antes de chamar jogadores.

#### Salvar

Grupo (nível, experiência, vida, energia, equipamentos), inventário, dinheiro, posição no mapa e missões: tudo no JSON da Aula 43, com espaços de save.

## Prática

1. FAÇA: complete a experiência e a subida de nível com a tabela de crescimento de cada herói.
2. Crie os equipamentos e o cálculo do atributo final (base + equipamentos + estados).
3. Monte a loja em Flutter mostrando a diferença de atributo antes de comprar.
4. FAÇA: escreva o simulador: N batalhas automáticas devolvendo vitórias, turnos médios e vida que sobra.
5. Rode a simulação para cada área e chefe e ajuste os atributos até chegar às metas da turma.
6. Salve o jogo completo e faça uma pessoa jogar a primeira área do zero.

## Arquivos do exercício

- [`lib/progresso/simulador.dart`](exercicio/lib/progresso/simulador.dart)

## Pronto quando

- [ ] Experiência e níveis seguem a curva e cada herói cresce do seu jeito
- [ ] Equipamentos mudam os atributos e a loja mostra a diferença
- [ ] O simulador roda mil batalhas e gera a tabela por área
- [ ] As áreas e chefes atingem as metas de vitória definidas pela turma
- [ ] O jogo salva e carrega o grupo, o inventário e a posição

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

