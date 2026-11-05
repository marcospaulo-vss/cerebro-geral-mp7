---
tipo: moc
cerebro: matheus-do-excel
atualizado: 2026-11-05
---

# Mapa mental: Matheus do Excel (Excel Inovador Express)

Voltar: [[cerebros_referencias/mapa-por-area]] · Dossiê: [[cerebros_referencias/Matheus_do_Excel/PERFIL_E_FRAMEWORKS]] · Curso: [[cursos/excel-inovador-express-matheus-do-excel/CURSO]]

> **Em uma frase:** base bem montada (cresce para baixo, vira tabela, validada) → fórmulas que não quebram ao arrastar → análise sem fórmula (dinâmica, gráfico, cor por regra) → macro gravada e dashboard de uma tela.

```mermaid
mindmap
  root((Matheus do Excel))
    Base
      Formatar antes de digitar
      Centralizar seleção, não mesclar
      Formatar como Tabela + nome
      Validação de dados, estilo Parar
      CPF e celular com formato personalizado
      Remover duplicadas, Texto para colunas
      Colar Especial: valores, vínculo, transpor
    Velocidade
      Ctrl+seta, Ctrl+D, Caixa de Nome
      Alça com dois exemplos
      Ctrl+E Preenchimento Relâmpago
      Tecla Alt
    Fórmulas
      Referência e F4
      Porcentagem é decimal
      SE, E, OU
      CONT.SES, SOMASES, MÉDIASES
      PROCV, ÍNDICE+CORRESP, PROCX
      INDIRETO e DESLOC em listas
      Texto: ARRUMAR, PROCURAR, EXT.TEXTO, TEXTO
      365: ÚNICO, CLASSIFICAR, FILTRO
    Análise
      Tabela dinâmica de base nomeada
      Segmentação e linha do tempo
      Gráfico certo para cada pergunta
      Formatação condicional com meta em célula
    Proteção
      Bloqueadas + Proteger planilha
      Intervalos com senha
      Pasta de trabalho e senha de abertura
    Automação
      Macro gravada, relativa x absoluta
      .xlsm e botão em forma
    Dashboard
      4 abas: Menu, Dashboard, Tabela, Dinâmica
      Uma dinâmica duplicada
      Uma tela, fundo escuro, blocos translúcidos
      Meta interativa e caixa de texto ligada
      Botões de navegação e macro Atualizar
```

## Por onde entrar

| Preciso de | Vá para |
|---|---|
| A fórmula para uma tarefa | [[cerebros_referencias/Matheus_do_Excel/CONSULTA_RAPIDA\|Consulta rápida]] |
| Saber se funciona no Google Sheets | [[cerebros_referencias/Matheus_do_Excel/EXCEL_X_SHEETS\|Excel x Sheets]] |
| As regras dele por tema | frameworks 01 a 06 no [[cerebros_referencias/Matheus_do_Excel/PERFIL_E_FRAMEWORKS\|dossiê]] |
| Aplicar nos eventos e na mensageria | [[cursos/excel-inovador-express-matheus-do-excel/notas/aplicacao-nos-projetos\|Aplicação nos projetos]] |
| O passo a passo de uma aula | a nota do módulo abaixo |

