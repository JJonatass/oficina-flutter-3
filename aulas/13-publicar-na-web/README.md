# Aula 13 · Publicar na web

_Build de release, WebAssembly, caminho base, tela de carregamento e publicação no itch.io ou na Vercel._

Usa: Aulas 10 e 12

## Teoria

A web é o jeito mais rápido de alguém jogar o seu jogo: um link e pronto. O build gera uma pasta `build/web` com arquivos estáticos, que qualquer hospedagem serve.

```
flutter build web --release            # padrão
flutter build web --release --wasm     # WebAssembly: mais rápido nos navegadores que suportam
flutter build web --base-href /caramelo/   # quando o jogo fica numa subpasta
```

#### Onde publicar

Lugar | Como | Bom para | 

itch.io | Compacte o **conteúdo** de `build/web` num .zip e envie como jogo HTML | Comunidade de jogos, game jams | 

Vercel | Suba `build/web` pelo painel, pela CLI ou por um repositório | Link próprio, deploy a cada push | 

GitHub Pages | Publique `build/web` com `--base-href /nome-do-repo/` | Grátis junto do código | 

#### Cuidados

- **Tamanho:** o primeiro carregamento baixa o motor do Flutter (alguns MB). Mostre uma tela de carregamento no `web/index.html` e mantenha as imagens leves.

- **Tela cheia e proporção:** no itch.io, marque o botão de tela cheia e use um tamanho 16:9, como 960×540.

- **Som:** só depois do primeiro toque (Aula 10).

- **Teclado e toque:** na web o jogador pode estar num celular. Os controles de toque da Aula 7 precisam aparecer.

O .zip do itch.io precisa ter o `index.html` na raiz. Compactar a pasta `web` inteira (com ela dentro) é o erro mais comum.

## Prática

1. Rode `flutter build web --release` e abra `build/web` com um servidor local (`python3 -m http.server` dentro da pasta).
2. Teste também com `--wasm` e compare o tempo de carregamento.
3. Edite `web/index.html`: título do jogo, cor de fundo igual ao céu e um texto Carregando.
4. Publique no itch.io como rascunho (ou na Vercel) e jogue pelo celular.
5. Mande o link para dois colegas e anote o que eles estranharam.

## Pronto quando

- [ ] O jogo abre por um link público
- [ ] Funciona no celular com os botões de toque
- [ ] A tela de carregamento tem o nome do jogo
- [ ] Dois colegas jogaram e você anotou o retorno

## Gabarito

Está em [GABARITO.md](GABARITO.md). Tente antes de abrir.

