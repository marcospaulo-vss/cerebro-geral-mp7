---
tipo: framework
especialista: Matheus do Excel
curso: Excel Inovador Express
modulos: "14, 15, 16, 17, 18, 19"
atualizado: 2026-10-28
---

# Framework 03: fórmulas que não quebram quando arrastadas nem quando a base cresce

Volta para o [[cerebros_referencias/Matheus_do_Excel/PERFIL_E_FRAMEWORKS|dossiê]]. Fórmulas prontas na [[cerebros_referencias/Matheus_do_Excel/CONSULTA_RAPIDA|consulta rápida]]. Detalhe nos módulos [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-14-introducao-a-formulas|14]], [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-15-funcoes-matematicas|15]], [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-16-funcoes-de-logica|16]], [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-17-biblioteca-de-funcoes-parte-1|17 parte 1]], [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-17-biblioteca-de-funcoes-parte-2|17 parte 2]], [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-18-funcoes-de-texto|18]] e [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-19-funcoes-office-365|19]].

## A ideia
Fórmula é conta de calculadora; função é um pacote pronto. As duas apontam para células, nunca para número digitado, e são montadas pensando no que acontece ao arrastar.

## Regras
1. **Leia em voz alta:** `:` é "até", `;` é "e". No SE, o `;` é "então" e "senão".
2. **Nunca digite número dentro da fórmula.** Taxa, meta e comissão ficam numa célula, travada com `F4` (`$F$3`) ou com nome (Gerenciador de Nomes).
3. **Ordem de cálculo:** parênteses, potência, `* /`, `+ -`. Na dúvida, parênteses. Porcentagem é decimal: aumento `valor*(1+%)`, variação `novo/antigo-1`, participação `parte/total` com total travado.
4. **Família condicional:** no SOMASE/MÉDIASE o intervalo a calcular vem **por último**; no SOMASES/MÉDIASES vem **primeiro**. Critério com operador entre aspas (`">70"`), com célula `">"&J1`. Coluna inteira (`C:C`) dispensa trava.
5. **SE aninhado:** o 2º SE ocupa o "senão"; um `)` por SE. E = todas; OU = qualquer uma. Decida `>` ou `>=` antes.
6. **Busca por chave única.** PROCV exato com `0`; PROCV de faixa com `1` e 1ª coluna crescente (pega o último limite menor ou igual). Resposta à esquerda: ÍNDICE+CORRESP ou PROCX. Intervalos no mesmo formato, senão volta a pessoa errada sem erro.
7. **SEERRO por último**, depois de conferir a conta, para não esconder erro real.
8. **Formatar casas decimais não muda o número;** ARRED, INT e TRUNCAR mudam (INT e TRUNCAR divergem nos negativos).
9. **Funções dinâmicas (ÚNICO, CLASSIFICAR, FILTRO, PROCX):** aninhe de fora para dentro (`CLASSIFICAR(ÚNICO(...))`), no FILTRO `*` é E e `+` é OU, preencha o "se vazio", deixe a área de despejo livre. No Excel exigem 2021+/365; no Sheets existem em qualquer conta.
10. **Texto com número:** `TEXTO(valor;"dd/mm/aaaa")` ao concatenar data ou moeda.
11. **INDIRETO** transforma texto em referência (lista dependente); **DESLOC** + CONT.VALORES faz uma lista que cresce.

## Nos meus projetos
- PAINEL de mensageria: `SEERRO(PROCX(bulkId;PAINEL!A:A;PAINEL!D:D);"aguardando")` leva a métrica do IMPORTDATA para a linha do disparo.
- Custo e teto: preço por toque numa célula travada; `SOMASES` por canal e status.
- Nome padrão do disparo: `=tag&" · "&lista&" · "&etapa&" · "&código&" · "&peça`.