## Decisões
- **Se** vai montar uma planilha de controle ou base **então** use uma linha por registro, crescendo para baixo, sem mês em colunas; formate como Tabela e dê nome antes de qualquer fórmula, dinâmica ou gráfico · fonte: [[cerebros_referencias/Matheus_do_Excel/frameworks/02-limpeza-e-higienizacao-de-dados#Regras|Base que cresce]]
- **Se** outras pessoas preenchem status ou público **então** use validação com lista e estilo Parar; a regra só vale dali para frente, então rode Circular Dados Inválidos no que já existia · fonte: [[cerebros_referencias/Matheus_do_Excel/frameworks/02-limpeza-e-higienizacao-de-dados#Regras|Validação]]
- **Se** vai guardar CPF ou telefone **então** guarde só dígitos e mostre com formato personalizado; passe ARRUMAR antes de contar ou buscar · fonte: [[cerebros_referencias/Matheus_do_Excel/frameworks/02-limpeza-e-higienizacao-de-dados#Regras|Dígitos e limpeza]]
- **Se** o título precisa ocupar várias colunas **então** não mescle; use Centralizar seleção e formate as colunas antes de colar dados · fonte: [[cerebros_referencias/Matheus_do_Excel/frameworks/01-mentalidade-de-automacao-e-atalhos#Regras|Sem mesclar]]
- **Se** a fórmula depende de preço, teto ou meta **então** ponha o valor numa célula travada com F4 ou com nome, nunca digitado na fórmula · fonte: [[cerebros_referencias/Matheus_do_Excel/frameworks/03-arquitetura-de-formulas-e-funcoes-logicas#Regras|Número em célula]]
- **Se** precisa somar ou contar por canal e status **então** use a família condicional: no SOMASES o intervalo a somar vem primeiro, no SOMASE vem por último; critério com operador entre aspas · fonte: [[cerebros_referencias/Matheus_do_Excel/frameworks/03-arquitetura-de-formulas-e-funcoes-logicas#Regras|Família condicional]]
- **Se** vai trazer dado de outra aba **então** busque por chave única, com PROCV exato ou PROCX, e intervalos no mesmo formato; fora disso volta a linha errada sem erro · fonte: [[cerebros_referencias/Matheus_do_Excel/frameworks/03-arquitetura-de-formulas-e-funcoes-logicas#Regras|Busca por chave]]
- **Se** quer esconder #N/D na célula **então** use SEERRO por último, depois de conferir a conta, para não esconder erro real · fonte: [[cerebros_referencias/Matheus_do_Excel/frameworks/03-arquitetura-de-formulas-e-funcoes-logicas#Regras|SEERRO por último]]
- **Se** precisa resumir a base **então** crie dinâmica de base nomeada em aba separada: Linhas e Colunas são o porquê, Valores o quanto, Filtros de quem · fonte: [[cerebros_referencias/Matheus_do_Excel/frameworks/04-modelagem-com-tabelas-dinamicas#Tabela dinâmica|Dinâmica]]
- **Se** vai escolher um gráfico **então** coluna compara, barra serve a nomes longos, linha mostra evolução e pizza fica em até 3 fatias; nunca inclua a linha de Total · fonte: [[cerebros_referencias/Matheus_do_Excel/frameworks/04-modelagem-com-tabelas-dinamicas#Gráficos|Gráficos]]
- **Se** quer pintar célula por regra **então** ponha a meta numa célula, use fórmula com $ na coluna, faixas contínuas e revise em Gerenciar Regras · fonte: [[cerebros_referencias/Matheus_do_Excel/frameworks/04-modelagem-com-tabelas-dinamicas#Formatação condicional|Cor por regra]]
- **Se** vai montar um dashboard **então** pergunte antes o que o painel precisa ter e use uma dinâmica duplicada por análise; o resto da receita está no framework · fonte: [[cerebros_referencias/Matheus_do_Excel/frameworks/06-design-executivo-e-criacao-de-dashboards#A receita em 10 passos|Receita do painel]]
- **Se** o painel está ficando cheio **então** uma tela só, uma paleta só, destaque só na meta, abas de cálculo ocultas e só o que o dono pediu · fonte: [[cerebros_referencias/Matheus_do_Excel/frameworks/06-design-executivo-e-criacao-de-dashboards#Princípios|Princípios do painel]]
- **Se** o painel é no Google Sheets **então** monte o layout pintando células, com número em célula formatada ou Scorecard e links em células; a dinâmica atualiza sozinha, sem macro · fonte: [[cerebros_referencias/Matheus_do_Excel/frameworks/06-design-executivo-e-criacao-de-dashboards#No Google Sheets|Painel no Sheets]]
- **Se** é a aba PAINEL de um evento **então** use IMPORTDATA como base, dinâmica por etapa e canal, enviados e entregues por disparo e custo contra o teto só nos ATMs; é aplicação do Marcos, não do curso · fonte: [[cerebros_referencias/Matheus_do_Excel/frameworks/06-design-executivo-e-criacao-de-dashboards#Nos meus projetos|Aplicação do Marcos]]

## Ligações com outros cérebros
- Luiz Eduardo (Promovaweb): sem RabbitMQ e Redis, a fila dele vira aba de planilha com status; essa aba segue a base do Matheus, uma linha por registro e status validado · [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/07-metodo-integrado-n8n-whatsapp|Promovaweb 07 Método integrado]] x [[cerebros_referencias/Matheus_do_Excel/frameworks/02-limpeza-e-higienizacao-de-dados|Matheus 02 Base limpa]]
- Bruno Bracaioli, disparo: a checagem do Bruno pede conferir DDI e formato da lista e registrar enviados, entregues, falhas e custo; Matheus dá a limpeza e a soma por critério · [[cerebros_referencias/Bruno_Bracaioli/frameworks/10-mensageria-meta-e-whatsapp|Bruno 10 Mensageria]] x [[cerebros_referencias/Matheus_do_Excel/frameworks/03-arquitetura-de-formulas-e-funcoes-logicas|Matheus 03 Fórmulas]]
- Bruno Bracaioli, automação: macro gravada resolve rotina manual dentro da planilha; o que se repete fora dela vira skill, MCP ou hook pela regra do Bruno · [[cerebros_referencias/Matheus_do_Excel/frameworks/05-automacao-com-macros-e-rotinas|Matheus 05 Macro]] x [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes|Bruno 03 Skills]]
- Érico Rocha: o Launch Drive pede planilha-cronograma de disparos (fase, data, lista, enviados, cliques) e nomes iguais em tudo; Matheus ensina a montar e analisar essa base · [[cerebros_referencias/Erico_Rocha/frameworks/10-depoimentos-debriefing-onboarding-e-gestao|Érico 10 Launch Drive]] x [[cerebros_referencias/Matheus_do_Excel/frameworks/04-modelagem-com-tabelas-dinamicas|Matheus 04 Dinâmica]]

## Notas por módulo (substituem os vídeos)

| Módulo | Aulas | O que tem | Nota |
|---|---|---|---|
| 01 Comece por aqui | F001–F004 | recados, plataforma, certificado | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-01-comece-por-aqui\|M01]] |
| 03 Primeiros passos | F005–F028 | interface, alinhamento, mesclar x centralizar seleção, pincel, formatos, planilhas, autossalvar | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-03-primeiros-passos\|M03]] |
| 04 Colar Especial | F029–F031 | as 14 opções de colar | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-04-colar-especial\|M04]] |
| 05 Limpar dados | F032–F033 | borracha por camada | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-05-limpar-dados\|M05]] |
| 06 Preenchimento automático | F034–F039 | alça, listas personalizadas, Ctrl+E | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-06-preenchimento-automatico\|M06]] |
| 07 Construção do projeto | F040–F044 | cadastro de funcionários, Ctrl+1, bordas, proteção básica | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-07-construcao-do-projeto\|M07]] |
| 08 Filtrar e classificar | F045–F050 | AutoFiltro por número, texto, cor | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-08-filtrar-e-classificar\|M08]] |
| 09 Classificação e Filtro Avançado | F051–F052 | níveis, critérios E/OU | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-09-classificacao-e-filtro-avancado\|M09]] |
| 10 Recursos importantes | F053–F061 | ocultar, congelar, validação, circular inválidos, texto para colunas, duplicadas | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-10-recursos-importantes\|M10]] |
| 11 Proteger | F062–F067 | planilha, intervalos, pasta, senha de abertura | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-11-proteger\|M11]] |
| 12 Tecla Alt | F068–F069 | dicas de tecla | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-12-tecla-alt\|M12]] |
| 13 Formatar como Tabela | F070–F081 | tabela, totais, validação na tabela, CPF e celular | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-13-formatar-como-tabela\|M13]] |
| 14 Introdução a fórmulas | F082–F091 | fórmula x função, ordem, $ e F4, %, nomes, ALEATÓRIO | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-14-introducao-a-formulas\|M14]] |
| 15 Matemáticas | F092–F099 | SOMA a MENOR | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-15-funcoes-matematicas\|M15]] |
| 16 Lógica | F100–F105 | SE, E, OU | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-16-funcoes-de-logica\|M16]] |
| 17 Biblioteca (1) | F106–F121 | contagem, 3D, TRANSPOR, SEERRO, ORDEM, ARRED, SOMASE/SES | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-17-biblioteca-de-funcoes-parte-1\|M17-1]] |
| 17 Biblioteca (2) | F122–F134 | PROCV, PROCH, ÍNDICE, CORRESP, INDIRETO, DESLOC | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-17-biblioteca-de-funcoes-parte-2\|M17-2]] |
| 18 Texto | F135–F146 | ARRUMAR a SUBSTITUIR | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-18-funcoes-de-texto\|M18]] |
| 19 Office 365 | F147–F156 | ÚNICO, CLASSIFICAR, FILTRO, PROCX | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-19-funcoes-office-365\|M19]] |
| 20 Formatação condicional | F157–F164 | realce, barras, escalas, ícones, fórmula | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-20-formatacao-condicional\|M20]] |
| 21 Gráficos | F165–F168 | coluna, barra, pizza, linha | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-21-graficos\|M21]] |
| 22 Tabela dinâmica | F169–F173 | montar, analisar, segmentação, linha do tempo | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-22-tabela-dinamica\|M22]] |
| 23 Gráfico dinâmico | F174 | gráfico ligado à dinâmica | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-23-grafico-dinamico\|M23]] |
| 24 Macros | F175–F179 | gravar, relativa x absoluta, cadastro, botão | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-24-macros\|M24]] |
| 25 Dashboards | F180–F196 | projeto completo de painel | [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-25-dashboards\|M25]] |
