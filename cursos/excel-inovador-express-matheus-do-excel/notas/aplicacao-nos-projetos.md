---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
atualizado: 2026-10-28
---

# Excel Inovador: o que dá para usar, no Excel e no Google Sheets

Levantamento do curso cruzado com os meus projetos (mensageria dos eventos, painéis, leads, régua de revisão). Volta para a [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## O que o curso tem de fato

- 196 vídeos, mas 18 aulas aparecem duas vezes (versão com e sem acento, módulos 03 a 13). São **178 aulas diferentes**.
- O pacote de planilhas de apoio (`#Doc001`) **não está no Mac**: a pasta `materiais/` está vazia. As aulas dependem dessas planilhas para praticar.
- O curso é 100% Excel. Nada de Google Sheets; a comparação é conferência nossa.
- Não cobre: funções de data (HOJE, DIATRABALHO, DATADIF), Power Query, LET/LAMBDA, PROCX avançado (busca reversa, curinga). Fica para outra fonte.

## Catálogo de funções e o que muda no Sheets

Ficou no dossiê: [[cerebros_referencias/Matheus_do_Excel/CONSULTA_RAPIDA|consulta rápida]] (fórmula por tarefa) e [[cerebros_referencias/Matheus_do_Excel/EXCEL_X_SHEETS|Excel x Sheets]].

## Regras do Matheus que valem para tudo

1. **Base cresce para baixo, nunca para o lado** (F181): uma linha por registro, título = pergunta, célula = resposta. Mês em coluna à direita quebra tabela dinâmica e dashboard.
2. **Base vira tabela antes de qualquer fórmula** (F073, F134): a fórmula e a validação acompanham as linhas novas sozinhas.
3. **Dashboard em três abas**: Base (dados), Tabela (análises dinâmicas), Dashboard (só gráficos e números) (F182).
4. **Validação de dados no lugar de digitar**: evita "ENVIADA", "Enviada" e "enviado" na mesma coluna.

## Aplicação nos meus projetos

### Planilha de mensageria do evento (abas API, E-MAIL, GRUPO)

| Necessidade | Como resolver | Aulas |
|---|---|---|
| Status, Público e Canal sem erro de digitação | Lista suspensa: Status (ENVIADA, AGENDADA, CANCELADA, PENDENTE), Público (🟠 não inscrito / 🟢 inscrito) | F056, F076–F079 |
| Cor por status e por seção sem pintar à mão | Formatação condicional por fórmula: `=$J2="ENVIADA"` verde, `="AGENDADA"` amarelo | F157–F164 |
| Não apagar fórmula e resumo de novo (o caso das linhas 36–80 do PB em 27/10) | Proteger a linha 3 (resumo), os totais e a aba PAINEL; deixar editável só A–J das linhas de envio | F062–F064 |
| Nome padrão do disparo (`Lista · Etapa · Código · Peça`) montado sozinho | `=CONCATENAR(B2;" · ";C2;" · ";D2;" · ";E2)` ou `=B2&" · "&C2...`; com a tag do evento na frente | F143 |
| Totais por etapa e canal | `=CONT.SES(C:C;"Live";J:J;"ENVIADA")`, `=SOMASES(custo;canal;"API";status;"ENVIADA")` | F117–F121 |
| Cabeçalho sempre visível | Congelar linha 4 e coluna A | F054 |

### Aba PAINEL, custo e teto de API

| Necessidade | Como resolver | Aulas |
|---|---|---|
| Levar as métricas do IMPORTDATA (por bulkId) para a linha de cada disparo | `=SEERRO(PROCX(H2;PAINEL!A:A;PAINEL!D:D);"aguardando")` (ou ÍNDICE+CORRESP) | F110, F129, F156 |
| Custo por disparo | entregues × R$ 0,05 (ATM) ou × R$ 0,07 (PB), com o valor numa célula travada `$B$1` | F085–F086 |
| Gasto contra o teto do ATM (R$ 2.500 a R$ 3.000) | `=SOMA(custo)/$teto` em %, formatação condicional acima de 80%; no Sheets a barra vira `=SPARKLINE(x;{"charttype"\"bar";"max"\1})` | F086, F157, F160 |
| Orçamento em 3 versões | uma coluna por cenário, quantidade × preço com referência absoluta | F085 |
| Painel visual por evento | tabela dinâmica por etapa e canal + gráfico de linha (enviados, entregues, lidos) + controle de filtros por dia; no Sheets atualiza sozinho com o IMPORTDATA, sem macro | F169–F174, F180–F195 |

### Planilha de leads (só contagens, nada de dado de lead no repo)

| Necessidade | Como resolver | Aulas |
|---|---|---|
| Leads por origem e campanha | `=CONT.SES(utm_source;"infobip";utm_campaign;"...")` ou tabela dinâmica com utm_source × dia | F120, F170 |
| Leads únicos (sem contar o mesmo e-mail duas vezes) | `=CONT.VALORES(ÚNICO(C2:C))`; para limpar, Remover duplicatas | F061, F148 |
| **Tirar inscritos antes do disparo** (regra fixa) | `=SE(CONT.SE(Inscritos!D:D;D2)>0;"inscrito";"não inscrito")` e depois `FILTRO(...;coluna="não inscrito")` para gerar a lista; no Sheets, `IMPORTRANGE` puxa a base de inscritos de outra planilha | F117, F153–F155 |
| Telefone limpo para a Infobip | `SUBSTITUIR` para tirar espaço, traço e parênteses; `NÚM.CARACT=13` confere 55 + DDD + 9 dígitos; `ESQUERDA(...;4)` pega o DDD | F135–F136, F139–F140, F146 |
| Nome com espaço sobrando | `ARRUMAR` | F135 |
| Mostrar telefone e CPF formatados sem mudar o dado | Formato personalizado `(00) 00000-0000` e `000"."000"."000-00` | F080 |

### Régua de revisão no Drive (planilha mestra)

| Necessidade | Como resolver | Aulas |
|---|---|---|
| Status de revisão (rascunho, em revisão, aprovado, ajustar) | Lista suspensa + cor condicional | F056, F157 |
| Quantas peças aprovadas por fase e canal | `CONT.SES` ou tabela dinâmica | F120, F170 |
| Link de cada Google Doc e navegação entre abas | `=HIPERLINK(url;"abrir")`; no Sheets, link para aba é `#gid=` | F195 |
| Copy grande demais para o template | `=NÚM.CARACT(copy)` com cor acima de 1.024 caracteres (limite do corpo do template de WhatsApp) | F136 |

## Fora dos meus projetos, mas dá para fazer

- **Propostas e orçamentos** (`negocios/`): tabela de preços com PROCX, desconto por SE, total com SOMARPRODUTO.
- **Controle financeiro pessoal**: base mês a mês para baixo, tabela dinâmica por categoria, gráfico de rosca.
- **Agenda de conteúdo** (`conteudo/`): lista suspensa de status e canal, filtro por semana, cor por atraso.
- **Controle dos cursos** (`cursos/INDEX.md`): progresso por módulo com CONT.SES e barra condicional.
- **Cadastro com botão** (F178): no Excel, macro gravada; no Sheets, formulário do Google alimentando a aba.

## Excel ou Sheets: quando usar cada um

- **Sheets** para tudo que é dos eventos: já é onde estão as planilhas, a ponte local grava nele, o IMPORTDATA e o IMPORTRANGE atualizam sozinhos e a equipe edita junto.
- **Excel** só quando precisar de barra de dados, ícones, referência 3D, linha do tempo, senha no arquivo ou um dashboard com mais acabamento para apresentar. Macro do curso (VBA) não roda no Sheets; lá o equivalente é Apps Script.
