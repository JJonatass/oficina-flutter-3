# Aula 47 · Adversários que pilotam

_Karts controlados pelo computador seguindo a linha ideal por pontos da pista, freando antes das curvas, com personalidades, colisão entre karts e um elástico discreto._

Usa: Aulas 22, 34 e 45

## Teoria

Os adversários usam **o mesmo kart** do jogador, com a mesma física. A IA só decide os comandos: acelerar, frear, volante, derrapar. Como a IA da luta (Aula 34), ela não trapaceia na física.

#### A linha ideal

No Ateliê de Mapas, uma sequência de pontos marca a **linha ideal** da pista: aberta antes da curva, encostando por dentro no meio, abrindo de novo na saída. O kart mira o próximo ponto e, ao chegar perto, passa a mirar o seguinte.

#### Volante: o ângulo até o ponto

Calcule o ângulo entre o nariz do kart e a direção do ponto. Volante = esse ângulo, limitado entre −1 e 1. Simples e eficiente.

#### Frear antes da curva

Olhe dois ou três pontos à frente: se a pista dobra muito lá (ângulo grande entre os trechos), a curva está chegando. Se a velocidade for maior que a segura para aquela curva, solta o acelerador ou freia. É isso que faz a IA parecer piloto, e não um ímã.

#### Personalidades

Piloto | Velocidade máx. | Freia na curva | Erros | 

Gato apressado | 100% | tarde | às vezes erra a curva | 

Pombo cuidadoso | 92% | cedo | quase nunca | 

Vizinho Totó | 96% | na hora | raros | 

Cada piloto também desvia um pouco da linha ideal (um deslocamento lateral próprio), para os karts não andarem em fila indiana.

#### Elástico (com moderação)

Se a IA está muito à frente do jogador, ela perde um pouco de velocidade máxima; muito atrás, ganha um pouco. Mantém a corrida disputada. Use no máximo uns 8% para cada lado: elástico forte é percebido e irrita.

Colisão entre karts: dois círculos que se encostam se empurram na direção oposta, na metade da sobreposição cada um. Batidas viram parte da corrida.

## Prática

1. Marque no Ateliê de Mapas os pontos da linha ideal, numerados, com objetos.
2. Crie `lib/corrida/piloto_ia.dart`.
3. FAÇA: complete o volante pelo ângulo até o ponto e a troca de ponto ao chegar perto.
4. FAÇA: complete o freio antes das curvas olhando pontos à frente.
5. Crie 3 personalidades e um deslocamento lateral próprio para cada uma.
6. Ponha colisão entre karts, o elástico de até 8% e corra contra 3 adversários.

## Arquivos do exercício

- [`lib/corrida/piloto_ia.dart`](exercicio/lib/corrida/piloto_ia.dart)

## Pronto quando

- [ ] Os adversários completam voltas sozinhos, freando antes das curvas
- [ ] As três personalidades andam e erram de jeitos diferentes
- [ ] Os karts não andam em fila e batem entre si
- [ ] A corrida fica disputada sem o elástico ser percebido

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

