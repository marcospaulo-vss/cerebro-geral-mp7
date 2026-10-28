---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "21 - Tudo sobre a criação de Gráficos no Excel"
aulas: "#F165 a #F168"
atualizado: 2026-10-28
---
# Módulo 21 — Gráficos (coluna, barra, pizza/rosca e linha)

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

Como inserir, montar a fonte de dados e ajustar os quatro gráficos básicos do Excel (coluna, barra, pizza/rosca e linha), com o truque de ligar o título do gráfico a uma célula e a regra de nunca misturar totais nos dados do gráfico.

Base usada em todas as aulas: um mini "Fluxo de caixa" com vendedores nas linhas (Vendedor A, B, C...) e vendas por mês nas colunas (março a junho), título na linha 2 e cabeçalho na linha 3 (dados em B3:F…). A aula #F165 é a numerada "2" do módulo; a "1" não está neste lote.

## Aulas

### #F165 — Gráfico de coluna (18 min)
- **O que ensina:** onde ficam os gráficos, as duas formas de inserir, a anatomia do gráfico (área do gráfico x área de plotagem), a caixa Selecionar Dados, os tipos de coluna (agrupada, empilhada, 100% empilhada, 3D), as guias Design/Formatar, Mover Gráfico, título ligado a célula e a diferença entre analisar por linhas ou por colunas.
- **Passo a passo:**
  1. **Onde fica:** guia **Inserir > grupo Gráficos**. O primeiro botão (canto superior) é o de **coluna/barra**: tem Coluna 2D, Coluna 3D, Barra 2D e Barra 3D. Também há **Gráficos Recomendados**.
  2. **Forma 1 (mais comum):** selecione o intervalo **com o cabeçalho** (ex.: B3:F4 = cabeçalho + um vendedor) > Inserir > Coluna 2D > **Coluna agrupada**.
  3. **Forma 2:** clique numa célula vazia > Inserir > Coluna. O gráfico vem vazio (ou com dados que o Excel "adivinhou"). Para limpar: botão direito na área do gráfico > **Selecionar Dados** > na esquerda ("Entradas de Legenda (Série)" = valores do eixo vertical) clique em **Remover** em cada série; a direita ("Rótulos do Eixo Horizontal (Categorias)") se esvazia junto. Depois, em **Intervalo de dados do gráfico**, clique na setinha, selecione B3:F4, volte na seta e dê OK.
  4. **Anatomia:** passe o mouse e pare: "Área do Gráfico" é a moldura externa; "Área de Plotagem" é onde ficam barras e linhas de grade. Quando o gráfico é selecionado, o Excel pinta a fonte de dados: **vermelho** = título/nome da série, **azul** = valores (eixo vertical), **roxo** = categorias (eixo horizontal).
  5. **Guias contextuais** (só aparecem com o gráfico selecionado): **Design** e **Formatar** (em versões antigas, também **Layout**). Na Design, da esquerda para a direita: **Adicionar Elemento de Gráfico** (eixos, títulos de eixo, título, rótulos, legenda, linhas de grade), **Layout Rápido**, **Alterar Cores**, **Estilos de Gráfico**, **Alternar Linha/Coluna**, **Selecionar Dados**, **Alterar Tipo de Gráfico**, **Mover Gráfico**.
  6. **Mover Gráfico:** Design > Mover Gráfico > **Objeto em:** (escolhe outra planilha existente) ou **Nova planilha** (folha só de gráfico).
  7. **Alterar Tipo de Gráfico:** coluna agrupada (padrão), **empilhada** (soma as séries numa coluna só por categoria), **100% empilhada** (cada coluna vai a 100%, mostra proporção) e as versões 3D.
  8. **Ampliar a série:** com o gráfico selecionado, o intervalo de origem fica destacado na planilha; passe o mouse no canto até virar seta de duas pontas e **arraste para baixo** para incluir mais vendedores. O gráfico se atualiza na hora (cada vendedor ganha uma cor).
  9. **Título que sumiu:** ao passar de uma série para três, o título (que era o nome do vendedor) some. Recoloque pelo botão **"+" (Elementos do Gráfico)** ao lado do gráfico > marcar **Título do Gráfico**. Sem o "+" (versões antigas): guia **Layout > Título do Gráfico**.
  10. **Título ligado a célula (o jeito que ele recomenda):** clique **uma vez na borda** da caixa do título (cursor em cruz de quatro setas, não o cursor de texto) > clique na **barra de fórmulas** > digite `=` > clique na célula do título da base (ex.: B2 "Fluxo de caixa") > **Enter**. A partir daí, mudar a célula muda o título. A alternativa é dar dois cliques no título e digitar, mas fica fixo.
  11. **Por colunas:** apague o gráfico, selecione a coluna de nomes + março e abril > Inserir > Coluna agrupada. Agora cada vendedor é uma categoria e as cores são os meses (azul = março, laranja = abril). Mudando para **empilhada**, março fica embaixo e abril em cima, numa coluna por vendedor.
