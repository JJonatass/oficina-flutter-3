# Aula 83 · Uma IA que avalia jogadas

_O exército dos gatos pensando: gerar todas as jogadas de cada unidade, pontuar com uma função de avaliação (dano, chance de abate, perigo da casa) e personalidades diferentes só mudando pesos._

Usa: Aulas 53, 59 e 82

## Teoria

A IA tática não precisa "pensar como gente": ela **lista** as jogadas possíveis, dá uma **nota** para cada uma e escolhe a maior. A inteligência mora na função que dá a nota.

#### Gerar jogadas

Para uma unidade, uma jogada é (casa de destino, ação). Destinos: todas as casas alcançáveis (Aula 80). Ações em cada destino: atacar cada inimigo no alcance com visão, ou esperar. São algumas centenas de jogadas por unidade: dá para avaliar todas.

#### A função de avaliação

```
nota = pesoDano × dano esperado
     + pesoAbate × chance de derrotar o alvo
     + pesoAlvo × valor do alvo (o caramelo vale muito)
     − pesoContra × dano esperado do contra-ataque
     − pesoPerigo × perigo da casa
     + pesoTerreno × defesa do terreno
```

**Dano esperado** = dano × chance de acerto. O **perigo da casa** vem de um **mapa de ameaça**: para cada unidade do jogador, soma-se o dano que ela poderia causar em cada casa que ela alcança atacar no próximo turno. É calculado uma vez por fase.

#### Personalidades por pesos

Gato | Estilo | Pesos marcantes | 

Soldado | equilibrado | todos médios | 

Valentão | ataca sempre | dano alto, perigo quase zero | 

Atirador | cauteloso | perigo alto, contra-ataque alto | 

Guarda | defende uma área | bônus por ficar perto do ponto que protege | 

#### Ordem das unidades

A ordem importa: quem ataca primeiro pode abrir espaço ou enfraquecer um alvo para outro terminar. Uma regra simples funciona bem: a cada passo, avaliar a melhor jogada de **todas** as unidades que ainda não agiram e executar a de maior nota; repetir.

Erros de propósito deixam a IA mais humana: na dificuldade fácil, escolha entre as 3 melhores jogadas com sorteio em vez de sempre a melhor.

## Prática

1. FAÇA: complete a geração de jogadas de uma unidade (destinos × ações).
2. FAÇA: complete o mapa de ameaça das unidades do jogador.
3. FAÇA: complete a função de avaliação com os pesos.
4. Crie as 4 personalidades como conjuntos de pesos em JSON.
5. Faça a fase inimiga escolher, a cada passo, a melhor jogada entre todas as unidades restantes.
6. Crie a dificuldade fácil com sorteio entre as 3 melhores e compare com a normal.

## Arquivos do exercício

- [`lib/ia.dart`](exercicio/lib/ia.dart)

## Pronto quando

- [ ] Cada unidade inimiga gera e avalia todas as suas jogadas
- [ ] O mapa de ameaça faz a IA evitar casas perigosas
- [ ] As 4 personalidades se comportam de forma visivelmente diferente
- [ ] A IA escolhe a cada passo a melhor jogada entre todas as unidades, e o fácil erra de propósito

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

