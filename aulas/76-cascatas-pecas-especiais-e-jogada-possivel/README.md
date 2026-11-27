# Aula 76 · Cascatas, peças especiais e jogada possível

_Remover, deixar cair, preencher e repetir enquanto houver combinações; peças especiais por formato; achar uma jogada possível para a dica e embaralhar quando não houver nenhuma._

Usa: Aulas 56 e 75

## Teoria

A graça do match-3 está na **cascata**: os petiscos removidos abrem espaço, os de cima caem, novos entram pelo topo, e às vezes isso forma novas linhas sozinho.

#### O laço da cascata

- acha as combinações; se não houver, fim;

- remove as casas (pontos × nível da cascata: 1×, 2×, 3×…);

- **gravidade:** em cada coluna, de baixo para cima, desce os petiscos para preencher os buracos;

- **preencher:** sorteia petiscos novos nas casas vazias do topo;

- espera a animação e volta ao passo 1.

Como a fila de efeitos das cartas (Aula 56), cada etapa espera a animação antes da próxima: o jogador vê a cascata acontecer.

#### Peças especiais

Formato | Peça criada | Efeito ao ser combinada | 

4 em linha | Osso listrado | limpa a linha (ou coluna) inteira | 

L ou T | Coleira explosiva | limpa um quadrado 3×3 | 

5 em linha | Bola de pelos | trocada com um petisco, limpa todos desse tipo | 

A peça especial nasce na casa que o jogador moveu, para ele sentir que foi obra dele.

#### Existe jogada?

Depois de cada cascata, o jogo confere se ainda há alguma troca que forme linha: tenta trocar cada casa com a vizinha da direita e a de baixo e chama `combinacoes()`. Se não houver nenhuma, o tabuleiro é **embaralhado** (mantendo os mesmos petiscos) até ter jogada e não ter combinação pronta. A mesma busca dá a **dica**: depois de 5 segundos parado, uma jogada possível balança.

A busca por jogada é força bruta (8×8×2 trocas), e é rápida o bastante. Nem todo problema pede um algoritmo esperto.

## Prática

1. FAÇA: complete a gravidade e o preenchimento.
2. Monte o laço da cascata esperando a animação de cada etapa e somando pontos por nível.
3. Crie as três peças especiais, nascendo na casa movida, e os efeitos delas.
4. FAÇA: complete `acharJogada()` por força bruta.
5. Embaralhe quando não houver jogada e mostre a dica depois de 5 segundos.
6. Teste: depois de qualquer cascata, sempre existe jogada e nenhuma combinação pronta.

## Arquivos do exercício

- [`lib/match3/cascata.dart`](exercicio/lib/match3/cascata.dart)

## Pronto quando

- [ ] As cascatas repetem até não haver combinações, com pontos crescentes por nível
- [ ] As três peças especiais nascem na casa movida e funcionam
- [ ] Sem jogada possível, o tabuleiro embaralha
- [ ] A dica aparece depois de 5 segundos e o teste de jogada sempre passa

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

