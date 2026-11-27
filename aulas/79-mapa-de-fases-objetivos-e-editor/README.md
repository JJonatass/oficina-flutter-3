# Aula 79 · Mapa de fases, objetivos e editor

_Objetivos de fase no match-3 (coletar, limpar, em N jogadas), estrelas, o mapa de fases com progresso salvo, retorno tátil e sonoro, e um editor de fases de empurra-caixas para a turma._

Usa: Aulas 10, 15, 28 e 78

## Teoria

Um puzzle vira um jogo com **progresso**: fases que liberam outras, estrelas para caçar e um motivo para voltar amanhã.

#### Objetivos no match-3

Objetivo | Exemplo | 

Coletar | 20 ossos e 15 queijos em 25 jogadas | 

Limpar | remover todas as poças de lama (casas que somem ao combinar em cima) | 

Descer | levar 3 brinquedos até a última linha | 

Pontos | 15.000 pontos em 20 jogadas | 

A fase é um JSON: tamanho, casas bloqueadas, tipos de petiscos, objetivo e jogadas. Jogadas que sobram viram cascatas finais de bônus (a parte mais divertida de vencer).

#### Estrelas

- **Match-3:** 1 estrela ao cumprir o objetivo; 2 e 3 por pontos.

- **Empurra-caixas:** 1 por resolver, 2 com até 1,5× os empurrões da solução ótima, 3 com o ótimo (calculado pelo resolvedor da Aula 78).

#### O mapa de fases

Uma trilha rolável (um `ListView` com o caminho desenhado), cada fase um botão com as estrelas conquistadas. A fase seguinte libera ao vencer. O progresso salvo é só um mapa `fase → melhor resultado`.

#### Retorno

Em puzzles, o retorno é o que dá prazer: som com tom subindo a cada nível da cascata, vibração leve (`HapticFeedback.lightImpact`) ao combinar, a caixa "encaixando" na marca com um brilho, e a fase resolvida com confete.

#### Editor de fases

Uma tela de grade onde se pinta parede, marca, caixa e caramelo, com um botão **Testar** e um botão **Verificar** que roda o resolvedor e mostra se a fase tem solução e com quantos empurrões. Exporta o formato de texto da Aula 77. A turma faz um campeonato de fases.

O editor pode reaproveitar o Ateliê de Mapas: a camada de objetos com caixa, marca e início, exportando para o texto clássico.

## Prática

1. Escreva 10 fases de match-3 em JSON com objetivos diferentes.
2. FAÇA: complete a avaliação do objetivo e as estrelas dos dois modos.
3. Crie o mapa de fases rolável, com liberação e progresso salvo.
4. Acrescente sons com tom crescente, vibração leve e os brilhos de encaixe.
5. FAÇA: crie o editor de empurra-caixas com Testar, Verificar e exportar texto.
6. Faça o campeonato: cada aluno cria uma fase, o resolvedor confere, a turma joga.

## Arquivos do exercício

- [`lib/progresso/estrelas.dart`](exercicio/lib/progresso/estrelas.dart)

## Pronto quando

- [ ] As 10 fases de match-3 têm objetivos diferentes e bônus de jogadas sobrando
- [ ] As estrelas dos dois modos são calculadas certo
- [ ] O mapa de fases libera a próxima e salva o progresso
- [ ] O editor testa, verifica com o resolvedor e exporta, e o campeonato aconteceu

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

