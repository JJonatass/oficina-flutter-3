# Aula 63 · Economia: caixa de envio, loja e máquinas

_Vender pela caixa de envio, comprar sementes na loja com horário, preço por qualidade, receitas de fabricação e máquinas que transformam itens com o passar do tempo._

Usa: Aulas 22, 54, 60 e 62

## Teoria

A economia fecha o ciclo da fazendinha: **plantar → colher → vender → comprar mais sementes e melhorias**. Se o ciclo for lento demais, o jogo cansa; rápido demais, acaba sem graça.

#### Vender e comprar

- **Caixa de envio:** o jogador deposita itens a qualquer hora; o valor é pago **de noite**, ao dormir (escuta `NovoDia`). Na manhã, uma tela mostra o que foi vendido e o total.

- **Preço por qualidade:** normal ×1, prata ×1,25, ouro ×1,5 (arredondado para baixo).

- **Loja do seu Bento:** abre das 9h às 17h, fecha às quartas. O estoque de sementes muda por estação.

#### Fabricação

Receitas são dados: ingredientes e resultado. "Cerca: 2 madeiras", "Espantalho: 50 madeiras, 1 carvão, 20 fibras", "Conserveira: 50 madeiras, 40 pedras, 8 carvões". A tela mostra só as receitas aprendidas e acinzenta as que faltam ingredientes.

#### Máquinas que levam tempo

A **conserveira** recebe uma colheita e, depois de um tempo do jogo, devolve uma conserva que vale mais. Ela não é atualizada a cada quadro: guarda **quando fica pronta**, em minutos do jogo, e escuta `NovaHora` para conferir. Assim funciona mesmo se o jogador estiver longe, em outro mapa ou dormindo.

Máquina | Entra | Sai | Tempo | 

Conserveira | qualquer colheita | conserva (2× + 50) | 1 dia | 

Forno | 5 minérios + 1 carvão | barra de metal | 30 minutos | 

Caixa de abelhas | nada | mel | 4 dias, fora do inverno | 

#### Equilibrar pelo lucro por dia

Como nas Aulas 54 e 59, os números vêm de uma planilha ou simulação: lucro por dia de cada cultura = (preço × colheitas na estação − custo da semente) ÷ dias. Uma cultura que ganha de todas em tudo vira a única plantada.

Ferramentas melhoradas (regador de cobre rega 3 blocos, de ferro 5) dão ao dinheiro um uso além de sementes, e cada melhoria muda a forma de jogar.

## Prática

1. Crie a caixa de envio que guarda itens e paga ao virar o dia, com a tela de resumo da manhã.
2. Crie a loja do seu Bento com horário, folga e estoque por estação.
3. FAÇA: complete o preço por qualidade e a fabricação com conferência de ingredientes.
4. FAÇA: complete a máquina que guarda quando fica pronta e confere a cada hora.
5. Coloque conserveira, forno e caixa de abelhas no mapa, com o ícone do produto pronto piscando sobre elas.
6. Monte a tabela de lucro por dia das 4 culturas e ajuste os preços para cada uma ter seu momento.

## Arquivos do exercício

- [`lib/economia/maquina.dart`](exercicio/lib/economia/maquina.dart)

## Pronto quando

- [ ] A caixa de envio paga ao dormir e mostra o resumo de manhã
- [ ] A loja respeita horário, folga e estoque da estação
- [ ] Fabricar só libera com os ingredientes, e o preço depende da qualidade
- [ ] As máquinas terminam no tempo certo mesmo com o caramelo longe ou dormindo

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

