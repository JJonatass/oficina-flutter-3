# Aula 66 · Torres: alcance, alvo e projéteis

_Construir torres na grade, alcance circular, escolher o alvo (primeiro, último, mais forte, mais perto), mirar girando e projéteis instantâneos, guiados e em área._

Usa: Aulas 4, 16 e 65

## Teoria

As torres são o que o jogador controla. Quase todo tower defense se resume a três perguntas para cada torre, a cada quadro: **quem está no alcance?** **em quem atirar?** **posso atirar agora?**

#### Construir na grade

Torres ocupam blocos de 48×48 fora do caminho. Ao escolher uma torre na barra, um "fantasma" translúcido segue o dedo, verde onde pode construir e vermelho onde não pode (caminho, água, outra torre), com o círculo de alcance desenhado.

#### Alcance e escolha do alvo

Está no alcance quem tem `distância² <= alcance²` (comparar quadrados evita a raiz). Entre esses, a torre escolhe pela **estratégia**, que o jogador troca tocando na torre:

Estratégia | Critério | Bom para | 

Primeiro | maior progresso | o padrão: segura quem está quase chegando | 

Último | menor progresso | torres de lentidão no começo do caminho | 

Mais forte | mais vida | catapulta contra o gato grandão | 

Mais perto | menor distância | torres de curto alcance | 

#### Três tipos de projétil

- **Instantâneo** (latidor): o dano é aplicado na hora; desenha-se só um efeito.

- **Guiado** (bolinha): voa até o alvo corrigindo a direção; se o alvo morrer no caminho, segue até o último ponto e some.

- **Em área** (catapulta): mira a **posição futura** do alvo (progresso + velocidade × tempo de voo) e causa dano a todos num raio.

#### Mirar e cadência

A torre gira até o alvo com velocidade limitada e só atira quando o ângulo está perto o bastante. A cadência é um contador regressivo: atira quando chega a zero e volta para `1 / tirosPorSegundo`.

Procurar alvos entre centenas de inimigos para dezenas de torres pesa. Uma grade espacial (Aula 16) ou procurar só a cada 0,1 s resolve.

## Prática

1. Crie a barra de torres e o fantasma verde/vermelho com o círculo de alcance.
2. FAÇA: complete `escolherAlvo` com as quatro estratégias.
3. FAÇA: complete o giro limitado e a cadência da torre.
4. Faça os três projéteis: instantâneo, guiado e em área com mira na posição futura.
5. Toque numa torre para ver alcance, trocar a estratégia e vender.
6. Teste com 200 inimigos e 30 torres e meça o tempo do quadro.
7. Arquivos prontos desta aula (no fim da lista abaixo): `lib/inimigo.dart`. Eles completam o que a aula usa; leia, mas não precisa reescrever.

## Arquivos do exercício

- [`lib/torre.dart`](exercicio/lib/torre.dart)
- [`lib/inimigo.dart`](exercicio/lib/inimigo.dart)

## Pronto quando

- [ ] O fantasma mostra onde pode construir e o alcance
- [ ] As quatro estratégias escolhem o alvo certo
- [ ] As torres giram com limite e respeitam a cadência
- [ ] Os três projéteis funcionam e o jogo aguenta 200 inimigos e 30 torres

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

