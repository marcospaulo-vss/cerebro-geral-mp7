---
tipo: consulta
especialista: Matheus do Excel
curso: Excel Inovador Express
atualizado: 2026-10-28
---

# Excel x Google Sheets: o que muda ao levar o curso para o Sheets

O curso é todo em Excel (pt-BR). Esta tabela é conferência nossa, não do curso. Os dois usam `;` e vírgula decimal em pt-BR, e o Sheets também aceita o nome da função em inglês.

Volta para o [[cerebros_referencias/Matheus_do_Excel/PERFIL_E_FRAMEWORKS|dossiê]] · [[cerebros_referencias/Matheus_do_Excel/CONSULTA_RAPIDA|consulta rápida]].

✅ igual · 🟡 existe com diferença · ❌ não existe no Sheets

## Funções

| Do curso | Sheets |
|---|---|
| SOMA, MÉDIA, MÁXIMO, MÍNIMO, MAIOR, MENOR, MULT, ARRED, INT, TRUNCAR, ALEATÓRIO | ✅ |
| SE, E, OU, SEERRO | ✅ |
| CONT.SE, CONT.SES, SOMASE, SOMASES, MÉDIASE, MÉDIASES, SOMARPRODUTO, ORDEM.EQ | ✅ |
| PROCV, PROCH, ÍNDICE, CORRESP, INDIRETO, DESLOC, TRANSPOR | ✅ (TRANSPOR despeja sozinho, sem Ctrl+Shift+Enter) |
| PROCX | ✅ (também XLOOKUP) |
| ÚNICO, CLASSIFICAR, FILTRO | ✅ em qualquer conta (no Excel, só 2021+/365). CLASSIFICAR usa VERDADEIRO/FALSO para a ordem; FILTRO não tem o argumento "se vazio": use SEERRO por fora |
| Funções de texto (ARRUMAR, NÚM.CARACT, PROCURAR, LOCALIZAR, ESQUERDA, DIREITA, EXT.TEXTO, CONCATENAR, TEXTO, FÓRMULATEXTO, MUDAR, SUBSTITUIR) | ✅ (confira os códigos de data do TEXTO no seu idioma) |
| Referência 3D `=SOMA('Jan:Dez'!B2)` e agrupar abas | ❌ some aba por aba |

**O Sheets tem e o curso não ensina:** `IMPORTDATA`, `IMPORTRANGE`, `QUERY`/`CONSULTA`, `SPLIT`, `SORTN`, `SPARKLINE`, `REGEXEXTRACT`/`REGEXREPLACE`, `ARRAYFORMULA`, intervalo aberto `B2:B` (cresce sozinho sem tabela).

## Recursos

| Do curso (módulo) | Sheets |
|---|---|
| Colar Especial (M04) | 🟡 só valores `Ctrl+Shift+V`, só formato `Ctrl+Alt+V`, transposto. Sem Colar Vínculo, sem Imagem Vinculada, sem colar com operação |
| Borracha Limpar (M05) | 🟡 `Ctrl+\` limpa formatação; o resto, pelo menu |
| Alça de preenchimento (M06) | ✅; pular fim de semana ou saltar mês: `DIATRABALHO`, `DATAM` |
| Listas personalizadas (M06) | ❌ |
| Preenchimento Relâmpago `Ctrl+E` (M06) | 🟡 Preenchimento inteligente `Ctrl+Shift+Y` (costuma gerar fórmula) |
| `Ctrl+1`, Centralizar seleção, Reduzir para caber, Barra de Acesso Rápido (M03, M07) | ❌ menu Formatar; `Alt+/` busca qualquer comando |
| Atalhos com `Alt` (M12) | 🟡 outros; `Ctrl+/` mostra a lista |
| Salvar e AutoRecuperação (M03) | não precisa: salva sozinho e tem Histórico de versões |
| Filtro, filtro por cor, classificar por níveis (M08, M09) | ✅ e mais: visualizações de filtro (uma por pessoa) |
| Filtro Avançado (M09) | ❌ use FILTER ou QUERY, que se atualizam sozinhos |
| Congelar painéis (M10) | ✅ e combina linhas e colunas à vontade |
| Validação de dados, lista suspensa (M10, M13) | ✅ com chips coloridos. Sem os tipos "comprimento do texto" e "hora": use fórmula personalizada. "Parar" = Rejeitar a entrada |
| Lista suspensa dependente com INDIRETO (M17) | 🟡 a fonte não aceita fórmula: monte uma área auxiliar com FILTER ou INDIRETO e aponte a lista para ela |
| Circular dados inválidos (M10) | ❌ o Sheets já marca com triângulo vermelho |
| Texto para colunas (M10) | 🟡 Dados > Dividir texto em colunas, ou `SPLIT` |
| Remover duplicadas (M10) | ✅ Dados > Limpeza de dados > Remover cópias, ou `UNIQUE` |
| Proteger planilha e intervalos (M07, M11) | 🟡 Dados > Proteger páginas e intervalos, **por pessoa (e-mail), não por senha** |
| Proteger pasta de trabalho, senha de abertura (M11) | ❌ quem abre é definido pelo compartilhamento |
| Formatar como Tabela (M13) | ✅ Formatar > Converter em tabela (`Ctrl+Alt+T`), com `Tabela[Coluna]` |
| Formato personalizado de CPF e celular (M13) | ✅ mesmos códigos |
| Formatação condicional por valor, fórmula, escala de cor (M20) | ✅; a regra vale para o intervalo inteiro sem pincel |
| Primeiros/últimos, acima da média, duplicados (M20) | 🟡 por fórmula personalizada (MAIOR, MÉDIA, CONT.SE) |
| Barra de dados e conjunto de ícones (M20) | ❌ `SPARKLINE` em barra, `REPT("█";n)` ou emoji via SE numa coluna ao lado |
| Gráficos de coluna, barra, pizza, rosca, linha (M21) | ✅ |
| Título do gráfico ligado a célula (M21) | ❌ |
| Tabela dinâmica (M22) | ✅ e **atualiza sozinha**; datas não agrupam sem pedir |
| Segmentação de dados (M22, M25) | ✅ Controle de filtros, já vale para tudo que usa o mesmo intervalo (sem "Conexões de Relatório") |
| Linha do tempo (M22) | ❌ controle de filtros por data |
| Gráfico dinâmico (M23) | 🟡 gráfico comum apontando para a dinâmica |
| Macros gravadas, referência relativa/absoluta (M24) | 🟡 Extensões > Macros > Gravar macro gera Apps Script; atalho `Ctrl+Alt+Shift+número`. VBA de `.xlsm` não roda |
| Botão com macro (M24) | 🟡 desenho > Atribuir script |
| Dashboard: formas, camadas, transparência, caixa de texto com `=célula`, botão de rotação, hiperlink em forma (M25) | 🟡 limitado: pinte células para o layout, use célula formatada ou gráfico Scorecard para o número, links em células (`#gid=`), validação no lugar do botão de rotação |
| Macro "Atualizar" do dashboard (M25) | não precisa |
| Formato "mil" `R$ 00. "mil"` (M25) | 🟡 `"R$ "0," mil"` (a vírgula divide por mil; teste no idioma da planilha) |

## Quando usar cada um

- **Sheets** para o que é dos eventos e da equipe: planilhas compartilhadas, IMPORTDATA/IMPORTRANGE, dinâmica que atualiza sozinha, ponte local de gravação.
- **Excel** quando precisar de barra de dados e ícones, referência 3D, linha do tempo, senha no arquivo, Filtro Avançado ou um dashboard com acabamento visual para apresentar.
