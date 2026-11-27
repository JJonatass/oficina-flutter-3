# Aula 78 · Resolver e gerar fases com busca

_Um resolvedor por busca em largura sobre estados, cortes de impasse (caixa presa no canto), e um gerador que cria fases garantidamente solucionáveis jogando ao contrário._

Usa: Aulas 44, 67 e 77

## Teoria

Com estados imutáveis e comparáveis, o computador pode **resolver** uma fase: busca em largura sobre estados, como no labirinto da Aula 67, só que cada "casa" agora é um estado inteiro do jogo.

#### O resolvedor

- coloca o estado inicial numa fila e num conjunto de "já vistos";

- tira um estado, gera os 4 movimentos;

- cada estado novo, ainda não visto, entra na fila, lembrando de onde veio;

- quando achar um estado resolvido, reconstrói o caminho voltando pelos "de onde veio".

A busca em largura acha a solução com **menos passos**. Ela serve para a dica ("qual o próximo movimento?") e para conferir se uma fase tem solução.

#### Cortar impasses

O número de estados explode rápido. O corte mais simples e poderoso: uma caixa num **canto** (duas paredes perpendiculares) que não está numa marca nunca mais sai de lá. Qualquer estado assim é descartado na hora. Esse corte sozinho torna fases pequenas resolvíveis em milissegundos.

#### Gerar fases que têm solução

Gerar aleatório e torcer não funciona. O truque é **jogar ao contrário**:

- comece com as caixas **em cima** das marcas (estado resolvido);

- faça o caramelo andar e **puxar** caixas (o movimento inverso de empurrar) por centenas de passos aleatórios;

- onde as caixas pararem é o começo da fase.

Toda fase gerada assim tem solução: basta desfazer os puxões. Depois, o resolvedor mede a solução mais curta, que vira a **dificuldade** da fase.

Limite a busca (por exemplo, 200 mil estados). Fases grandes de verdade pedem algoritmos melhores (A* com heurística de distância das caixas às marcas), um ótimo desafio extra para a turma.

## Prática

1. FAÇA: complete o resolvedor por busca em largura com reconstrução do caminho.
2. FAÇA: complete o corte de caixa presa no canto fora da marca.
3. Use o resolvedor para o botão Dica (próximo movimento da solução mais curta).
4. Crie o gerador que joga ao contrário puxando caixas a partir do estado resolvido.
5. Meça a dificuldade de 50 fases geradas pela solução mais curta e ordene.
6. Rode o resolvedor nas fases clássicas pequenas e anote quantos estados ele visita com e sem o corte.

## Arquivos do exercício

- [`lib/sokoban/resolvedor.dart`](exercicio/lib/sokoban/resolvedor.dart)

## Pronto quando

- [ ] O resolvedor acha a solução mais curta das fases pequenas
- [ ] O corte de canto morto reduz muito os estados visitados
- [ ] O botão Dica mostra o próximo movimento
- [ ] O gerador cria fases sempre solucionáveis, ordenadas por dificuldade

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

