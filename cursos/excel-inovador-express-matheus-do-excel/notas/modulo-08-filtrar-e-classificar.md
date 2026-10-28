---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "08 - Filtragem e Classificação de Dados"
aulas: "#F045 a #F050"
atualizado: 2026-10-28
---
# Módulo 08 — Filtrar e classificar dados

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

O AutoFiltro esconde as linhas que não atendem ao critério (por valor, número, texto, data ou cor), e os filtros de colunas diferentes se somam; já o classificar reordena as linhas, e cada nova classificação simples passa por cima da anterior.

Base usada nas aulas: um cadastro de funcionários com 21 linhas (cabeçalho na linha 2, título "Cadastro" na linha 1) e as colunas Nome do funcionário, Localização (estado), CPF, Telefone, Status (Trabalhando / Demitido / Em processo de contratação), Data de entrada e Salário base.

## Aulas

### #F045 — Filtrando de maneira simples (2,8 min)

- **O que ensina:** as três formas de ligar o filtro e como abrir a setinha do filtro sem usar o mouse.
- **Passo a passo:**
  1. Preparação: ele cria uma coluna "Funcionários" numerada. Digita 1 e 2, seleciona as duas células (Shift + Seta para baixo) e arrasta a alça de preenchimento (o quadradinho verde no canto, quando o cursor vira uma cruz preta) até o fim da tabela. Para copiar a formatação, usa **Página Inicial > Pincel de Formatação** e arrasta sobre as células de destino.
  2. Copia a coluna (Ctrl + Shift + Seta para baixo, Ctrl + C) e cola numa área separada (coluna L) para treinar sem bagunçar a base. *(Na fala aparece "Ctrl B" para colar; no Excel em pt-BR o Ctrl + B é Salvar. O certo é Ctrl + V. Transcrição incerta.)*
  3. Três formas de ligar o filtro:
     - **Página Inicial > Classificar e Filtrar > Filtro**
     - **Dados > Filtro**
     - **Ctrl + Shift + L** (a que ele recomenda; o mesmo atalho desliga)
  4. Com o filtro ligado, aparece uma setinha em cada cabeçalho. Para abri-la pelo teclado, deixe a célula ativa no cabeçalho (ex.: L3) e aperte **Alt + Seta para baixo**.
- **Fórmulas:** nenhuma.
- **Pegadinhas e erros que ele aponta:** quando você digita ao lado de uma linha formatada, o Excel estende a formatação sozinho (ele digitou o cabeçalho em I2 e a célula já veio rosa e em negrito). Isso é normal, não é erro.
- **No Google Sheets:** **Dados > Criar um filtro**, ou o ícone de funil na barra de ferramentas. A alça de preenchimento e o pincel de formatação funcionam igual. *(não citado no curso)*

### #F046 — Filtros de número (2,1 min)

- **O que ensina:** filtrar marcando valores na lista, limpar o filtro e usar condições numéricas.
- **Passo a passo:**
  1. Abra a setinha e desmarque **(Selecionar Tudo)** para limpar tudo. Marque só os valores que quer (ex.: 1, 3 e 4) e clique em **OK**.
  2. Como saber que há filtro ativo: os números das linhas ficam **azuis** e "pulam" (entre 4 e 6 a linha 5 some), e a setinha do cabeçalho vira um ícone de **funil**.
  3. Três formas de tirar o filtro:
     - pelo funil: **Limpar Filtro de "Funcionários"**;
     - pela faixa de opções: **Dados > Limpar** (ou Página Inicial > Classificar e Filtrar > Limpar);
     - abrindo a setinha e marcando **(Selecionar Tudo)** de novo.
  4. Filtro por condição: **setinha > Filtros de Número >** É Igual a / É Diferente de / É Maior do que / É Maior ou Igual a / É Menor do que / Está Entre / Primeiros 10 / Acima da Média… Abre a caixa **Personalizar AutoFiltro**. Exemplo da aula: **é maior ou igual a 7**, que traz do 7 em diante.
- **Fórmulas:** nenhuma.
- **Pegadinhas e erros que ele aponta:** o filtro não apaga nada, só **oculta** as linhas que não passam no critério. Os dados escondidos continuam lá.
- **No Google Sheets:** a setinha tem **Filtrar por valores** (marcar e desmarcar) e **Filtrar por condição** (maior que, menor que, entre, fórmula personalizada…). Não existe "Primeiros 10" nem "Acima da média" prontos; dá para fazer com uma fórmula personalizada, ex.: `=C2>=MÉDIA($C$2:$C$22)`. *(não citado no curso)*

