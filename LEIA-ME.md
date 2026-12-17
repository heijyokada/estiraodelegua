# VISUAL BNP · app

Ferramenta de identidade visual da exposição *Boiadeiros na Pista*. É um site estático: não precisa de servidor próprio, banco de dados nem instalação.

## Arquivos (suba TODOS, com a mesma estrutura)

```
index.html            o app
data.json             biblioteca de grafismos e fontes da marca
kit-fotos.json       fotos de exemplo das peças padrão (carregadas junto com o data.json)
foto-padrao.jpg       foto inicial
saves-iniciais.js     seus saves atuais (logotipos, marca, peças, projeto salvo)
fonts/                fontes de texto (Lexend, Fraunces, Archivo: todos os pesos, com itálicos)
.nojekyll             necessário no GitHub Pages
serve.py, ABRIR_NO_COMPUTADOR.bat   só para abrir sem internet (não são usados no site)
```

## Publicar no GitHub Pages

1. Crie um repositório e suba o conteúdo desta pasta na raiz (não a pasta em si: o `index.html` tem que ficar na raiz do repositório).
2. No repositório: **Settings → Pages → Source: Deploy from a branch → main / (root) → Save**.
3. Em 1 ou 2 minutos o site fica em `https://SEU-USUARIO.github.io/NOME-DO-REPOSITORIO/`.

Também funciona igual no Netlify, Vercel ou Cloudflare Pages: é só arrastar a pasta.

## Saves: cada pessoa tem o seu

- O save fica guardado **no navegador de quem usa** (localStorage + IndexedDB). Cada computador, e cada navegador, tem o próprio save. O que uma pessoa faz não aparece para as outras.
- Na **primeira vez** que alguém abre o site, o app começa com os saves de `saves-iniciais.js`. Depois disso o save é só daquela pessoa, e o arquivo nunca mais sobrescreve nada.
- Para levar um trabalho de um computador para outro: **Arquivo → Cofre de segurança → Baixar tudo (arquivo)** e, no outro, **Restaurar de um arquivo**. Projetos soltos: **Arquivo → Arquivo no computador**.
- Limpar os dados do navegador apaga o save daquele navegador. Baixe o arquivo do cofre de vez em quando.

## Atualizar o app depois

Troque o `index.html`, o `data.json` e o `kit-fotos.json` juntos (o app confere a versão e, se um deles estiver velho no cache, recarrega sozinho uma vez). Quem já usa mantém o save. Não troque os nomes das chaves de armazenamento no código (`bnp-*-v32`, `oficina-letreiro-v32`, banco `key-visual-bnp-v32`), senão todo mundo começa do zero.
O GitHub Pages guarda cache por até 10 minutos: se a mudança não aparecer, recarregue com Ctrl+F5.

## Atenção

- O repositório é **público** (GitHub Pages gratuito). Qualquer pessoa pode ver e baixar os arquivos, mas só você (ou quem você autorizar) pode alterá-los.
- `saves-iniciais.js` tem só os logotipos, a marca e o estado das peças: **sem projetos salvos e sem fotos**.
- Os saves de cada pessoa ficam no navegador dela: nunca vão para o GitHub e ninguém vê o save de outra pessoa.
- Abrir o `index.html` com dois cliques **não funciona** (o navegador bloqueia a leitura do `data.json` fora de um site). Sem internet, use `ABRIR_NO_COMPUTADOR.bat` (precisa do Python instalado).

## Fontes (10 dez 2026)

- Fraunces, Lexend e Archivo têm todos os pesos (Thin a Black); Fraunces e Archivo também em itálico. O menu **Peso** de cada texto mostra só as variações que a família tem de verdade (instaladas também).
- **+ Instalar fonte personalizada** (aba Textos, abaixo de "+ Novo texto"): clique ou arraste os arquivos para o campo; aceita TTF, OTF, WOFF e WOFF2, vários arquivos de uma vez. A fonte fica guardada neste navegador e entra nas exportações (PNG, PDF, SVG).
- **Mistura de fontes** (em cada texto): a Fonte 1 é a fonte do texto; escolha a 2ª e a 3ª (opcional), quaisquer, inclusive as personalizadas, e o modo (alternada, invertida, aleatória). **🎲 Randomizar pesos** sorteia o peso de cada letra entre os pesos que a fonte dela tem; cada clique muda a seed (ou digite a seed). **Não randomizar** trava a seed e usa um peso só para todas. O menu de peso mostra só os pesos que todas as fontes misturadas têm.
- Cada fonte da mistura tem um campo de tamanho (%, 100 = tamanho do texto).
- **↺ Voltar todo o app ao padrão** (aba Arquivo, no topo): refaz todas as peças dos 5 eixos e apaga edições, artes salvas nas variações e a foto escolhida. Mantém logotipos, marca, projetos salvos, fontes instaladas e o cofre. Pede confirmação e oferece "Salvar como, primeiro".

