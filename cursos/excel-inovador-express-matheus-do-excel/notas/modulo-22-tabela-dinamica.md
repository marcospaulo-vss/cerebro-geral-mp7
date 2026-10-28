---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "22 - Tabela Dinâmica"
aulas: "#F169 a #F173"
atualizado: 2026-10-28
---
# Módulo 22 — Tabela dinâmica

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

Preparar a base (formatada como tabela, sem linhas/colunas em branco), criar a tabela dinâmica numa planilha própria, montar análises arrastando campos para Filtros, Colunas, Linhas e Valores, trocar o cálculo do campo de valor e filtrar de forma visual com Segmentação de Dados e Linha do Tempo.

Base usada: a planilha de funcionários construída no curso (nome do funcionário, localização/estado, data de entrada, salário, status: demitido / trabalhando / em processo de contratação, telefone e CPF fictícios, cargo) com duas colunas novas: **Categoria de venda** (coluna K: serviços, financiamentos, aparelhos, imóveis) e **Valor de venda**.

## Aulas

### #F169 — Como organizar seus dados antes de construir uma tabela dinâmica (3 min)
- **O que ensina:** os três erros de base que quebram a tabela dinâmica.
- **Passo a passo:**
  1. **Formate como tabela:** Página Inicial > **Formatar como Tabela** > escolha um estilo. Não é obrigatório, mas ele recomenda sempre: linhas novas entram automaticamente no conjunto e a tabela dinâmica as enxerga ao atualizar, sem refazer o intervalo.
  2. **Sem linhas em branco** no meio da base.
  3. **Sem colunas em branco** separando informações: o Excel entende que são dois conjuntos diferentes.
  4. **Como saber se está formatado como tabela:** clique numa célula da base. Se aparecer a guia contextual **Design** (Ferramentas de Tabela), é tabela. A aparência listrada sozinha não prova.
- **Exemplo da aula e resultado:** base contínua, formatada como tabela, pronta para a dinâmica.
- **Pegadinhas e erros que ele aponta:** intervalo comum (não-tabela) não inclui as linhas novas; base "com cara de tabela" pode não ser tabela.
- **No Google Sheets:** a regra de base contínua vale igual. O equivalente de "Formatar como tabela" é **Formatar > Converter em tabela** (Tabelas do Sheets, recurso recente) ou referenciar colunas inteiras (ex.: `A:K`) na fonte da tabela dinâmica para pegar linhas novas (não citado no curso).

### #F170 — Construindo uma tabela dinâmica (7 min)
- **O que ensina:** as duas formas de inserir (pelo intervalo e pelo **nome da tabela**), onde criar, o painel **Campos da Tabela Dinâmica** e como trazê-lo de volta.
- **Passo a passo:**
  1. **Forma convencional:** clique dentro da base > **Inserir > Tabela Dinâmica** > "Selecionar uma tabela ou intervalo" já vem preenchido (ex.: `Tabela1`); se não for o que quer, clique na setinha e selecione. Há também "Usar uma fonte de dados externa". Em "Onde deseja que o relatório seja colocado", escolha **Nova Planilha** > OK.
  2. Abre a planilha nova com a área da dinâmica e, à direita, o painel **Campos da Tabela Dinâmica**: em cima a lista de campos (os mesmos cabeçalhos da base); embaixo os quatro quadrantes **Filtros, Colunas, Linhas, Valores**.
  3. O painel pode ser arrastado e solto flutuando (cursor de quatro setas). **Dois cliques no título do painel** devolvem ele para a direita.
  4. **Painel sumiu?** Clique dentro da tabela dinâmica. Se não voltar: clique dentro dela > guia **Analisar** (Ferramentas de Tabela Dinâmica) > grupo **Mostrar** > **Lista de Campos**. As guias Analisar/Design só aparecem com o cursor dentro da dinâmica.
  5. Renomeie a planilha (dois cliques na aba) para "Tabela Dinâmica".
  6. **Forma por nome (a que ele prefere):** na base, clique dentro da tabela > guia **Design** > campo **Nome da Tabela** > digite `BaseDados` > **Enter** (sem Enter não renomeia). Na planilha da dinâmica, clique numa célula (ex.: B2) > Inserir > Tabela Dinâmica > em "Tabela/Intervalo" digite **o nome** `BaseDados` > marque **Planilha Existente** > Local: B2 > OK.
  7. **Apagar uma tabela dinâmica:** selecionar uma coluna só e usar a borracha não deixa. Selecione **todas as colunas** que a dinâmica ocupa > Página Inicial > **Limpar (borracha) > Limpar Tudo**.
