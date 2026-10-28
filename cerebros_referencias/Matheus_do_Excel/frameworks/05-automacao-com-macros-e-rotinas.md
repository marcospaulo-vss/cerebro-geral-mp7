---
tipo: framework
especialista: Matheus do Excel
curso: Excel Inovador Express
modulos: "24, 25 (F196)"
atualizado: 2026-10-28
---

# Framework 05: macro gravada e botão

Volta para o [[cerebros_referencias/Matheus_do_Excel/PERFIL_E_FRAMEWORKS|dossiê]]. Detalhe no módulo [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-24-macros|24]] e na última aula do [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-25-dashboards|25]].

## A ideia
Macro é uma gravação: você faz os passos uma vez e o Excel escreve o código (VBA). O curso não ensina a programar, só a gravar.

## Regras
1. **Habilite a guia Desenvolvedor** (Arquivo > Opções > Personalizar Faixa) e salve como **`.xlsm`**, senão a macro some.
2. **Grave pelo teclado** (`Ctrl+setas`, `Shift+setas`): clique de mouse em célula fixa vira endereço fixo.
3. **Absoluta** (padrão) repete nas mesmas células. **Relativa** anda a partir da célula ativa e é obrigatória para "colar no fim da lista" (cadastro automático). Ligou relativa, desligue depois.
4. **Macro não tem `Ctrl+Z`.** Salve uma cópia antes de testar.
5. **Nome sem espaço e sem começar com número;** atalho com Ctrl+Shift+letra para não sobrescrever os do Excel.
6. **Botão:** forma > clique direito > Atribuir Macro, longe das células que a macro copia. Ação diferente, cor diferente.
7. **Só Habilite Conteúdo** em arquivo de origem conhecida.
8. **Macro "Atualizar"** num dashboard: Dados > Atualizar Tudo e volta para o painel.

## No Google Sheets
- Extensões > Macros > Gravar macro gera Apps Script (relativa ou absoluta na hora de gravar); botão = desenho > Atribuir script. VBA de `.xlsm` não roda.
- Para os meus projetos, o equivalente já é a ponte local (`automacao/planilha-local/planilha.py`) e o n8n; macro gravada só para rotina manual de quem usa a planilha.
