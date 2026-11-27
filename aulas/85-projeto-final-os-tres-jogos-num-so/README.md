# Aula 85 · Projeto final: os três jogos num só

_O bairro top-down vira o mapa central; portais levam às fases de plataforma e à masmorra roguelike, e o progresso volta para o bairro._

Usa: Todas as aulas

## Teoria

Você tem três jogos e um núcleo compartilhado. O projeto final junta os três numa campanha, num único app:

- **O bairro (Parte 5) é o mapa central.** Vizinhos dão missões, a loja vende desbloqueios e há portais.

- **Portais de plataforma (Partes 1 a 4)** levam a fases feitas à mão. Cada fase concluída libera uma habilidade do caramelo (pulo duplo, corrida).

- **O portal da masmorra (Parte 6)** leva ao roguelike. As habilidades liberadas abrem salas especiais, e as moedas voltam para o bairro.

#### Arquitetura

Cada modo continua sendo um `FlameGame` próprio. Quem os conecta é o Flutter: o bairro abre um modo com `Navigator.push` e espera o resultado; o modo termina com `Navigator.pop(context, resultado)`.

```
final r = await Navigator.push<ResultadoFase>(context,
    MaterialPageRoute(builder: (_) => TelaPlataforma(fase: 2)));
if (r != null && r.venceu) campanha.concluirFase(2, r.ossos);
```

Um `CampanhaCubit`, acima de tudo no app e salvo em JSON, guarda o progresso: fases concluídas, habilidades, moedas e missões. Os cubits de cada modo continuam cuidando só da partida atual.

#### Escopo mínimo

- bairro com 2 vizinhos, 1 missão e 3 portais, montado no Ateliê de Mapas;

- 2 fases de plataforma, cada uma liberando uma habilidade;

- masmorra de 9 salas com chefe;

- iluminação, sombras e brilho da Parte 7 nos três modos (arte em 48×48 é opcional);

- um único save da campanha; testes passando; publicado na web e com APK.

- opcional: portais para a arena do Caramelo Fighter (Parte 8), para a rua da Briga no Bairro (Parte 9), para os Túneis (Parte 10), para a pista do Caramelo Kart (Parte 11), para as batalhas da Lenda do Caramelo (Parte 12), para os combates das Cartas do Caramelo (Parte 13) uma estrada até o Sítio do Caramelo (Parte 14), cuja colheita vira suprimento para as outras fases, e minijogos no bairro: defender o quintal (Parte 15), o fliperama com o Caramelo no Espaço (Parte 16), o quebra-cabeça na banca de jornal (Parte 17) e o tabuleiro de táticas na praça (Parte 18), com o resultado voltando como moedas e habilidades.

#### Teste com jogadores (playtest)

- Entregue o celular e diga só "jogue". Não explique nada.

- Observe calado e anote onde a pessoa travou, morreu ou se perdeu.

- No fim, pergunte: o que foi mais divertido, o que irritou, o que você mudaria.

- Corrija os 3 problemas que mais apareceram e teste de novo.

Um jogo pequeno e terminado vale mais que um grande pela metade. Se o tempo apertar, corte fases, nunca o acabamento.

## Prática

1. Crie o app `caramelo_aventura` que depende do `core_game` e dos três jogos (transforme cada um em pacote ou mova as pastas `lib/` para `lib/modos/`).
2. FAÇA: o `CampanhaCubit` com fases concluídas, habilidades, moedas e missão, salvo em JSON.
3. No bairro, objetos de nome portal_plataforma_1, portal_plataforma_2 e portal_masmorra abrem cada modo pelo Navigator e recebem o resultado.
4. FAÇA: a habilidade pulo duplo, liberada pela fase 1, passa a valer na fase 2.
5. Faça o playtest com 3 pessoas e corrija os 3 principais problemas.
6. Publique na web, gere o APK e monte a página do jogo com controles e créditos.

## Arquivos do exercício

- [`lib/campanha/campanha_cubit.dart`](exercicio/lib/campanha/campanha_cubit.dart)
- [`lib/modos/resultado.dart`](exercicio/lib/modos/resultado.dart)

## Pronto quando

- [ ] Do bairro dá para entrar e voltar das fases e da masmorra
- [ ] Concluir a fase 1 libera o pulo duplo, que funciona na fase 2
- [ ] Moedas da masmorra e ossos das fases aparecem no bairro
- [ ] Fechar e abrir o app mantém toda a campanha
- [ ] Playtest feito, link web público e APK funcionando

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

