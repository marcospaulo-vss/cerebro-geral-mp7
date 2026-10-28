---
tipo: framework
especialista: Matheus do Excel
curso: Excel Inovador Express
modulos: "20, 21, 22, 23"
atualizado: 2026-10-28
---

# Framework 04: analisar sem fórmula (dinâmica, gráfico e cor por regra)

Volta para o [[cerebros_referencias/Matheus_do_Excel/PERFIL_E_FRAMEWORKS|dossiê]]. Detalhe nos módulos [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-20-formatacao-condicional|20]], [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-21-graficos|21]], [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-22-tabela-dinamica|22]] e [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-23-grafico-dinamico|23]].

## A ideia
Com a base certa, a tabela dinâmica responde "quanto, por quê e de quem" arrastando campos; o gráfico e a cor mostram a resposta sem ninguém ler número por número.

## Tabela dinâmica
1. **Base formatada como tabela, nomeada (`BaseDados`), sem linha nem coluna em branco.** Crie a dinâmica pelo nome, numa planilha separada.
2. **Linhas/Colunas = por quê; Valores = quanto; Filtros = de quem.** Texto em Valores conta, número soma.
3. **Configurações do Campo de Valor** troca Soma, Contagem, Média, % do Total Geral; formate pelo Formato do Número do campo.
4. **Recomendada é atalho, não verdade:** confira se o cálculo faz sentido.
5. **Segmentação de Dados** (categorias) e **Linha do Tempo** (datas) são os filtros de apresentação.
6. **No Excel a dinâmica não atualiza sozinha** (Analisar > Atualizar Tudo). Planilha duplicada mantém a fonte antiga: confira Alterar Fonte de Dados.
7. **Gráfico dinâmico:** `Alt+F1` com o cursor na dinâmica; esconda botões de campo para apresentar.

## Gráficos
- Coluna compara; barra é a mesma coisa deitada (nomes longos ou muitos itens); empilhada mostra composição; linha mostra evolução; pizza/rosca com uma série, até ~3 fatias e rótulos.
- **Nunca ponha a linha ou coluna de Total no gráfico.**
- Título ligado a célula: selecione o título, `=` na barra, clique na célula.

## Formatação condicional
- **Meta numa célula, nunca digitada na regra.** Regra por fórmula com `$` na coluna: `=$J2="ENVIADA"`.
- Faixas contínuas e sem buraco: `>=120`, `E(C4>=70;C4<120)`, `<70`.
- Cada clique cria uma regra nova: revise em Gerenciar Regras > Esta Planilha.
- Em barras e ícones, troque o Tipo para Número antes de digitar o valor. Não inclua o total no intervalo.

## Nos meus projetos
- Leads: dinâmica utm_source × dia (contagem). Mensageria: dinâmica etapa × canal com enviados e entregues. No Sheets ela atualiza sozinha com o IMPORTDATA.
