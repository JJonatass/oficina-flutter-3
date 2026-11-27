# Aula 12 · Desempenho medido

_Modo profile, DevTools e contador de FPS para achar o gargalo real antes de otimizar._

Usa: Aulas 2, 3 e 11

## Teoria

Otimizar sem medir é chute. O fluxo profissional é: **medir, achar o gargalo, mudar uma coisa, medir de novo**.

#### Os três modos de execução

Modo | Comando | Serve para | 

debug | `flutter run` | Desenvolver (hot reload). **Lento: nunca meça aqui.** | 

profile | `flutter run --profile` | Medir: rápido como o release, com DevTools | 

release | `flutter run --release` | O que o jogador recebe | 

Meça num **celular simples**, não só no computador. Um quadro a 60 FPS tem 16,7 ms; se o update + render passar disso, o jogo engasga.

#### Ferramentas

- `FpsTextComponent()` no viewport mostra o FPS na tela.

- `debugMode = true` no jogo desenha os hitboxes e posições de todos os componentes.

- No DevTools, a aba **Performance** mostra quadros lentos, e o **CPU Profiler** mostra quais funções gastaram o tempo.

#### Gargalos comuns em jogos Flame

- **Colisão:** muitos hitboxes ativos. Deixe parados como passivos; em mundos grandes use `HasQuadTreeCollisionDetection`.

- **Lixo de memória:** `position += velocidade * dt` cria um `Vector2` novo por quadro. `position.addScaled(velocidade, dt)` não cria nada.

- **Coisas fora da tela:** partículas e inimigos longe do caramelo ainda atualizam. Remova ou pause o que está longe.

- **Muitos sprites iguais** (chão em blocos): `SpriteBatch` desenha milhares numa chamada só.

## Prática

1. Adicione `FpsTextComponent` no viewport.
2. Crie um teste de estresse: a tecla T adiciona 500 ossos em posições aleatórias da fase.
3. Rode em `--profile`, aperte T até o FPS cair, e anote quantos ossos e qual FPS.
4. Abra o DevTools e descubra qual função mais aparece no CPU Profiler.
5. FAÇA: aplique as otimizações (hitbox passivo, `addScaled`, remover ossos longe da câmera do update) e meça de novo.
6. Registre na tabela do seu README: antes, depois e o que mudou.

## Arquivos do exercício


**lib/caramelo_game.dart (estresse)**

```
// No jogo:  with ..., KeyboardEvents  ->  ou trate a tecla T no Caramelo
void estresse() {
  final rnd = Random();
  for (var i = 0; i < 500; i++) {
    world.add(Osso(position: Vector2(rnd.nextDouble() * larguraFase, rnd.nextDouble() * 150)));
  }
}

// FAÇA: no Caramelo.onKeyEvent, KeyDownEvent de LogicalKeyboardKey.keyT chama game.estresse()
```

## Pronto quando

- [ ] Você mediu em modo profile, não em debug
- [ ] Há uma tabela antes/depois com números reais
- [ ] Você achou a função mais cara no CPU Profiler
- [ ] O jogo mantém 60 FPS com pelo menos o dobro de ossos de antes

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