## Aplicar em fotografias (aba nova)
- Carregue a foto (clique, arraste ou Ctrl+V) → "Analisar ambiente" (linhas, pontos de fuga, lente, profundidade, normais, luz, reflexos, materiais, pessoas/plantas/céu) → as artes salvas aparecem no topo como anexos.
- Clique num anexo: a arte entra num plano 3D (parede, chão ou de frente), com a luz, a sombra, a textura e os reflexos da foto. Em quinas, escolha a superfície no painel; para precisão máxima, "Marcar plano com 4 cliques".
- Controles: arrastar = mover na superfície; setas coloridas = X, Y, Z (afastar); quadrados = tamanho; bolinha amarela = girar; Shift+arrastar = girar em 3D; roda = tamanho; pincel = o que fica na frente. Exporta PNG/JPG em resolução cheia.
- Criar tem novas categorias com mockups (merchandising, promocionais, sinalização, veículos e frota); os mesmos desenhos estão em Grafismos.
- O app abre sempre na aba Arquivo com o Modelo em branco (a peça anterior continua guardada).

## Meus gráficos (aba Grafismos)
- "+ Inserir gráfico": clique, arraste ou cole (Ctrl+V). Aceita PNG (com fundo transparente), JPG, WEBP, GIF, SVG, PDF, AI, TIFF e EPS.
- PDF, AI, TIFF e EPS passam pelo servidor do app: abra pelo ABRIR_NO_COMPUTADOR.bat. PDF e AI entram como vetor; EPS precisa do Ghostscript instalado (sem ele, entra só a prévia, se o arquivo tiver).
- Qualquer grafismo (inclusive os seus) pode ser arrastado do painel direto para o ponto da arte. O que é arrastado fica na camada "Na frente" (por cima da foto e dos textos); dá para desmarcar no painel.
- Seus gráficos ficam guardados no navegador, vão junto no "Salvar projeto" e na receita, e não somem com "Voltar todo o app ao padrão".

## Novidades da v20
- Criar > Marca > "Réguas de patrocínio": duas pranchetas (vertical e horizontal). Botão "▤ Régua" na barra de pranchetas (ou duplo clique na régua) abre o editor: trocar logos (arquivo, colar ou biblioteca), editar rótulos (Produção, Apoio, Apresentação...), cor dos logos (colorida, branca, preta ou cor da paleta), alinhamento, divisores e texto legal. A Balsa (Produção) vem sempre primeiro.
- Caixa de seleção ao lado de cada prancheta: só as marcadas saem na exportação. Em Exportar > lote, o modelo "Réguas de patrocínio" também pode ser marcado.
- Banners, folder (verso) e carrossel (tela 5) usam a régua modular.
- DIRETRIZES_DE_DESIGN.md: regras de grid e diagramação para qualquer assistente que for criar peças novas.

## Novidades da v20
- Todas as réguas antigas foram substituídas pela régua modular (banners, folder, legendas, carrossel). As réguas antigas saíram da biblioteca de grafismos.
- A última página de todo carrossel, em qualquer eixo narrativo, ganha a régua com a cor das letras da paleta (muda para escuro sozinha se o fundo for claro).
- Na legenda a régua usa o verde do adesivo.
- No editor da régua, "Cor dos logos" agora tem "Cor das letras da paleta" e "Cor de destaque da paleta".

## v20
- Peças de fábrica de A Experiência já saem com as réguas novas: banners e verso do folder com SECULT | GOV GO; tela 5 do carrossel com o card vertical (Produção Balsa, Apoio, Ferrão, Patrocínio, texto do edital).
- Modelo "Réguas de patrocínio" nos 4 eixos: fundo vivo na cor do eixo, textura do eixo, símbolo amarelo do eixo e ondas em creme. Símbolo da Balsa: rosa de 8 pétalas (E14).
- Banner 01 com mais respiro entre o título e a borda superior.

## v21
- Card de anúncio padrão = a sua versão salva (projeto-bnp.bnp.json). A faixa de ondas com os soizinhos agora é feita de grafismos da biblioteca (Serpentina F03 e Sol E13), editáveis um a um, em vez de uma tira fixa.
- Salvamento: o nome do arquivo não repete mais ".bnp" (fica projeto-bnp.json; arquivos antigos .bnp.json abrem normalmente).