- **Exemplo da aula e resultado:** primeiro um vendedor ao longo de 4 meses; depois três vendedores (uma cor por vendedor); depois todos os vendedores em março x abril. Passar o mouse numa barra mostra série, categoria e valor (ex.: abril, R$ 89).
- **Pegadinhas e erros que ele aponta:**
  - **Não misture totais com os dados do gráfico.** Uma coluna/linha de Total distorce a comparação mês a mês. Se precisar, faça um gráfico separado só de totais.
  - Selecione sempre o **cabeçalho** junto, é ele que dá nome às séries e categorias.
  - **Ctrl+Z não desfaz "Mover Gráfico"**: para voltar, faça Mover Gráfico de novo apontando a planilha original.
  - Para **apagar o gráfico**, clique na **área do gráfico** (borda/espaço em branco) e tecle Delete. Clicando na área de plotagem, o Delete não apaga nada.
  - Prefira **2D**. O 3D "fica bacana" mas dificulta a leitura com muitos dados.
  - As guias Design/Formatar só aparecem com o gráfico selecionado.
- **No Google Sheets:** Inserir > Gráfico abre o **Editor de gráficos** (aba Configurar: tipo, intervalo, séries, "Alternar linhas/colunas"; aba Personalizar: título, eixos, cores). Tipos coluna, coluna empilhada e 100% empilhada existem; 3D só em pizza (não citado no curso). Título ligado a célula **não existe** no Sheets: o título é texto fixo; o contorno é usar a primeira linha/coluna do intervalo como cabeçalho ou montar o título numa célula acima do gráfico (não citado no curso). "Mover para página própria" existe no menu do gráfico (⋮ > Mover para a própria página) (não citado no curso).

### #F166 — Gráfico de barra (4 min)
- **O que ensina:** o gráfico de barra é o de coluna deitado (cresce na horizontal). Mostra Alternar Linha/Coluna, redimensionar com Shift, selecionar linhas não contíguas com Ctrl e editar o intervalo das categorias.
- **Passo a passo:**
  1. Selecione cabeçalho + três vendedores > **Inserir > (botão coluna/barra) > Barra 2D** (há barra agrupada, empilhada, 100% empilhada e 3D).
  2. **Design > Alternar Linha/Coluna** troca o que está no eixo (meses) pelo que está na legenda (vendedores). Clicar de novo desfaz.
  3. **Redimensionar:** arraste as bolinhas dos cantos/lados. Com **Shift** segurado, mantém a proporção.
  4. **Linhas não vizinhas:** selecione o cabeçalho e, com **Ctrl** segurado, as linhas dos vendedores que quer comparar > Inserir > Barra.
  5. **Editar categorias:** botão direito > Selecionar Dados > em "Rótulos do Eixo Horizontal (Categorias)" clique **Editar** > setinha > ajuste o intervalo.
  6. Título: mesma técnica de `=` na barra de fórmulas apontando a célula.
- **Exemplo da aula e resultado:** vendedores no eixo vertical e meses como cores; com Alternar Linha/Coluna, meses no eixo e vendedores como cores.
- **Pegadinhas e erros que ele aponta:** redimensionar sem Shift distorce; sempre leve o cabeçalho na seleção.
- **No Google Sheets:** tipo **Gráfico de barras** no Editor de gráficos; "Alternar linhas/colunas" fica em Configurar. Seleção não contígua com Ctrl funciona para criar o gráfico, ou adicione intervalos em "Intervalo de dados" separados por vírgula (não citado no curso).

