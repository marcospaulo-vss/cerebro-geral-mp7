---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "23 - [Bônus] Modelo de gráfico avançado"
aulas: "#F174"
atualizado: 2026-10-28
---
# Módulo 23 — [Bônus] Gráfico dinâmico e segmentação de dados

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

Criar um gráfico dinâmico a partir de uma tabela dinâmica, entender de qual base ela realmente lê (e corrigir com Alterar Fonte de Dados), limpar o visual do gráfico e combiná-lo com segmentação de dados para apresentar em reunião.

## Aulas

### #F174 — Inserindo gráfico dinâmico e segmentação de dados através da tabela dinâmica (12 min)
- **O que ensina:** gráfico dinâmico (segue a montagem da dinâmica), atualização de dados, a armadilha da planilha duplicada que continua lendo a base antiga, como trocar a fonte, como esconder os botões de campo e formatar rótulos, e segmentação na dinâmica controlando o gráfico.
- **Passo a passo:**
  1. Base de vendas (produto, mês, quantidade/valor) formatada como tabela e uma dinâmica pronta (ex.: Nome do Produto e Meses em Linhas, soma em Valores).
  2. **Criar o gráfico dinâmico:** clique dentro da dinâmica e tecle **Alt+F1** (cria o gráfico padrão na hora). Pelo menu: Analisar > Gráfico Dinâmico (não mostrado na aula, mas é o caminho usual).
  3. Mexer na dinâmica (lista de campos: Analisar > Mostrar > Lista de Campos) muda o gráfico junto.
  4. **Atualizar depois de mudar a base:** botão direito dentro da dinâmica **ou** no gráfico > **Atualizar**. Tanto faz, os dois atualizam.
  5. **Conferir a fonte:** clique na dinâmica > **Analisar > Alterar Fonte de Dados**: mostra o nome da tabela e marca o intervalo tracejado (e pula para a planilha de origem).
  6. **Corrigir a fonte:** renomeie a tabela da base (Design > Nome da Tabela, ex.: `Base_Oficial`) > na dinâmica, Analisar > **Alterar Fonte de Dados** > digite `Base_Oficial` > OK. Agora a atualização reflete a base certa.
  7. **Limpar o gráfico:** botão direito num dos botões de campo cinza no gráfico > **Ocultar Todos os Botões de Campo no Gráfico** (ou Analisar > **Botões de Campo** > Ocultar Tudo). Apague legenda, linhas de grade e título se não precisar.
  8. **Rótulos:** "+" > Rótulos de Dados > setinha > **Base Interna** (ou Extremidade Interna). Sem o "+": clique na série > botão direito > **Adicionar Rótulos de Dados** > clique num rótulo > botão direito > **Formatar Rótulos de Dados** > painel lateral > Posição do Rótulo: Extremidade Interna/Base Interna. **Ctrl+N** deixa em negrito.
  9. **Detalhar na reunião:** com Meses abaixo de Produto em Linhas, os botões **+/−** da dinâmica expandem um produto (ex.: boné por janeiro, fevereiro, março) e o gráfico acompanha; recolhe um, expande outro.
  10. **Segmentação:** clique **na dinâmica** (não na base) > **Analisar > Inserir Segmentação de Dados** > Meses > OK. Clicar num mês filtra dinâmica e gráfico juntos. Mesma personalização de estilo do módulo 22.
  11. Trocar a visão: Meses acima de Nome do Produto em Linhas, ou só Produto em Linhas e a segmentação filtrando o mês.
- **Exemplo da aula e resultado:** gráfico de colunas de vendas por produto; com a segmentação, escolhe-se março e aparecem todos os produtos de março; abril só tinha tênis.
- **Pegadinhas e erros que ele aponta:**
  - **Duplicou a planilha? A dinâmica copiada continua lendo a base da planilha original.** Ele alterou a base nova, atualizou e nada mudou; até apagando a base nova a dinâmica ficava intacta. Confira em Alterar Fonte de Dados e aponte para o nome certo.
  - Mudou a base, **atualize** (botão direito > Atualizar); a dinâmica não recalcula sozinha.
  - Rótulo "sumido" pode ser fonte **branca** sobre fundo branco ou barra pequena demais para caber o número na Base Interna.
  - Botões de campo no gráfico "não são agradáveis": oculte para apresentar.
  - Segmentação vai **na dinâmica**, não na base, para controlar o gráfico.
- **No Google Sheets:** não existe "gráfico dinâmico" como objeto separado; o equivalente é **inserir um gráfico com o intervalo da tabela dinâmica** (ele acompanha a dinâmica quando ela muda de tamanho se o intervalo cobrir a área). A dinâmica do Sheets **atualiza sozinha** quando a base muda (sem botão Atualizar). Não há botões +/− de detalhar no gráfico. Filtro conjunto: **Controle de filtros** na página, que filtra a dinâmica e os gráficos da mesma página. Fonte da dinâmica: editor > clique no intervalo de dados para trocar (não citado no curso).

## Ideias-chave do módulo

- Gráfico dinâmico = gráfico que obedece à tabela dinâmica: mude campos, filtros ou expanda itens e o gráfico segue. **Alt+F1** com o cursor na dinâmica cria na hora.
- Sempre que a dinâmica "não atualiza", confira **Analisar > Alterar Fonte de Dados**: planilha duplicada mantém a fonte antiga. Base com **nome próprio** evita a confusão.
- Para apresentar: ocultar botões de campo, tirar legenda/linhas de grade desnecessárias, rótulos na base interna em negrito.
- Segmentação de dados **na dinâmica** vira o "controle remoto" do gráfico, bom para reunião ("quero ver só março").
