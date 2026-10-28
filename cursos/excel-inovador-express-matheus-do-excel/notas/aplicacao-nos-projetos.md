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
- O curso é 100% Excel. Nada de Google Sheets. A coluna "Sheets" abaixo é minha conferência.
- Não cobre: funções de data (HOJE, DIATRABALHO, DATADIF), Power Query, LET/LAMBDA, PROCX avançado (busca reversa, curinga). Fica para outra fonte.

## Catálogo: função, para que serve e se funciona no Sheets

Fórmulas em pt-BR usam `;` e vírgula decimal, nos dois programas. O Sheets também aceita o nome em inglês.

✅ igual · 🟡 existe com diferença · ❌ não existe no Sheets

### Fórmulas e funções

| Grupo | Funções (aulas) | Sheets |
|---|---|---|
| Base | Referência relativa, mista e absoluta `$A$1` (F085); porcentagem (F086); nomes de intervalo e gerenciador de nomes (F087–F088) | ✅ |
| Matemática | SOMA, MULT, MÉDIA, MÁXIMO, MÍNIMO, MAIOR, MENOR (F092–F099); ARRED, INT, TRUNCAR (F112–F113); ALEATÓRIO, ALEATÓRIOENTRE (F091) | ✅ |
| Lógica | SE, SE composto, E, OU e combinações (F100–F105); SEERRO (F110) | ✅ |
| Contagem e soma com critério | CONT.VALORES/CONT.NÚM (F106), CONT.SE, CONT.SES, SOMASE, SOMASES, MÉDIASE, MÉDIASES, SOMARPRODUTO (F114–F121); ORDEM (F111) | ✅ |
| Busca | PROCV exata e aproximada (F122–F125), PROCH (F126), CORRESP, ÍNDICE, ÍNDICE+CORRESP (F127–F129) | ✅ |
| Busca dinâmica | INDIRETO (F130–F132), DESLOC (F133), TRANSPOR (F109) | ✅ (INDIRETO em lista suspensa: 🟡, ver abaixo) |
| Entre abas | Cálculo em outra planilha (F107) | ✅ |
| | Referência 3D `=SOMA(Jan:Dez!B2)` (F108) | ❌ (somar aba por aba) |
| Texto | ARRUMAR, NÚM.CARACT, PROCURAR, LOCALIZAR, ESQUERDA, DIREITA, EXT.TEXTO, CONCATENAR, TEXTO, FORMULATEXTO, MUDAR, SUBSTITUIR (F135–F146) | ✅ |
| Office 365 (matriz dinâmica) | ÚNICO, CLASSIFICAR, FILTRO com 1 ou mais critérios, PROCX (F147–F156) | ✅ (no Sheets sempre foram dinâmicas; PROCX = XLOOKUP) |

### Recursos (sem fórmula)

| Recurso (aulas) | Sheets |
|---|---|
| Filtro, filtro por cor, classificar (F045–F051) | ✅ (também "visualizações de filtro", uma por pessoa) |
| Filtro avançado (F052) | 🟡 use FILTRO ou CONSULTA (QUERY) |
| Validação de dados, lista suspensa (F056–F057, F076–F079) | ✅ (chips coloridos por opção) |
| Lista suspensa dependente com INDIRETO (F131–F132, F134) | 🟡 a lista precisa vir de um intervalo; monta-se uma coluna auxiliar com FILTRO |
| Circular dados inválidos (F058) | ❌ (o Sheets marca com triângulo vermelho) |
| Texto para colunas (F060) | ✅ "Dividir texto em colunas" ou DIVIDIR |
| Remover duplicatas (F061) | ✅ "Limpeza de dados > Remover cópias" |
| Congelar painéis, ocultar linhas e colunas (F053–F055) | ✅ |
| Proteger planilha, intervalos editáveis, pasta de trabalho (F062–F066) | ✅ "Proteger páginas e intervalos" (por pessoa, não por senha) |
| Proteger o arquivo com senha (F067) | ❌ (controle é o compartilhamento) |
| Formatar como Tabela, totais (F070–F075) | ✅ "Converter em tabela" |
| Formato personalizado de CPF e celular (F080–F081) | ✅ "Formato de número personalizado" |
| Preenchimento automático, listas personalizadas, preenchimento relâmpago (F034–F039) | 🟡 preenchimento sim; listas personalizadas não; relâmpago vira "Preenchimento inteligente" |
| Colar especial (F029–F031) | 🟡 só valores, só formato, transposto; sem colar com operação |
| Atalhos com Alt (F068–F069) | 🟡 outros atalhos (Ctrl + / mostra a lista) |
| Formatação condicional: realce, primeiros e últimos, escala de cor, regra por fórmula (F157–F164) | ✅ |
| Barra de dados e conjunto de ícones (F160, F162) | ❌ (substituto: `SPARKLINE` em barra ou emoji via SE) |
| Gráficos de coluna, barra, pizza, rosca, linha (F165–F168) | ✅ |
| Tabela dinâmica, análises, recomendada (F169–F172) | ✅ e **atualiza sozinha** |
| Segmentação de dados (F173, F189) | ✅ "Controle de filtros" |
| Linha do tempo (F173) | ❌ (segmentação por data) |
| Gráfico dinâmico (F174) | 🟡 gráfico comum ligado à tabela dinâmica |
| Macro gravada, referência absoluta e relativa, botão (F175–F179) | 🟡 "Extensões > Macros > Gravar macro" gera Apps Script; botão = desenho com script atribuído |
| Dashboard: abas Menu, Dashboard, Base; formas, camadas, caixa de texto ligada a célula, hiperlink de navegação (F180–F195) | 🟡 dá para fazer, com menos acabamento visual (formas e camadas são limitadas) |
| Macro para atualizar a tabela dinâmica (F196) | não precisa no Sheets |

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
