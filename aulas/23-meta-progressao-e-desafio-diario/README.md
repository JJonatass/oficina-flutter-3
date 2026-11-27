# Aula 23 · Meta-progressão e desafio diário

_Moedas que ficam entre partidas, uma loja de desbloqueios, o resumo da corrida e uma masmorra do dia igual para todos._

Usa: Aulas 15, 20 e 22, Oficina Flutter 2 · ranking com Supabase

## Teoria

Num roguelike, a partida acaba e quase tudo se perde. O que faz o jogador voltar é a **meta-progressão**: algo que fica de uma partida para outra.

#### Dois tipos de progresso

 | Da partida | Meta (permanente) | 

Exemplos | Nível, upgrades, vida atual | Moedas, personagens liberados, vida inicial extra | 

Onde fica | `PartidaCubit`, recriado a cada partida | `MetaCubit`, salvo no aparelho | 

Quando zera | Ao morrer | Nunca (só se o jogador apagar) | 

Desbloqueios devem abrir **opções**, não só aumentar números. Um caramelo de pelo preto com tiro triplo e menos vida muda o jeito de jogar; um "+5% de dano" quase ninguém sente.

#### Desafio diário

A semente do dia é a data como número: 26/11/2026 vira 20261126. Todo mundo que jogar hoje recebe a mesma masmorra e os mesmos sorteios. Com o ranking em Supabase da Oficina 2, a turma compete na mesma partida. Para ser justo, o desafio diário ignora os desbloqueios da meta.

```
int sementeDoDia([DateTime? d]) {
  final h = d ?? DateTime.now();
  return h.year * 10000 + h.month * 100 + h.day;
}
```

A tela de resumo da corrida (tempo, onda alcançada, inimigos, moedas ganhas) é o momento de ensinar: mostre o que o jogador conquistou e o que ainda falta liberar.

## Prática

1. Crie o `MetaCubit` com moedas e desbloqueios, salvo em JSON como na Aula 19.
2. Ao morrer, converta o desempenho em moedas (1 por onda + 1 a cada 10 inimigos) e mostre a tela de resumo.
3. FAÇA: uma tela de loja em Flutter com 3 desbloqueios: vida inicial +1, ímã maior desde o início, caramelo preto (tiro triplo, 2 vidas).
4. FAÇA: botão Desafio do dia no menu, usando `sementeDoDia()` e sem desbloqueios.
5. Opcional: envie o resultado do desafio para o ranking do Supabase da Oficina 2, com apelido.
6. Teste com 3 colegas no mesmo dia e compare as masmorras.

## Arquivos do exercício

- [`lib/progresso/meta_cubit.dart`](exercicio/lib/progresso/meta_cubit.dart)

## Pronto quando

- [ ] Moedas e desbloqueios continuam depois de fechar o jogo
- [ ] A loja libera os 3 itens e o caramelo preto joga diferente
- [ ] O desafio do dia gera a mesma masmorra em aparelhos diferentes
- [ ] A tela de resumo mostra o que foi conquistado na partida

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

