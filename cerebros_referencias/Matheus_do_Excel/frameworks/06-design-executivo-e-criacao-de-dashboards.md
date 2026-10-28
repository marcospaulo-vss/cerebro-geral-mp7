---
tipo: framework
especialista: Matheus do Excel
curso: Excel Inovador Express
modulos: "25"
atualizado: 2026-10-28
---

# Framework 06: dashboard de uma tela

Volta para o [[cerebros_referencias/Matheus_do_Excel/PERFIL_E_FRAMEWORKS|dossiê]]. A receita completa em 22 passos, com tamanhos, cores e cada aula, está na nota do [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-25-dashboards|módulo 25]]; aqui fica a versão para consulta.

## A receita em 10 passos
1. **Pergunte antes** a quem vai usar quais análises o painel precisa ter.
2. **Base estruturada** (cresce para baixo), formatada como tabela e nomeada `base_dados`. Coluna auxiliar de mês: `=TEXTO([@[Data de entrada]];"mmm")`.
3. **Quatro abas:** Menu, Dashboard, Tabela Principal, Tabela Dinâmica.
4. **Uma dinâmica, duplicada** para cada análise (vendedores, produtos, mês), classificada do maior para o menor. Top 3 numa mini-tabela `=B5`.
5. **Layout:** sem linhas de grade e títulos; fundo escuro do tamanho de **uma tela** em 100%; blocos mais escuros com 45–50% de transparência, sem contorno, espaçamento igual.
6. **Gráficos montados na aba da dinâmica,** limpos (sem botões de campo, grade, eixo, legenda redundante), recortados para o Dashboard, sem fundo e contorno, texto branco em negrito, rótulos de dados.
7. **Segmentação e linha do tempo** ligadas às 3 dinâmicas por Conexões de Relatório.
8. **Meta interativa:** botão de rotação ligado a uma célula, série Meta `=$E$9` em linha vermelha tracejada, caixa de texto com `=célula`.
9. **Números curtos:** formato `R$ 00. "mil"`; aplicado no rótulo do gráfico para não se perder ao atualizar.
10. **Navegação e fechamento:** ícone + texto agrupados com Link > Colocar neste documento; nenhum botão para a aba da dinâmica; macro "Atualizar" num botão de outra cor; salvar `.xlsm` e ocultar as guias.

## Princípios
- Uma tela só, uma paleta só (Layout da Página > Cores), destaque só no que importa (meta).
- Proteja o motor: abas de cálculo ocultas e sem botão.
- Mostre o que o dono pediu, não tudo que dá para mostrar.

## No Google Sheets
- Dinâmica atualiza sozinha (sem macro); controle de filtros já vale para tudo do mesmo intervalo.
- Sem linha do tempo, botão de rotação, transparência de formas e caixa de texto com fórmula: monte o layout pintando células, número em célula formatada ou gráfico Scorecard, links em células.
- Ver [[cerebros_referencias/Matheus_do_Excel/EXCEL_X_SHEETS|Excel x Sheets]].

## Nos meus projetos
- Aba PAINEL do evento (Sheets): IMPORTDATA como base, dinâmica por etapa e canal, linha de enviados/entregues por disparo, scorecard de custo contra o teto (só ATMs).