- **Exemplo da aula e resultado:** dinâmica vazia na planilha "Tabela Dinâmica", ligada à tabela `BaseDados`, pronta para montar análises.
- **Pegadinhas e erros que ele aponta:**
  - Sempre crie a dinâmica **em planilha separada** da base, para não misturar informação.
  - Nome de tabela **não aceita espaço** nem certos caracteres (dá erro e não renomeia). Ele usa a primeira letra de cada palavra maiúscula (`BaseDados`) ou underline.
- **No Google Sheets:** **Inserir > Tabela dinâmica** > intervalo de dados + "Nova página" ou "Página atual"; abre o **Editor da tabela dinâmica** com **Linhas, Colunas, Valores, Filtros** (mesmos quadrantes). Some quando você clica fora; volta clicando numa célula da dinâmica (aparece o botão "Editar"). Fonte por **nome de intervalo nomeado** (Dados > Intervalos nomeados) ou nome de Tabela funciona (não citado no curso).

### #F171 — Criando análises dentro da tabela dinâmica (9 min)
- **O que ensina:** o que cada quadrante faz, formatar números, filtrar, combinar campos, agrupamento automático de datas e montar contagem com texto.
- **Passo a passo:**
  1. Arraste um campo da lista para um quadrante:
     - **Filtros:** cria um filtro em cima da tabela (setinha para escolher um ou **Selecionar Vários Itens**).
     - **Colunas:** os itens viram colunas.
     - **Linhas:** os itens viram linhas.
     - **Valores:** número vira **Soma**; texto vira **Contagem** automaticamente (aparece "Contagem de Nome do Funcionário").
  2. **Funcionário x salário:** Nome do Funcionário em **Linhas** + Salário em **Valores**.
  3. **Formatar como moeda:** botão direito num valor > **Formato do Número** > **Moeda** > OK. Ele prefere esse caminho ao botão de moeda da Página Inicial, que "pode alterar só o layout" da seleção (o Formato do Número formata o campo inteiro).
  4. **Filtro por estado:** Localização em **Filtros** > setinha > escolha um estado (ou marque "Selecionar Vários Itens" e vários estados).
  5. Inverter: Nome em Colunas e Localização em Linhas gera outra visão.
  6. **Tirar um campo:** arraste-o para fora do quadrante ou desmarque a caixinha na lista. **Incluir:** arraste, ou marque a caixinha (o Excel escolhe o quadrante sozinho, nem sempre o que você quer).
  7. **Datas:** Data de Entrada em Linhas → o Excel **agrupa por mês** sozinho; o botão **+** abre os dias.
  8. **Contar status:** Status em **Colunas** e **Status também em Valores** (contagem). Só em Colunas aparecem os títulos sem números; precisa do mesmo campo em Valores para contar.
  9. Combine: Data em Linhas + Status em Colunas + Status em Valores + Localização em Filtros (ex.: só PR, PE, PI, RJ).
  10. Troca rápida: tire tudo e coloque só Salário em Valores = folha salarial total.
