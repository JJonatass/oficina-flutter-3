# Aula 71 · Milhares de balas: reaproveitamento e colisão barata

_Por que criar e destruir um componente por bala trava o jogo, a piscina de objetos, um único componente que guarda todas as balas em listas e desenha com drawAtlas, e a colisão por círculos._

Usa: Aulas 16, 26 e 70

## Teoria

Um padrão de chefe pode ter 1.500 balas na tela. Se cada bala for um `SpriteComponent` com `CircleHitbox`, criado ao disparar e removido ao sair, o jogo engasga: são milhares de objetos alocados por segundo, o coletor de lixo do Dart para tudo de vez em quando, e o sistema de colisão compara pares demais.

#### Piscina de objetos (pooling)

Em vez de criar e destruir, guarda-se uma quantidade fixa de balas. Disparar = pegar uma bala inativa e reativar. Sair da tela = marcar como inativa. Nenhuma alocação durante o jogo.

#### Melhor ainda: dados em listas

Para balas, nem componentes por bala são necessários. Um único `CampoDeBalas` guarda tudo em listas paralelas (`Float32List` para x, y, vx, vy, e um tipo), atualiza num laço simples e desenha todas com **uma única chamada** `canvas.drawAtlas`, que recebe a folha de sprites e a lista de posições. É o mesmo truque dos motores profissionais.

Abordagem | 1.500 balas | 

Um componente + hitbox por bala | quadros perdidos e engasgos | 

Piscina de componentes | melhor, mas colisão ainda pesa | 

Listas + drawAtlas + círculos | folga para muito mais | 

A tabela é qualitativa: os números reais dependem do aparelho. Medir no celular da turma é parte do exercício.

#### Colisão por círculos

A nave é um círculo de 3 pixels e cada bala é um círculo. Colidem se `dx² + dy² < (r1 + r2)²`. Para 1.500 balas contra 1 nave, são 1.500 contas por quadro: nada. Para os **tiros do jogador** contra inimigos, use a grade espacial da Aula 16.

#### Remover sem buraco

Ao desativar a bala i, copia-se a última bala ativa para a posição i e diminui-se a contagem. A lista fica sempre compacta, sem procurar espaços livres.

## Prática

1. Meça: dispare 1.500 balas como componentes e anote o tempo de quadro no celular.
2. Crie `lib/balas.dart` com as listas paralelas.
3. FAÇA: complete disparar, atualizar (removendo as que saem da tela sem deixar buraco) e a colisão com a nave.
4. FAÇA: complete o desenho com uma única chamada `drawAtlas`.
5. Meça de novo com 1.500 e 5.000 balas e compare.
6. Mostre na tela, com F3, a quantidade de balas e o tempo de quadro.

## Arquivos do exercício

- [`lib/balas.dart`](exercicio/lib/balas.dart)

## Pronto quando

- [ ] A medida com componentes por bala foi anotada
- [ ] O campo de balas guarda tudo em listas e remove sem deixar buraco
- [ ] Todas as balas são desenhadas com uma única chamada drawAtlas
- [ ] O jogo aguenta milhares de balas e o F3 mostra a contagem

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

