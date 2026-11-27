# Aula 29 · Migrar o jogo para 48×48

_Tirar os números mágicos do código, trocar a resolução virtual para 960×540 e converter mapas e física sem quebrar o que já funciona._

Usa: Aulas 4, 8, 17 e 27

## Teoria

Trocar 16 por 48 parece só mudar um número, mas ele está espalhado pelo código: tamanho dos sprites, hitboxes, velocidade, gravidade, força do pulo, raio do ímã, distância de percepção dos gatos, posição dos objetos no mapa. A migração segura tem um princípio: **medir tudo em blocos**.

#### Unidade de bloco

Em vez de "90 pixels por segundo", pense "5,625 blocos por segundo". Uma constante no núcleo converte:

```
// core_game/lib/src/escala.dart
const double bloco = 48;            // era 16
double b(double blocos) => blocos * bloco;

static final velocidadeMax = b(5.625);   // era 90 px/s
static final gravidade    = b(37.5);   // era 600 px/s²
static final forcaPulo    = b(16.25);  // era 260 px/s
```

Feito isso, o jogo inteiro muda de escala trocando **uma** linha. É o mesmo princípio do núcleo da Aula 16: um lugar só para cada decisão.

#### Resolução virtual

`CameraComponent.withFixedResolution(width: 960, height: 540)`. O jogador continua vendo 20 × 11,25 blocos, como antes. Numa tela Full HD, cada pixel do sprite vira 2×2 pixels da tela, sem deformar.

#### Mapas do Tiled

O tileset novo vem do modo Blocos do Ateliê (Aula 27): a folha .png e o .tsx, já com as propriedades nome e sólido. Os blocos mudam quando você troca o tileset, mas os **objetos** (caramelo, gatos, tochas, paredes) estão gravados em pixels. Um script multiplica por 3 o x, o y, a largura e a altura de cada objeto e o tamanho de bloco do mapa.

#### Testes como rede de segurança

Os testes da Aula 8 e das Partes 5 e 6 usam pixels em vários lugares. Converta os testes para blocos **primeiro**, veja todos passarem em 16, troque para 48 e rode de novo. Se algo quebrar, o teste aponta onde.

Migre um jogo por vez, começando pela masmorra (menos objetos de mapa). Mantenha a versão 16×16 num branch do Git até a de 48 estar inteira.

## Prática

1. Crie um branch `arte-48` no Git antes de mexer.
2. FAÇA: crie `escala.dart` no núcleo e troque todos os números de pixel do caramelo, dos inimigos, dos tiros e da IA por `b(...)`. Com `bloco = 16`, o jogo deve continuar idêntico.
3. Converta os testes para blocos e veja todos passarem.
4. Troque `bloco` para 48, a resolução virtual para 960×540 e os sprites pelos da Aula 27.
5. Rode o script de conversão nos mapas .tmx e troque o tileset pelo de 48×48.
6. Rode os testes, jogue as três partes e meça o FPS no celular (Aula 12). Só então junte o branch.

## Arquivos do exercício


**core_game/lib/src/escala.dart**

```
/// Tamanho de um bloco em pixels. Mude aqui para mudar a escala do jogo inteiro.
const double bloco = 16;   // FAÇA: depois da conversão, troque para 48

/// Converte blocos em pixels.
double b(double blocos) => blocos * bloco;

/// Resolução virtual: 20 × 11,25 blocos.
final double larguraTela = b(20);
final double alturaTela = b(11.25);
```

**tools/converter_tmx.py**

```
# Uso: python3 tools/converter_tmx.py assets/tiles/bairro.tmx 3
import sys
import xml.etree.ElementTree as ET

caminho, fator = sys.argv[1], float(sys.argv[2])
arvore = ET.parse(caminho)
mapa = arvore.getroot()

for chave in ('tilewidth', 'tileheight'):
    mapa.set(chave, str(int(int(mapa.get(chave)) * fator)))

for obj in mapa.iter('object'):
    for chave in ('x', 'y', 'width', 'height'):
        if obj.get(chave) is not None:
            obj.set(chave, str(float(obj.get(chave)) * fator))

arvore.write(caminho.replace('.tmx', '_48.tmx'), encoding='UTF-8', xml_declaration=True)
print('ok: troque também o tileset (.tsx) para os blocos de 48×48')
```

## Pronto quando

- [ ] Com bloco = 16 o jogo ficou idêntico depois da troca para b(...)
- [ ] Os testes usam blocos e passam em 16 e em 48
- [ ] Os três jogos rodam em 960×540 com os sprites de 48×48
- [ ] Os mapas foram convertidos pelo script, com objetos no lugar certo
- [ ] O FPS no celular continua aceitável

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

