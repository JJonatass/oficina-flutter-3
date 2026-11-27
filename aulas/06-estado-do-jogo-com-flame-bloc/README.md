# Aula 6 · Estado do jogo com flame_bloc

_Vidas, ossos e fim de jogo num Cubit: as regras ficam num lugar só, e os componentes só pedem e reagem._

Usa: Aula 5

## Teoria

Hoje as regras do jogo estão espalhadas: o caramelo remove o osso, o inimigo chama `levarDano` e ninguém conta as vidas. Quando o placar, a tela de fim e o save precisarem saber disso, a confusão cresce. A solução é ter **um único dono do estado**.

#### Cubit: estado + ações

Um `Cubit` (do pacote `bloc`) guarda um estado imutável e expõe métodos que emitem um estado novo. Quem quer saber das mudanças escuta.

```
class JogoCubit extends Cubit<JogoEstado> {
  JogoCubit() : super(const JogoEstado());

  void pegarOsso() => emit(state.copyWith(ossos: state.ossos + 1));
}
```

#### Ligando à Flame

- `FlameBlocProvider`: componente que entrega o cubit aos filhos. Com `.value`, usa um cubit criado fora.

- `FlameBlocReader`: mixin que dá a propriedade `bloc` para chamar ações.

- `FlameBlocListenable`: mixin que chama `onNewState` a cada mudança, com `listenWhen` para filtrar.

O cubit é criado no `main` e passado ao jogo. Assim, na Aula 7, os widgets Flutter vão escutar o **mesmo** cubit.

Regra de ouro: componente não decide regra. O osso não soma ponto; ele avisa `bloc.pegarOsso()`. Quem decide se acabou o jogo é o cubit.

## Prática

1. Instale: `flutter pub add flame_bloc flutter_bloc`.
2. Crie `lib/estado/jogo_cubit.dart`.
3. FAÇA: complete `perderVida()` (com 0 vidas, o status vira perdeu) e `chegar()`.
4. No jogo, coloque a fase dentro de um `FlameBlocProvider.value` e faça o caramelo chamar o cubit ao pegar osso e ao levar dano.
5. FAÇA: crie o componente `Placar` no viewport que mostra vidas e ossos.
6. Crie uma bandeira (`coracao.png` serve) no fim da fase que chama `bloc.chegar()`. Ao vencer ou perder, pause o jogo e mostre uma mensagem.

## Arquivos do exercício

- [`lib/estado/jogo_cubit.dart`](exercicio/lib/estado/jogo_cubit.dart)
- [`lib/main.dart`](exercicio/lib/main.dart)
- [`lib/componentes/placar.dart`](exercicio/lib/componentes/placar.dart)

## Pronto quando

- [ ] O placar mostra vidas e ossos e atualiza na hora
- [ ] Perder 3 vidas mostra Fim de jogo e pausa
- [ ] Chegar na bandeira mostra a vitória
- [ ] Nenhum componente além do cubit faz contas de vidas ou ossos

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

