# Aula 19 · Diálogos, inventário e missão

_Conversas com escolhas escritas em Yarn e executadas pelo pacote jenny, inventário no cubit salvo em JSON e uma missão completa._

Usa: Aulas 6, 7, 15 e 17, Oficina Flutter 2 · diálogos e inventário

## Teoria

Diálogo escrito dentro do código Dart fica difícil de revisar e traduzir. Jogos profissionais separam o **texto** da **lógica**. O formato Yarn é usado em muitos jogos independentes, e o pacote `jenny`, da equipe da Flame, executa arquivos Yarn.

```
title: DonaMaria
---
Dona Maria: Caramelo! Você viu minha chave?
-> Vou procurar!
    Dona Maria: Acho que caiu perto da praça.
    <<set $missao = 1>>
-> Agora não.
    Dona Maria: Tudo bem, volte depois.
===
```

#### Como o jenny funciona

- `YarnProject` lê o texto Yarn.

- `DialogueRunner` executa um nó (`startDialogue('DonaMaria')`).

- Uma `DialogueView` sua recebe cada fala (`onLineStart`) e cada escolha (`onChoiceStart`) e decide como mostrar. Aqui ela liga um overlay Flutter e espera o toque do jogador.

#### Inventário e missão no estado

O inventário e o andamento da missão ficam no cubit do bairro, como as vidas na Aula 6. Para salvar, o estado vira um mapa JSON (`toJson`/`fromJson`) guardado como texto no `shared_preferences`.

A API do `jenny` evolui entre versões. Use o exemplo do pub.dev da versão instalada para conferir os nomes de métodos de `DialogueView` e de variáveis.

## Prática

1. Instale: `flutter pub add jenny shared_preferences flutter_bloc flame_bloc`.
2. Escreva `assets/dialogos/bairro.yarn` com 2 vizinhos (Dona Maria e o seu Zé) e declare a pasta.
3. FAÇA: complete a `VisaoDialogo` (fala e escolhas num overlay).
4. Crie o `BairroCubit` com itens, missão e `toJson`/`fromJson`, salvando a cada mudança.
5. Encostar num vizinho e apertar espaço (ou o botão Falar) inicia o diálogo dele.
6. FAÇA: missão completa: Dona Maria pede a chave → a chave aparece na praça → devolver a chave dá um osso dourado.

## Arquivos do exercício

- [`lib/dialogo/visao_dialogo.dart`](exercicio/lib/dialogo/visao_dialogo.dart)
- [`lib/estado/bairro_cubit.dart`](exercicio/lib/estado/bairro_cubit.dart)

## Pronto quando

- [ ] Os diálogos vêm do arquivo .yarn, não do código Dart
- [ ] Escolhas mudam o que o vizinho responde
- [ ] A missão da chave funciona do pedido à recompensa
- [ ] Fechar e abrir o jogo mantém inventário e missão

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

