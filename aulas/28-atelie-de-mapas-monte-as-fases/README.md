# Aula 28 · Ateliê de Mapas: monte as fases

_Montar as fases com os blocos redesenhados, em camadas, com objetos e paredes automáticas, testar jogando ali mesmo e exportar o .tmx para a Flame._

Usa: Aulas 17, 25 e 27

## Teoria

Com os blocos redesenhados no modo Blocos (Aula 27), falta montar as fases. O Ateliê de Mapas é o editor de fases da oficina: abre no navegador, usa os blocos da turma e salva no formato do Tiled (`.tmx`), então o que sai dele abre no Tiled e roda com o `flame_tiled`.

#### Camadas

Camada | Para quê | Colide? | 

Fundo | Chão do top-down, decoração atrás do caramelo | Não | 

Blocos | Chão e paredes da plataforma, muros do bairro | Sim, os blocos marcados como sólidos | 

Frente | Copas de árvore, topo de parede: fica por cima do caramelo (Aula 25) | Não | 

Objetos | Início, chegada, ossos, osso dourado, gato, pombo, tocha | Cada objeto vira um componente no jogo | 

A colisão sai dos blocos: quem marcou "sólido" no Ateliê de Sprites decidiu onde o caramelo pisa. Ninguém desenha retângulo de parede à mão.

#### Testar cedo, testar sempre

O botão **Testar fase** solta o caramelo no mapa, no modo plataforma (gravidade, pulo com tempo de coiote) ou top-down (8 direções). A física usa os mesmos números em blocos da Aula 29 (velocidade de 5,625 blocos/s, pulo de 16,25), então o que dá para pular no teste dá para pular no jogo. Água e espinhos tiram vida, e cair no buraco também.

#### Desenho de fase em 4 regras

- **Ensine sem texto.** A primeira vez que um perigo aparece, ele aparece num lugar seguro, onde errar custa pouco.

- **Ritmo:** desafio, descanso, desafio maior. Uma fase sem pausas cansa; uma sem desafios entedia.

- **Ossos mostram o caminho.** Uma fileira de ossos sobre um buraco diz "dá para pular aqui".

- **Um segredo por fase:** um osso dourado num canto que só quem explora encontra.

#### Mapas da Oficina 2

O Ateliê de Mapas abre os `.tmx` de 16×16 da Oficina 2 e converte para o tamanho dos blocos carregados (16 × 3 = 48), com os objetos no lugar certo. As fases antigas viram ponto de partida.

O pacote exportado traz a fase (.tmx), o tileset (.tsx e .png) e uma função `montarFase` em Dart que cria as paredes dos blocos sólidos e chama o seu código para cada objeto.

## Prática

1. No Ateliê de Mapas, use **Trocar blocos** e carregue o pacote .zip de blocos que a turma exportou na Aula 27.
2. Crie uma fase com o modelo Plataforma e redesenhe: 3 trechos com ritmo desafio, descanso, desafio maior.
3. FAÇA: use as 4 regras de desenho de fase: um perigo apresentado em lugar seguro, ossos mostrando os pulos e um osso dourado escondido.
4. Teste a fase a cada mudança grande. Se um pulo não dá, mude a fase, não a física.
5. Monte também um bairro com o modelo Top-down, usando a camada Frente para as copas das árvores.
6. FAÇA: exporte o pacote e ligue a fase ao jogo com a função `montarFase`, criando os componentes de cada objeto.

## Arquivos do exercício


**lib/caramelo_game.dart (onLoad, usando o código exportado)**

```
import 'fases/fase1_fase.dart';

@override
Future<void> onLoad() async {
  await montarFase(
    world,
    parede: (pos, tam) => Plataforma(position: pos, size: tam),
    objeto: (tipo, pos, props) {
      // FAÇA: crie o componente certo para cada tipo
      // inicio -> posição do caramelo; osso/dourado -> Osso; gato -> Gato(distancia: props['distancia'])
      // fim -> bandeira de chegada; tocha -> Tocha (Aula 24)
    },
  );
}
```

## Pronto quando

- [ ] A fase usa os blocos redesenhados pela turma
- [ ] O teste no Ateliê passa do início à chegada sem pulos impossíveis
- [ ] Há um perigo apresentado em lugar seguro e um osso dourado escondido
- [ ] A fase exportada roda no jogo com paredes e objetos criados pela montarFase

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

