# Diretrizes de design e grid — Key Visual BNP

Regra para qualquer pessoa ou agente que crie ou edite peças nesta ferramenta: **nenhuma peça sai sem grid, alinhamento e proporção conferidos.** Estas diretrizes resumem o artigo "Grid Design" (Chief of Design, David Arty, 2018) e os acertos de diagramação já aprovados neste projeto.

## 1. Ordem de trabalho
1. **Suporte primeiro:** formato, orientação, limites técnicos (corte, dobra, sangria, resolução de impressão).
2. **Conteúdo e finalidade:** o que precisa ser lido, em que ordem, por quem, a que distância.
3. **Só então o grid:** colunas, linhas, margens, calhas, módulos. O grid é guia, não prisão: quebre-o de propósito quando a comunicação pedir, nunca por descuido.

## 2. Anatomia (vocabulário)
- **Margens:** vazio entre a borda e o conteúdo. Enquadram, dão respiro, abrigam informação secundária.
- **Colunas:** faixas verticais entre as margens. Quantidade e largura são decididas pelo projeto.
- **Linhas de base / guias horizontais:** dividem a altura, marcam início, pausa e respiro.
- **Módulo:** cruzamento de uma coluna com uma linha. **Zona:** conjunto de módulos.
- **Calha (gutter):** espaço entre colunas e linhas. Sempre constante.
- **Marcadores:** itens secundários na margem (paginação, nome da seção).

## 3. Tipos de grid
Uma coluna (texto contínuo) · duas colunas (iguais, ou desiguais com a larga com o dobro da estreita) · múltiplas colunas · **modular** (colunas × linhas, o mais seguro para réguas, cards e banners) · hierárquico (zonas de larguras diferentes).

## 4. Proporção áurea e terços
Divida o formato em 3 partes iguais; as 4 interseções são os pontos de interesse. Ponha o elemento principal (rosto, título, logo) perto de um ponto, não no centro morto, salvo em peças simétricas deliberadas. Subdivida os retângulos para achar pontos secundários.

## 5. Técnicas de composição
L, U, T, H, I e "suporte" (texto acima ou abaixo da imagem). Escolha uma e mantenha em todas as telas da série.

## 6. Espaço em branco e ritmo
O respiro é parte do layout. Defina o caminho do olhar (título, imagem, dados, créditos). Espaços iguais entre elementos do mesmo nível; espaços maiores só entre grupos diferentes.

## 7. Regras práticas desta ferramenta (aprovadas pelo Heijy)
- Defina uma **unidade base** `u` por peça (por exemplo, 1% da largura). Margem externa = múltiplo de `u`; calha = `u`; espaço entre grupos = 2u a 3u; entre rótulo e logo = 0,5u.
- Alinhamentos precisos, medidos em pixel depois de renderizar. Conferir sempre: eixo central, margem esquerda e direita iguais, espaços verticais iguais entre blocos do mesmo tipo.
- Logos de uma mesma linha: **mesma altura óptica**, não mesma largura. Entre logos da mesma linha, espaço constante. Rótulos (APOIO, REALIZAÇÃO, PATROCÍNIO, APRESENTAÇÃO) alinhados pelo mesmo lado do bloco, em caixa alta espaçada, bem menores que os logos.
- Hierarquia da régua, de cima para baixo: Realização/Produção (menor que o logo da exposição) · Apoio · Patrocínio/Apresentação (Governo de Goiás + Secult, SNC, Aldir Blanc, Ministério da Cultura, Governo do Brasil) · texto do edital.
- "Realização" nunca maior que o logo da exposição. O logo da exposição ganha destaque; a Balsa entra discreta.
- Logos de régua sempre sem fundo, em cor chapada (branco sobre fundo escuro), com área de proteção em volta.
- Fotos nunca esticadas; enquadramento com a figura principal centralizada ou num ponto áureo, sem cortar mãos, cabeça ou chapéu.
- Texto em cor com contraste mínimo 4,5:1 (3:1 acima de 24 px).
- Peças de impressão: tamanho real, sem reduzir a qualidade; fotos em resolução alta.
- Séries (carrossel, banners): mesma grade, mesmos eixos e mesmos espaços em todas as peças.

## 8. Checklist antes de entregar
1. O grid foi definido (colunas, linhas, margens, calha, unidade)?
2. Todos os elementos estão alinhados a ele?
3. Espaços iguais entre elementos iguais, medidos?
4. O elemento principal está num ponto de interesse?
5. Há respiro suficiente e o olhar tem caminho claro?
6. A série segue a mesma estrutura?
7. Renderizei e abri o resultado (recortes ampliados), em vez de supor?