### #F047 — Filtros de texto, e um filtro por planilha (2,5 min)

- **O que ensina:** o filtro de texto ("Começa com") e a limitação de um AutoFiltro por planilha.
- **Passo a passo:**
  1. Ele cola a coluna de nomes ao lado da coluna "Funcionários" (uma segunda mini-tabela).
  2. Tenta pôr filtro nas duas tabelas separadamente e não consegue. Ao ligar o filtro na segunda, o da primeira some (A2:I2 perde o filtro).
  3. **Solução da aula:** recorta a mini-tabela (Ctrl + Shift + Seta para a direita, Ctrl + Shift + Seta para baixo, **Ctrl + X**) e cola **uma linha acima** (Ctrl + V), de modo que os cabeçalhos das duas fiquem na **mesma linha (linha 2)**. Seleciona a linha de cabeçalho que cobre as duas tabelas e liga o filtro: aparece setinha em tudo, inclusive nas colunas vazias do meio (que ficam sem itens).
  4. **Filtros de Texto > Começa com… >** digite `J` **> OK**: ficam só os nomes iniciados por J. As outras opções seguem a lógica dos filtros de número (É igual a, Contém, Não contém, Termina com…).
- **Fórmulas:** nenhuma.
- **Pegadinhas e erros que ele aponta:**
  - "Ainda não existe a possibilidade de inserir filtros em dois intervalos diferentes" na mesma planilha.
  - Na caixa de filtro dá para usar curingas: `J*` (começa com J), `*silva*` (contém). *(não citado no curso)*
  - Atenção: com um filtro só cobrindo as duas tabelas, filtrar uma esconde a linha inteira, e a outra tabela também perde aquelas linhas. *(não citado no curso)*
  - Alternativa melhor: transformar cada bloco em **Tabela** (Ctrl + T). Cada Tabela tem o próprio filtro, e dá para ter várias na mesma planilha. *(não citado no curso)*
- **No Google Sheets:** um filtro "normal" por planilha também, mas existem as **Visualizações de filtro** (Dados > Visualizações de filtro), que permitem vários filtros salvos e não mudam o que os outros usuários veem. Filtro de texto: **Filtrar por condição > O texto começa com**. *(não citado no curso)*

### #F048 — Filtro por cor (1,8 min)

- **O que ensina:** filtrar pela cor de preenchimento e a diferença entre filtrar e classificar por cor.
- **Passo a passo:**
  1. Para a opção existir, as células precisam ter cor. Sem cor nenhuma, **Filtrar por Cor** aparece desabilitado.
  2. Ele pinta 3 nomes de verde, 3 de amarelo e 3 de marrom-avermelhado.
  3. **Setinha > Filtrar por Cor >** escolha a cor. Aparecem as cores usadas e também **Sem Preenchimento** (traz as células sem cor).
  4. **Setinha > Classificar por Cor >** escolha a cor: as linhas daquela cor **sobem para o topo**, sem esconder nada.
- **Fórmulas:** nenhuma.
- **Pegadinhas e erros que ele aponta:** **filtrar por cor mostra só aquela cor**, enquanto **classificar por cor só reordena**, puxando a cor escolhida para cima e mantendo as outras.
- **No Google Sheets:** existe **Filtrar por cor > Cor de preenchimento / Cor do texto** e **Classificar por cor**. *(não citado no curso)*

### #F049 — Combinando filtros no conjunto de dados (3,4 min)

- **O que ensina:** empilhar filtros em várias colunas e limpar um filtro só ou todos.
- **Passo a passo (exemplo da aula):**
  1. **Status:** Filtrar por Cor > azul (azul = "Trabalhando").
  2. **Localização:** Filtros de Texto > É igual a > `rio de janeiro`.
  3. **Salário base:** Filtros de Número > É Maior do que > `3000`. Resultado: só 2 pessoas (Funcionário A e Funcionário B), que moram no RJ, estão com status azul e ganham mais de R$ 3 mil.
  4. **Limpar:** **Dados > Limpar** tira todos os filtros de uma vez. No funil de uma coluna, **Limpar Filtro de "Salário base"** tira só aquele. Também dá para desmarcar a opção marcada dentro da própria setinha (ex.: desmarcar a cor).
  5. Segundo exemplo: **Nome** > Filtros de Texto > Começa com > `M`, e **Data de entrada** > **Filtros de Data > Depois de… >** `20/04/2020`.
