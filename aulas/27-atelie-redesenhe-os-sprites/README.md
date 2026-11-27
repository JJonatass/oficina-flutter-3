# Aula 27 · Ateliê: redesenhe os sprites

_Desafio de arte: a turma pega os sprites da Oficina 2 ampliados para 48×48 e redesenha cada posição no Ateliê de Sprites, até virar animação pronta para a Flame._

Usa: Aulas 3 e 24 a 26

## Teoria

Os sprites da oficina têm 16×16 pixels: o caramelo inteiro cabe em 256 pixels. Em 48×48 são 2.304, nove vezes mais espaço para olhos, orelhas, pelagem e animações mais suaves. A base já existe: os mesmos sprites da Oficina 2, ampliados. **O desafio desta aula é melhorá-los.**

#### Por que 48 e não 32 ou 64?

- **É 3× 16.** Mapas, grade e proporções da oficina continuam valendo: tudo multiplica por 3.

- **Fecha com telas comuns.** 960×540 (3× 320×180) cabe exatamente 2 vezes numa tela Full HD, sem pixel deformado.

- **Ainda é pixel art.** Dá para desenhar à mão; um aluno anima um personagem em uma ou duas aulas.

#### A base ampliada

A ampliação usa o algoritmo Scale3x, que arredonda as diagonais mas **não cria detalhe nenhum**: o caramelo continua com os traços de 16×16. É o ponto de partida, não o fim.

#### O Ateliê de Sprites

O Ateliê de Sprites é a ferramenta da oficina para essa tarefa. Ele abre com o caramelo da Oficina 2 já carregado e organiza o trabalho como num estúdio de animação:

- **Um quadro por posição.** Cada animação (parado, andar, correr, pular, atacar, dano) é uma fila de quadros, e cada quadro é desenhado à parte.

- **Papel vegetal.** O quadro anterior aparece em vermelho clarinho e o próximo em azul, por baixo do atual, para cada posição encaixar na seguinte.

- **Chão e centro.** Duas linhas-guia mostram onde ficam os pés e o meio do corpo. Com os pés sempre no chão, o personagem não "pula" sozinho entre os quadros. Os botões de empurrar ajustam o desenho inteiro pixel a pixel.

- **Prévia tocando.** A animação roda ao lado enquanto você desenha, na velocidade escolhida, e pode andar pela tela para conferir a corrida.

- **Biblioteca da Oficina 2.** Todos os sprites da oficina, já ampliados, para importar como base.

- **Exportar para a Flame.** Gera a folha com todas as animações (uma por linha), um JSON e o código Dart que monta o `SpriteAnimationGroupComponent`.

#### Modo Blocos: o cenário

Para grama, terra, tijolo, pedra e água, crie um projeto novo com o modelo **Blocos da Oficina 2**. Os 24 blocos ampliados aparecem numa grade, cada um com o número que o Tiled usa.

- **Desenho contínuo nas bordas:** o que sai por um lado do bloco entra pelo outro, e a textura emenda sem costura quando o bloco se repete.

- **Ver emendas:** desloca a vista em meio bloco e põe as bordas no meio da tela, para você corrigir a costura desenhando direto sobre ela.

- **Prévia repetida:** mostra o bloco 3×3, ou alternado com outro (grama ao lado de terra, por exemplo).

- **Nome e sólido:** cada bloco ganha um nome e a marcação de sólido. Os dois vão para o arquivo `.tsx` que o Tiled abre direto, e o código exportado cria as paredes da fase a partir dos blocos sólidos.

#### Como redesenhar bem

- **Silhueta primeiro.** Redesenhe o contorno na nova resolução. Se a silhueta preta já diz "é o caramelo", o resto é detalhe.

- **Paleta da turma.** 3 ou 4 tons por material (pelo, focinho, coleira), definidos juntos e usados por todos. Assim os sprites de grupos diferentes combinam.

- **Luz de cima.** Clareie as bordas de cima e escureça as de baixo. As ferramentas Clarear e Escurecer do Ateliê puxam a cor para o amarelo e para o roxo, como fazem os pixel artists.

- **Mais quadros.** A corrida passa de 4 para 6 quadros, o pulo ganha 3 (subindo, no alto, caindo) e o personagem ganha ataque e dano.

- **Teste no jogo cedo.** Exporte uma versão ainda feia e coloque no jogo. Ver o personagem andando no cenário mostra o que precisa melhorar.

Arte de pacotes prontos também vale (Kenney, itch.io), com licença para jogos e crédito quando pedido. Só não misture estilos muito diferentes no mesmo jogo.

## Prática

1. Em turma, definam a paleta: 3 ou 4 tons para o pelo do caramelo, o focinho, o contorno, o gato e o pombo. Ponham as cores na paleta do Ateliê e salvem o projeto para todos usarem o mesmo.
2. Dividam o trabalho por grupo: caramelo (parado, andar, correr), caramelo (pular, atacar, dano), gato, pombo, ossos e coração, e um grupo para os blocos de cenário no modo Blocos.
3. FAÇA: no Ateliê, importe a base da Biblioteca da Oficina 2 e redesenhe cada quadro por cima: silhueta, cores da paleta, luz e sombra.
4. FAÇA: complete os quadros que faltam (corrida de 6, pulo de 3, ataque de 4, dano de 1), conferindo com o papel vegetal e mantendo os pés no chão.
5. Exporte o pacote para a Flame, copie a folha para `assets/images/` e troque o carregamento do caramelo pelo código gerado.
6. Mostrem os sprites para a turma num painel antes/depois e votem no que mais melhorou.

## Arquivos do exercício


**Lista de quadros (contrato com o código)**

```
caramelo   parado 2 · andar 4 · correr 6 · pular 3 (subindo, no alto, caindo) · atacar 4 · dano 1
blocos     os 24 da Oficina 2 (modo Blocos), grama/terra/pedra/tijolo/madeira marcados como sólidos
gato       andar 4 · alerta 1 · ataque 3
pombo      voar 4
osso       brilho 6
coracao    1
Todos em quadros de 48×48, pés na linha do chão do Ateliê, olhando para a direita.
```

## Pronto quando

- [ ] A turma definiu e usou uma paleta comum
- [ ] Cada quadro foi redesenhado por cima da base, não só ampliado
- [ ] As animações têm os quadros da lista, com os pés no chão
- [ ] O caramelo redesenhado roda no jogo pelo código exportado do Ateliê

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