- **Exemplo da aula e resultado:** quantos foram demitidos, contratados e estão trabalhando por mês/dia de entrada (ex.: fevereiro com 2 demitidos, nos dias 19 e 29), filtrável por estado.
- **Pegadinhas e erros que ele aponta:** campo de texto em Valores conta, não soma; para ver quantidades de uma categoria, ponha o campo também em Valores; formate o campo de valor pelo Formato do Número.
- **No Google Sheets:** mesmos quadrantes. Texto em Valores vira **COUNTA**; formatar com Formatar > Número > Moeda na coluna da dinâmica. Datas **não agrupam sozinhas**: clique com o botão direito num item de data na dinâmica > **Criar grupo de datas de tabela dinâmica** > Mês/Ano-Mês (não citado no curso). Filtros: "Filtros > Adicionar" com filtro por valores ou condição.

### #F172 — Tabela dinâmica recomendada e mais opções (7 min)
- **O que ensina:** a Tabela Dinâmica Recomendada, **Configurações do Campo de Valor** (Resumir e Mostrar valores como), ordem dos campos e o menu do campo.
- **Passo a passo:**
  1. **Inserir > Tabelas Dinâmicas Recomendadas** > role a lista à esquerda e escolha > OK. Cria numa planilha nova já com campos posicionados (ex.: Status em Linhas + Soma de Salário em Valores).
  2. **Configurações do Campo de Valor:** clique na setinha do campo em Valores (ou no nome dele) > Configurações do Campo de Valor:
     - aba **Resumir valores por:** Soma, **Contagem**, **Média**, Máx., Mín. etc. O nome do campo muda junto (ex.: "Contagem de Salário").
     - aba **Mostrar valores como:** **% do Total Geral**, % do Total da Coluna, entre outros; "Sem Cálculo" volta ao normal.
  3. **Ordem em Linhas:** Status acima de Nome agrupa funcionários por status; Nome acima de Status inverte (cada funcionário com seu status). Ele prefere Status em cima.
  4. **Menu do campo** (setinha no campo dentro do quadrante): Mover para Cima/Baixo, Mover para Filtro do Relatório / Rótulos de Linha / Coluna / Valores, **Remover Campo**.
  5. Exemplo final: Nome em Linhas, **Status em Filtros** = Trabalhando → só quem trabalha, com a soma do salário.
- **Exemplo da aula e resultado:** soma de salário por status (custo dos demitidos, previsão de custo dos que estão em contratação, custo dos ativos); contagem: 12 demitidos, 12 em contratação, 23 trabalhando; depois % do total geral.
- **Pegadinhas e erros que ele aponta:**
  - Algumas recomendações **não fazem sentido**: uma delas somava **número de telefone** por categoria de venda. Confira antes de usar.
  - % do Total Geral sobre **Média** dá percentuais estranhos; use sobre **Soma**.
- **No Google Sheets:** a barra lateral do editor tem **Sugestões** (dinâmicas sugeridas) e o painel "Explorar" (não citado no curso). Em Valores: "Resumir por" (SUM, COUNT, AVERAGE, MAX...) e "Mostrar como" (Padrão, % da linha, % da coluna, **% do total geral**). A ordem dos campos em Linhas funciona igual (arraste).

