---
tipo: perfil
especialista: Matheus do Excel
curso: Excel Inovador Express
atualizado: 2026-10-28
---

# Matheus do Excel: dossiê

Tudo o que o curso Excel Inovador Express ensina, lido aula por aula (196 transcrições, 178 aulas diferentes) e organizado para consulta. **Não é preciso reassistir nem retranscrever**: cada nota de módulo traz passo a passo, fórmulas, pegadinhas e o equivalente no Google Sheets.

Mapa: [[cerebros_referencias/Matheus_do_Excel/MAPA_MENTAL|mapa mental e lista de notas]] · Curso: [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha]] · Área: [[cerebros_referencias/mapa-por-area]]

## Como usar

| Pergunta | Arquivo |
|---|---|
| "Como faço X no Excel ou no Sheets?" | [[cerebros_referencias/Matheus_do_Excel/CONSULTA_RAPIDA\|Consulta rápida]] |
| "Isso funciona no Google Sheets?" | [[cerebros_referencias/Matheus_do_Excel/EXCEL_X_SHEETS\|Excel x Sheets]] |
| "Como aplico nos eventos?" | [[cursos/excel-inovador-express-matheus-do-excel/notas/aplicacao-nos-projetos\|Aplicação nos projetos]] |
| "Qual o passo a passo da aula?" | nota do módulo, pelo [[cerebros_referencias/Matheus_do_Excel/MAPA_MENTAL\|mapa]] |

## Quem é e como ensina

Professor de Excel com público iniciante a intermediário. Ensina tudo no Excel em português (atalhos pt-BR, separador `;`), sempre com a mesma base fictícia que vai sendo reaproveitada: cadastro de funcionários (nome, estado, CPF, telefone, status, data de entrada, salário) e depois vendas por vendedor e categoria. Muito prático: monta, erra ao vivo e corrige. Promete "do zero ao avançado"; na prática, cobre bem o intermediário e para antes de Power Query, LET/LAMBDA, funções de data e VBA escrito à mão.

## A tese em 10 regras

1. **Base cresce para baixo.** Cabeçalho é a pergunta, linha é a resposta. Mês em colunas quebra tudo que vem depois.
2. **Base vira Tabela com nome** antes de qualquer fórmula, dinâmica ou gráfico.
3. **Quem preenche escolhe, não digita:** validação com lista e estilo Parar; formatos personalizados para CPF e telefone.
4. **Formate antes de digitar e não mescle;** centralize seleção.
5. **Nunca digite número dentro da fórmula.** Meta, taxa e comissão numa célula travada (`F4`) ou com nome.
6. **Busca por chave única,** e saiba qual busca usar: PROCV exato, PROCV de faixa, ÍNDICE+CORRESP, PROCX.
7. **Limpe antes de medir** (ARRUMAR) e corte pelo separador, não pela posição.
8. **Analise sem fórmula quando der:** dinâmica de base nomeada, segmentação, gráfico certo para cada pergunta, cor com meta em célula.
9. **Automatize o que se repete** com macro gravada (relativa para "colar no fim"), salva em `.xlsm`, num botão.
10. **Dashboard é uma tela,** com o que o dono pediu, uma paleta, motor oculto e navegação por botões.

## Frameworks

- [[cerebros_referencias/Matheus_do_Excel/frameworks/01-mentalidade-de-automacao-e-atalhos|01. Velocidade e base bem montada]] (módulos 03, 06, 07, 12)
- [[cerebros_referencias/Matheus_do_Excel/frameworks/02-limpeza-e-higienizacao-de-dados|02. Base limpa e padronizada]] (04, 05, 08, 09, 10, 13, 18)
- [[cerebros_referencias/Matheus_do_Excel/frameworks/03-arquitetura-de-formulas-e-funcoes-logicas|03. Fórmulas que não quebram]] (14 a 19)
- [[cerebros_referencias/Matheus_do_Excel/frameworks/04-modelagem-com-tabelas-dinamicas|04. Analisar sem fórmula]] (20 a 23)
- [[cerebros_referencias/Matheus_do_Excel/frameworks/05-automacao-com-macros-e-rotinas|05. Macro gravada e botão]] (24)
- [[cerebros_referencias/Matheus_do_Excel/frameworks/06-design-executivo-e-criacao-de-dashboards|06. Dashboard de uma tela]] (25)

## Cuidados com o material

- **Erros do professor corrigidos nas notas** (marcados): ordem crescente só vale no PROCV aproximado; PROCV com coluna negativa dá `#VALOR!`; PROCX também existe no Excel 2021 e na web, não só no 365; SUBSTITUIR sem o 4º argumento troca todas as ocorrências; faixas de formatação condicional com buraco (F157–F164); no Excel pt-BR `Ctrl+B` salva e `Ctrl+A` abre.
- **Trechos de transcrição incerta** estão marcados nas notas; algumas sequências de `Alt` dependem da versão.
- **Faltam as planilhas de apoio** (`#Doc001`): a pasta `materiais/` do curso está vazia.
- **Duvidoso:** "100 mil pessoas impactadas" (sem fonte).
- Nomes de pessoas dos exemplos foram trocados por "Funcionário A" etc.
