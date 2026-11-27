# Aula 15 · Recordes, conquistas e ranking

_Salvar o recorde no aparelho com shared_preferences e ligar ranking e conquistas da loja com games_services._

Usa: Aulas 6, 7 e 14, Oficina Flutter 2 · recorde com Hive e ranking com Supabase

## Teoria

Na Oficina 2 você salvou recordes com Hive e montou um ranking com Supabase. Aqui o foco é o que um jogo publicado costuma usar.

#### Salvar no aparelho

Para poucos valores (recorde, volume, fases liberadas), `shared_preferences` é o mais simples: chave e valor, funcionando no Android, no iOS e na web.

```
final prefs = await SharedPreferences.getInstance();
await prefs.setInt('recorde_ossos', 12);
final recorde = prefs.getInt('recorde_ossos') ?? 0;
```

Centralize num repositório (`Recordes`): o resto do jogo não sabe onde nem como os dados ficam guardados, e trocar por Hive ou por um servidor depois muda um arquivo só.

#### Serviços da loja

Play Games (Android) e Game Center (iOS) oferecem **ranking** e **conquistas** prontos, com a tela do próprio sistema. O pacote `games_services` fala com os dois. Os IDs de cada ranking e conquista são criados na Play Console ou no App Store Connect.

```
await GamesServices.signIn();
await GamesServices.submitScore(score: Score(androidLeaderboardID: 'ID_DO_RANKING', value: ossos));
await GamesServices.unlock(achievement: Achievement(androidID: 'ID_DA_CONQUISTA'));
```

A API do `games_services` muda entre versões: confira o exemplo no pub.dev da versão que você instalou. Na web, esses serviços não existem; use o ranking com Supabase da Oficina 2.

#### Privacidade

Recorde no aparelho não sai do celular. Ranking online envolve o nome do jogador: peça só um apelido, nunca e-mail ou nome completo de estudantes menores de idade.

## Prática

1. Instale: `flutter pub add shared_preferences`.
2. Crie `lib/dados/recordes.dart`.
3. FAÇA: complete `salvarSeMelhor`.
4. No `PainelFim`, salve o resultado e mostre Novo recorde! quando for o caso.
5. Mostre o recorde no menu com um `FutureBuilder`.
6. Opcional (Android com Play Console): crie um ranking de ossos e envie o resultado com `games_services`.

## Arquivos do exercício

- [`lib/dados/recordes.dart`](exercicio/lib/dados/recordes.dart)

## Pronto quando

- [ ] O recorde continua salvo depois de fechar e abrir o jogo
- [ ] O menu mostra o recorde atual
- [ ] O fim de jogo avisa quando há recorde novo
- [ ] Só o arquivo Recordes sabe que existe shared_preferences

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