### #F173 — Segmentação de dados e linha do tempo (11 min)
- **O que ensina:** filtros visuais em botões (**Segmentação de Dados**) na tabela comum e na dinâmica, como personalizar o estilo, e a **Linha do Tempo** (filtro por data, só na dinâmica).
- **Passo a passo:**
  1. **Na tabela comum:** clique na base > guia **Design** > **Inserir Segmentação de Dados** > marque o campo (ex.: Status) > OK. Clicar num botão filtra a base.
  2. **Ajustes:** arraste os cantos (com Shift mantém proporção). Guia **Opções** (da segmentação): grupo **Botões** → **Colunas** (ex.: 3 para os botões ficarem lado a lado), altura e largura dos botões; grupo **Tamanho** → altura e largura da caixa; galeria de **Estilos** (cores).
  3. **Estilo próprio:** botão direito num estilo da galeria > **Duplicar** > janela **Modificar Estilo de Segmentação de Dados** > escolha o elemento (ex.: "Segmentação de Dados Inteira", "Item Selecionado com Dados") > **Formatar** > abas Fonte, Borda, Preenchimento (ex.: preenchimento azul, borda vermelha, fonte negrito) > OK. O estilo novo aparece no começo da galeria ("Personalizado") e precisa ser **clicado** para aplicar. Botão direito nele: Modificar, Duplicar, Excluir. Também dá para "Definir como Padrão" e adicionar à barra de acesso rápido.
  4. **Na tabela dinâmica:** clique dentro dela > guia **Analisar** > **Inserir Segmentação de Dados** > campo (ex.: Localização). Mesmas personalizações.
  5. **Linha do Tempo:** dentro da dinâmica > **Analisar > Inserir Linha do Tempo** > o Excel lista só campos de data (ex.: Data de Entrada) > OK. Clique num mês ou arraste para selecionar um intervalo (ex.: março a setembro).
  6. **Opções da linha do tempo** (guia Opções): desligar **Cabeçalho**, **Rótulo de Seleção**, **Nível de Tempo**, **Barra de Rolagem**; trocar o nível entre **Anos, Trimestres, Meses, Dias** (no seletor no canto da linha do tempo).
  7. **Tirar o cabeçalho da segmentação:** não está na guia; botão direito na segmentação > **Configurações da Segmentação de Dados** > desmarque "Exibir cabeçalho".
  8. **Uso:** clique num botão para filtrar; **Ctrl+clique** para vários; **clique e arraste** sobre os botões para selecionar todos de novo.
- **Exemplo da aula e resultado:** dinâmica com Status em Linhas e **Soma de Valor de Venda**; com a linha do tempo em janeiro, os demitidos tinham R$ 17.295 em vendas e os ativos R$ 5.000; de março a setembro, os candidatos em contratação somavam R$ 15.263 (histórico de outras empresas), acima dos demitidos e abaixo dos ativos.
- **Pegadinhas e erros que ele aponta:**
  - Segmentação na tabela comum funciona, mas ele prefere **na dinâmica** (é a base dos dashboards).
  - A **Linha do Tempo não existe para a tabela comum**, só para dinâmica, e exige campo de data.
  - Estilo personalizado não se aplica sozinho: clique nele depois de criar.
  - Sem cabeçalho, quem não conhece Excel não descobre o Ctrl+clique para múltipla seleção.
- **No Google Sheets:** o equivalente é o **Controle de filtros** (Dados > Adicionar um controle de filtros / *slicer*): filtra uma coluna por valores ou condição, inclusive datas por intervalo, e afeta gráficos e dinâmicas da mesma página. **Não há Linha do Tempo** com botões de mês; o contorno é um controle de filtros na coluna de data com condição "Data está entre" ou agrupamento de datas na dinâmica. Estilo do controle é bem mais limitado (cores de fundo/texto) (não citado no curso).

## Ideias-chave do módulo

- Base antes de tudo: **formatada como tabela, nomeada** (`BaseDados`), sem linhas nem colunas em branco. Crie a dinâmica pelo **nome** da tabela, em **planilha separada**.
- Montar análise é arrastar: **Linhas/Colunas** dizem "por quê", **Valores** diz "quanto", **Filtros** diz "de quem". Texto em Valores conta; número soma.
- Troque o cálculo em **Configurações do Campo de Valor** (Soma, Contagem, Média, % do Total Geral) e formate pelo **Formato do Número** do campo.
- Dinâmica recomendada é atalho, não verdade: confira se o cálculo faz sentido (somar telefone não faz).
- Para apresentar, troque o filtro de setinha por **Segmentação de Dados** (categorias) e **Linha do Tempo** (datas). São a ponte para os dashboards.
- Painel de campos sumiu: **Analisar > Mostrar > Lista de Campos**.