- **Fórmulas:** nenhuma.
- **Pegadinhas e erros que ele aponta:**
  - O filtro de texto **não diferencia maiúsculas de minúsculas**: "rio de janeiro" acha "Rio de Janeiro".
  - Filtros em colunas diferentes funcionam como **E**: a linha precisa passar em todos.
  - Filtros de Data têm atalhos prontos (Amanhã, Hoje, Este mês, Trimestre, Ano passado…).
- **No Google Sheets:** igual. Os filtros por coluna somam (E). Filtro de data em **Filtrar por condição > A data é posterior a > data exata**. *(não citado no curso)*

### #F050 — Classificar e filtrar dados (3,9 min)

- **O que ensina:** a classificação simples (A→Z, Z→A) e a classificação por cor em sequência.
- **Passo a passo:**
  1. Não precisa ligar o filtro para classificar. Clique em **qualquer célula da coluna** que vai ordenar e use:
     - **Página Inicial > Classificar e Filtrar > Classificar de A a Z / de Z a A**, ou
     - **Dados > botões AZ↓ / ZA↓**.
     - Em números, A→Z vira "do menor para o maior". Em datas, "do mais antigo para o mais novo".
  2. Exemplo: em Salário base, A→Z ordena de R$ 1.253 até R$ 62 mil. A linha inteira acompanha.
  3. Depois, A→Z em Nome: a ordem anterior (por salário) **é perdida**, porque a nova classificação substitui a antiga.
  4. Com o filtro ligado (Ctrl + Shift + L), a setinha também tem **Classificar de A a Z / Z a A** e **Classificar por Cor**.
  5. **Classificação por cor em sequência:** ele pinta linhas de amarelo, laranja e azul. Classifica por amarelo (amarelo sobe), depois por azul (azul sobe acima do amarelo), depois por laranja (laranja vai ao topo). **A última cor classificada fica no topo e as anteriores mantêm a ordem relativa.** Classificar por "Sem preenchimento" põe as sem cor no topo, mantendo a sequência anterior abaixo.
  6. O botão **Classificar** (o grande, em Dados) abre a classificação avançada por níveis, assunto do Módulo 09.
- **Fórmulas:** nenhuma.
- **Pegadinhas e erros que ele aponta:**
  - Deixe a célula ativa **na coluna certa** antes de classificar.
  - Pelos botões simples "não dá para ter controle" de várias ordens ao mesmo tempo. Para isso use a classificação personalizada.
  - Selecionar **só uma coluna** e classificar desalinha os dados. Se o Excel perguntar, escolha **Expandir a seleção**. *(não citado no curso)*
- **No Google Sheets:** clique com o botão direito no cabeçalho da coluna e escolha **Classificar planilha de A a Z**, ou use **Dados > Classificar intervalo**. Classificar por cor fica na setinha do filtro. *(não citado no curso)*

## Atalhos do módulo

| Atalho | O que faz |
| ------ | --------- |
| Ctrl + Shift + L | Liga e desliga o filtro |
| Alt + Seta para baixo | Abre a setinha do filtro da célula de cabeçalho ativa |
| Ctrl + Shift + Setas | Seleciona até o fim do bloco de dados |
| Ctrl + X / Ctrl + V | Recortar / colar (usado para alinhar as duas tabelas na mesma linha) |
| Ctrl + Z | Desfaz filtro ou classificação |
| Ctrl + T | Transforma o intervalo em Tabela, cada uma com o próprio filtro *(não citado no curso)* |

## Ideias-chave do módulo

- Filtro esconde e não apaga: números de linha azuis e o ícone de funil avisam que tem filtro ativo. Limpe (Dados > Limpar) antes de concluir que "sumiu dado".
- Um AutoFiltro por planilha. Para filtrar dois blocos, alinhe os cabeçalhos na mesma linha ou, melhor, use Tabelas (Ctrl + T).
- Filtros em colunas diferentes somam como E. Para OU entre colunas, use o Filtro Avançado (Módulo 09).
- Filtrar por cor mostra só a cor. Classificar por cor puxa a cor para o topo, e a última classificada vence.
- A classificação simples substitui a anterior. Para ordenar por vários critérios, use Dados > Classificar com níveis.