### #F167 — Gráficos de pizza e rosca (6 min)
- **O que ensina:** pizza e rosca servem para **poucas informações** (ele sugere no máximo 3 fatias) e **uma série só**. Mostra rótulos de dados e as variações de pizza.
- **Passo a passo:**
  1. Selecione nomes + **um único mês** (ex.: dois vendedores em março, com cabeçalho) > **Inserir > Gráfico de Pizza** (terceiro botão do grupo Gráficos) > primeira opção (Pizza 2D).
  2. **Valores nas fatias:** botão **"+" > Rótulos de Dados**. Sem o "+": guia **Layout**. Ou **Design > Adicionar Elemento de Gráfico > Rótulos de Dados >** Nenhum / Centro / Extremidade Interna / Extremidade Externa / Melhor Ajuste / Texto Explicativo de Dados. No mesmo menu: Título (nenhum, acima, sobreposto) e Legenda.
  3. Para escolher vendedores salteados: selecione o cabeçalho, e com **Ctrl** selecione os nomes desejados, depois o cabeçalho do mês e os valores correspondentes > Inserir > Pizza > "+" > Rótulos de Dados.
  4. **Alterar Tipo de Gráfico:** pizza 3D, pizza de pizza, barra de pizza e **rosca**. Os mais usados são a **pizza 2D** (primeira) e a **rosca** (última).
- **Exemplo da aula e resultado:** com dois vendedores e quatro meses selecionados, a pizza só mostra o **primeiro vendedor** com as fatias por mês (ignora o segundo). Com dois vendedores só em março, sai a comparação correta. Com três vendedores em maio + rótulos, a leitura é imediata. Com muitas linhas (todos os vendedores), fica visualmente ruim.
- **Pegadinhas e erros que ele aponta:**
  - Pizza só lê **uma série**: selecionar vários meses faz o Excel pegar só a primeira linha.
  - Muitos itens deixam a pizza ilegível. Use para comparações curtas e resumidas.
- **No Google Sheets:** **Gráfico de pizza** com opção "Furo da rosca" (rosca) e pizza 3D em Personalizar > Estilo do gráfico; rótulos em Personalizar > Pizza > "Rótulo da fatia" (valor, porcentagem) (não citado no curso). Também lê uma série por vez.

### #F168 — Gráfico de linha (2 min)
- **O que ensina:** o gráfico de linha mostra **evolução no tempo** e compara a tendência de vários itens.
- **Passo a passo:** selecione cabeçalho + três vendedores (março a junho) > **Inserir > Gráfico de Linha** > primeira opção (Linha). Em **Alterar Tipo de Gráfico**: linha empilhada, linha 100% empilhada, **linha com marcadores** (bolinha em cada ponto mês x valor), empilhada com marcadores, 100% empilhada com marcadores e linha 3D. Estilos e Adicionar Elemento de Gráfico funcionam igual.
- **Exemplo da aula e resultado:** uma linha por vendedor. Ex.: Vendedor B sobe de 25 para 57 de março para abril, cai em maio e sobe em junho; dá para ver quem cresceu mais e quem ficou abaixo dos outros.
- **Pegadinhas e erros que ele aponta:** os marcadores ajudam a localizar o valor exato de cada mês. Muitas opções de elementos "não se usam muito", servem para conhecer a ferramenta (o módulo de formatação vem depois).
- **No Google Sheets:** **Gráfico de linhas** (também suave e empilhado); marcadores em Personalizar > Série > "Tamanho do ponto" (não citado no curso).

## Ideias-chave do módulo

- **Coluna** para comparar valores entre categorias ou meses; **empilhada** para ver composição do total; **100% empilhada** para proporção. **Barra** é a mesma coisa deitada, boa quando os nomes das categorias são longos ou são muitos itens.
- **Pizza/rosca** só com **uma série e poucos itens** (até ~3 fatias), sempre com rótulos de dados. **Linha** para evolução no tempo e tendência entre vários itens.
- Nunca coloque linha ou coluna de **Total** dentro do intervalo do gráfico: distorce a análise. Total vai num gráfico próprio.
- Ligue o título a uma célula (`=` na barra de fórmulas com o título selecionado): o gráfico acompanha a planilha.
- Prefira 2D; selecione sempre com cabeçalho; use Alternar Linha/Coluna em vez de refazer o gráfico.
- Apagar: clique na área do gráfico (não na de plotagem). Mover Gráfico não se desfaz com Ctrl+Z.
