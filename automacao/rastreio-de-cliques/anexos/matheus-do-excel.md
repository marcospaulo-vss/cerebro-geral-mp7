---
tipo: mapa-de-curso-aplicado
curso: Excel Inovador Express (Matheus do Excel)
uso: planilha Google Sheets de métricas de mensageria (API Infobip, e-mail AC, grupos SendFlow, cliques Switchy)
atualizado: 2026-10-28
---

# Mapa: o que o curso do Matheus do Excel serve para a planilha de métricas de mensageria

O curso é todo em Excel. Para cada item, este mapa diz se funciona igual no Google Sheets e, quando não funciona, qual é o equivalente. As fórmulas estão em pt-BR (`;` e vírgula decimal), como aparecem na tela. Tudo marcado "(não é do curso)" é complemento nosso, não ensino do professor.

## 0. O que foi lido

Foram 226 arquivos abertos e lidos, todos sem falha:
- `CURSO.md`, `00_INDICE_EXCEL_INOVADOR.md`, `varredura.json` e `progresso.json`.
- As 26 notas de `notas/`: 25 de módulo mais `aplicacao-nos-projetos.md`.
- As **196 transcrições**, de #F001 a #F196, lidas inteiras. Quatro leitores paralelos dividiram as transcrições por faixa e conferiram cada uma contra as notas.

Sobre o acervo:
- Há 18 aulas que aparecem duas vezes, com e sem acento no título. Por exemplo F006/F007, F054/F055 e F071/F072. Em todos os pares o áudio e o conteúdo são os mesmos e só a transcrição automática muda. Não muda nada.
- O professor cita um vídeo externo do YouTube na F155. Não foi aberto, porque é link de terceiro.

O que não deu para ler:
- O pacote de planilhas de apoio `#Doc001` (`Excel_Inovador_Express_Matheus_do_Excel-001.zip.001`, 8,6 MB). A pasta `materiais/` está vazia e o arquivo não está em nenhum lugar do Mac.
- Por isso nenhuma planilha, PDF ou macro do curso foi aberta. Tudo aqui vem das transcrições e das notas.

Nada do curso foi executado: nenhum comando, macro ou link. O VBA também não aparece escrito nas aulas, só gravado.

## 1. Antes de tudo: o script escreve as fórmulas em inglês

A planilha é editada por Apps Script. Pelo que sei, o `Range.setFormula()` grava na sintaxe en-US: nome da função em inglês, `,` entre os argumentos e `.` no decimal. A interface em pt-BR mostra a fórmula traduzida. Não confirmei isso. Teste numa célula antes de gerar a planilha inteira (não é do curso).

| Na tela (pt-BR) | No script | Na tela (pt-BR) | No script |
|---|---|---|---|
| SOMASES / CONT.SES / CONT.SE | SUMIFS / COUNTIFS / COUNTIF | SEERRO | IFERROR |
| SOMARPRODUTO | SUMPRODUCT | PROCX / PROCV | XLOOKUP / VLOOKUP |
| ÚNICO / FILTRO / CLASSIFICAR | UNIQUE / FILTER / SORT | ÍNDICE / CORRESP | INDEX / MATCH |
| ORDEM.EQ / MAIOR | RANK.EQ / LARGE | SE / SES / E / OU | IF / IFS / AND / OR |
| ARRUMAR / MINÚSCULA / SUBSTITUIR | TRIM / LOWER / SUBSTITUTE | CONT.VALORES / TRANSPOR | COUNTA / TRANSPOSE |

Outras regras de quem escreve por script:
- Os `$` vão escritos na string da fórmula. O F4 do curso (#F085) não existe no script.
- O texto dentro de uma QUERY é sempre em inglês, nas duas sintaxes.
- Validação, formatação condicional, formato de número e intervalos nomeados também se criam por código, e as regras do curso valem igual:
  - `newDataValidation().requireValueInList()`
  - `setConditionalFormatRules()`
  - `setNumberFormat()`
  - `setNamedRange()`

## 2. Modelagem: base, cálculo e painel

As regras do professor que viram arquitetura:

| Regra do curso | Aula | Na planilha de mensageria |
|---|---|---|
| A base cresce para baixo, nunca para o lado. O cabeçalho é a pergunta e a linha é a resposta. Meses em colunas "dá errado" | F181 | Uma linha por evento de mensagem (pessoa × envio × status). Nada de colunas "dia1, dia2" ou "peça1, peça2" |
| A base é contínua, sem linha nem coluna em branco no meio. Uma coluna vazia faz o Excel ver dois conjuntos | F169, F134 | Não insira totais, separadores ou notas nas abas de dados |
| Uma aba para cada coisa: Menu, Dashboard, Tabela Principal, Tabela Dinâmica. O painel não tem nada à direita nem embaixo | F181, F182 | `raw_api`, `raw_email`, `raw_grupo`, `raw_cliques` (IMPORTDATA, ocultas) → `BASE` → `CONFIG` → `ENVIOS` e `PESSOAS` (cálculo, ocultas) → `PAINEL` (só KPIs e gráficos) → `MENU` |
| Busque sempre por chave única ("como um CPF"), nunca por nome. PROCV, CORRESP e PROCX param na 1ª ocorrência | F127, F129, F156 | Envio = `bulkId` (Infobip), id da campanha (AC), id da ação (SendFlow). Pessoa = telefone só com dígitos e o 55, ou e-mail minúsculo e sem espaço |
| Formatar como Tabela, para fórmulas, validação e dinâmicas acompanharem as linhas novas | F073, F134, F148, F169 | No Sheets, intervalo aberto (`A2:A`) ou coluna inteira. A saída do IMPORTDATA muda de tamanho sozinha |
| Valor fixo (taxa, meta, comissão) fica numa célula nomeada, nunca digitado dentro da fórmula | F083, F085, F087, F125 | Aba `CONFIG` com intervalos nomeados: `custo_api` (0,05), `custo_email`, `custo_grupo`, `pesos`, `faixas`, `meta_ctr`, `teto_custo` |
| "Não encha o arquivo de nomes", porque você esquece o que cada um faz | F088 | Só os nomes da `CONFIG` |
| Nunca misture uma coluna calculada (média, total) com os dados de origem num intervalo | F096, F165 | O total não entra no intervalo de SOMASES, MAIOR nem dos gráficos |
| Formate o mínimo na base: sem mesclar e sem enfeite. O visual fica no painel | F018, F061, F182 | As abas de dados e de cálculo só têm formato de número |
| "Se conseguir separar o máximo de informações em colunas, use como análise". A coluna auxiliar `Mês` sai da data com `TEXTO(...;"mmm")`. A tabela principal é "o seu norte" e a pivô é só uma extração dela | F183 | Colunas auxiliares na `BASE` ou na `ENVIOS`: `dia_regua`, `hora`, `tag` (sai do nome do template) e `slug` (sai do link). Cada uma vira um filtro ou um gráfico |
| Número alinhado à esquerda é texto, porque o padrão do número é a direita | F012, F023 | Diagnóstico rápido do CSV: se o decimal vier com ponto, o número entra como texto e some do SOMASES e do CONT.NÚM |

Layout da `BASE`, com colunas fixas e na mesma ordem nos três canais:

```
A data | B evento_tag | C canal | D peca | E envio_id | F pessoa_id | G status | H custo
```

`status` ∈ enviado, entregue, lido, clicou, respondeu. Duas formas de juntar os canais:
- O n8n já entrega um CSV só.
- Empilhar no Sheets (não é do curso): `={raw_api!A2:H;raw_email!A2:H;raw_grupo!A2:H}`.

Para o clique do Switchy chegar com `pessoa_id`, o link curto precisa levar a identificação da pessoa (parâmetro ou link por pessoa). Isso se define no n8n, não na planilha.

## 3. Funções, uma por linha

| Função | O que o curso ensina (detalhe que importa) | Aula | No Sheets | Aplicação no caso |
|---|---|---|---|---|
| SOMA, MÉDIA, MÁXIMO, MÍNIMO | `:` é "até" e `;` é "e". `#####` é coluna estreita, não erro | F092–F097 | Igual | Totais do painel. CTR do canal **nunca** é a MÉDIA dos CTRs: é a soma dos cliques sobre a soma dos entregues |
| MAIOR / MENOR | `MAIOR(matriz;k)` devolve o k-ésimo valor. k maior que a quantidade de valores dá erro | F098, F099 | Igual | Top 3 CTRs, pior CPC |
| CONT.NÚM, CONT.VALORES, CONTAR.VAZIO | Contam números, preenchidas e vazias | F106 | Igual. `""` conta como preenchida e também como vazia. Número que chega como texto não entra no CONT.NÚM | Linhas por aba e envios sem retorno de status |
| SE e SE aninhado | O 2º SE fica no lugar do "senão". A última faixa não precisa de teste. Um `)` por SE. Trave as células de critério com F4 | F100, F101 | Igual. SES é mais legível | Classificação frio/morno/quente |
| E / OU | E = todas as condições; OU = pelo menos uma. `>` e `>=` mudam o resultado na fronteira | F102–F105 | Igual, mas **não funcionam linha a linha dentro de ARRAYFORMULA**. Use `(c1)*(c2)` para E e `(c1)+(c2)>0` para OU | "Clicou em algum canal?", "engajou em 2 canais?" |
| SEERRO | Envolve a conta pronta sem reescrever. A SOMA volta a funcionar porque ignora o `"-"` | F110 | Igual | CTR e CPC com divisão por zero. Cuidado: o SEERRO também esconde `#N/D` de chave errada. No CTR prefira `SE(entregues=0;"";...)` |
| ORDEM.EQ | `0` = maior em 1º. No empate os dois dividem a posição e a seguinte é pulada (dois 10º, nenhum 11º) | F111 | Igual | Ranking de peças por CTR. Para desempatar: `+CONT.SE($H$2:H2;H2)-1` |
| ARRED | Diminuir casas decimais só muda a aparência; o ARRED muda o valor | F112 | Igual | Arredonde só o resultado final (custo, CPC), nunca antes de somar |
| SOMARPRODUTO | Multiplica linha a linha e soma. Armadilha: a coluna inteira pega a linha de total | F114 | Igual | Score ponderado (cliques × peso por canal), custo total (entregues × tarifa) |
| SOMASE / MÉDIASE / CONT.SE | O intervalo a calcular vem **por último**. Com intervalo fechado, trave início e fim; com `C:C` não precisa. O critério nunca se trava | F115–F117 | Igual | Cliques por canal; "clicou?" por pessoa |
| SOMASES / MÉDIASES / CONT.SES | O intervalo de soma vem **primeiro**. Os critérios vão em pares e funcionam como E | F118–F120 | Igual | É o motor da planilha: enviados, entregues e cliques por envio, por canal, por pessoa |
| Critério com operador | `">70"` entre aspas; sem aspas dá erro. Escolha `>` ou `>=` de propósito | F121 | Igual. Com célula: `">="&$B$1` (não é da aula) | Cliques a partir de uma data, pessoas com score ≥ X |
| PROCV exato | A chave tem que ser a 1ª coluna da matriz. Matriz sem o título. `0` = exato | F122 | Igual | Telefone como número numa aba e como texto na outra dá `#N/D`. Normalize a chave |
| PROCV aproximado | Usa a tabela de faixas em ordem crescente. Devolve o **último limite menor ou igual** ao valor, não o mais próximo (29 cai na faixa 0, não na 30) | F123, F124 | Igual (`VERDADEIRO` ou `1`) | Faixa frio/morno/quente pela tabela `faixas` |
| Nomes de intervalo | Caixa de Nome + Enter. Sem espaço. O nome dispensa `$`. Editar o "Refere-se a" muda todas as fórmulas que usam o nome | F087, F088, F125 | Dados > Intervalos nomeados. No script: `setNamedRange` | `custo_api`, `pesos`, `faixas`, `meta_ctr` |
| ÍNDICE + CORRESP | Comece pelo ÍNDICE na coluna de resposta. Sempre `;0`. **Coluna com coluna, intervalo com intervalo**: misturar devolve a pessoa errada **sem dar erro** | F127–F129 | Igual | Quando a chave não está na 1ª coluna do CSV |
| PROCX | `PROCX(chave;coluna_busca;coluna_retorno)`. Para na 1ª ocorrência. Misturar coluna inteira com intervalo dá erro | F156 | XLOOKUP, nativo e com os opcionais | Puxar custo e nome da peça pelo `bulkId`. Puxar score e classe pela pessoa |
| ÚNICO | Coluna inteira traz o título e um 0 no fim. `[apenas_uma_vez]=1` traz só o que aparece 1 vez | F148, F149 | UNIQUE. A linha vazia sai em branco; filtre com `ÚNICO(FILTRO(A2:A;A2:A<>""))` | Lista de pessoas, lista de envios, "quem só recebeu por 1 canal" |
| CLASSIFICAR | `CLASSIFICAR(ÚNICO(...))`, com CLASSIFICAR por fora. Índice = nº da coluna dentro da matriz. `-1` = decrescente | F150–F152 | SORT. A ordem é `VERDADEIRO` ou `FALSO`, não `1` ou `-1`. Para top N existe SORTN (não é do curso) | Ranking de peças |
| FILTRO | `*` = E, `+` = OU, cada critério entre parênteses. Sem resultado dá `#CALC!` e se resolve com `se_vazia`. Tamanhos diferentes dão `#VALOR!`. Grafia e acento contam | F153–F155 | FILTER **não tem `se_vazia`**: use `SEERRO(FILTRO(...);"nenhum")`. O E também pode ir em condições separadas | Quem clicou e quem não clicou numa peça; pessoas quentes de um evento |
| TRANSPOR | Gira linhas e colunas e fica ligado à origem. Digitar dentro do resultado quebra a fórmula | F109 | Espalha sozinho; se ocupado, dá `#REF!` | Virar "canal × métrica" em "métrica × canal" |
| INDIRETO | Transforma texto em referência. Base da lista suspensa dependente | F130–F132 | Existe e é volátil. **A validação do Sheets não aceita fórmula como fonte** | Na formatação condicional do Sheets, para ler a meta de outra aba: `INDIRETO("CONFIG!B3")` (não é do curso) |
| DESLOC + CONT.VALORES | Faz a validação crescer sozinha. Uma linha em branco quebra a contagem | F133, F134 | Não precisa: a lista "de um intervalo" com `A2:A` aberto já cresce | Dispensável |
| Referência 3D | `SOMA('SP:MG'!C3)` | F108 | **Não existe** | Por isso a `BASE` é uma aba única com a coluna `canal` |
| ARRUMAR, NÚM.CARACT, SUBSTITUIR, PROCURAR/LOCALIZAR, ESQUERDA/DIREITA/EXT.TEXTO | Primeiro limpe, depois corte. Ache o separador e use a posição ±1. SUBSTITUIR sem o 4º argumento troca **todas** as ocorrências | F135–F146 | Igual. Há também DIVIDIR (SPLIT) e REGEXREPLACE/REGEXEXTRACT (não são do curso) | Chave de pessoa, slug do link, tag do evento (seção 7) |
| CONCATENAR / & e TEXTO | Ao concatenar, data e moeda viram número cru. Embrulhe com `TEXTO(valor;"formato")` | F143, F144 | Igual. Códigos de data em inglês (`"dd/mm/yyyy"`). Teste `"aaaa"` | Rótulo `"Envio "&TEXTO(A2;"dd/mm hh:mm")`; chave composta `E2&"|"&F2` |
| FÓRMULATEXTO | Mostra a fórmula de outra célula | F145 | FORMULATEXT | Aba de documentação do painel |
| Porcentagem | 10% = 0,1. Variação = novo/antigo − 1. Participação = parte/total travado. Corrigindo o professor: é novo sobre antigo, não "o maior em cima" | F086 | Igual | CTR, taxa de entrega, participação do canal, variação entre peças ou eventos |
| Ordem de cálculo | Parênteses, potência, `* /`, `+ -` | F084 | Igual | `=(cliques_api+cliques_email)/(entregues_api+entregues_email)` |
| Referência relativa, mista e absoluta | `$F3` trava a coluna, `F$3` trava a linha, `$F$3` trava as duas | F085 | Igual. No script, escreva os `$` | Matriz pessoa × canal: `CONT.SES(BASE!$F:$F;$A2;BASE!$C:$C;B$1;...)` |
| ALEATÓRIOENTRE | Gera massa de teste. Recalcula a cada edição | F091 | Igual | Só numa aba de teste do painel. Tire antes de produção |

Não aparecem no curso: LET, LAMBDA, MAP, BYROW, ARRAYFORMULA, QUERY, SEQUÊNCIA, CLASSIFICARPOR, minigráficos e Power Query (seção 9).

## 4. Fórmulas prontas para o caso

As fórmulas estão em pt-BR e supõem a `BASE` acima e os nomes da `CONFIG`. Para os nomes no Sheets, use sem acento (`peso_api`, não `peso_API_ç`).

**Aba ENVIOS: funil por envio, uma linha por `envio_id`**

```
A2  =ÚNICO(FILTRO(BASE!E2:E;BASE!E2:E<>""))                          lista de envios (F148, F154)
B2  =PROCX(A2;BASE!E:E;BASE!C:C)                                      canal (F156)
C2  =PROCX(A2;BASE!E:E;BASE!D:D)                                      peça
D2  =CONT.SES(BASE!$E:$E;$A2;BASE!$G:$G;"enviado")                    enviados (F120)
E2  =CONT.SES(BASE!$E:$E;$A2;BASE!$G:$G;"entregue")                   entregues
F2  =CONT.SES(BASE!$E:$E;$A2;BASE!$G:$G;"clicou")                     cliques (total)
G2  =SEERRO(CONT.VALORES(ÚNICO(FILTRO(BASE!F:F;BASE!E:E=$A2;BASE!G:G="clicou")));0)   pessoas que clicaram
H2  =SE(D2=0;"";E2/D2)                                                 taxa de entrega (F086)
I2  =SE(E2=0;"";G2/E2)                                                 CTR por pessoa única (formato %)
J2  =E2*PROCX(B2;CONFIG!A:A;CONFIG!B:B)                                custo = entregues × tarifa do canal (F124)
K2  =SE(G2=0;"-";J2/G2)                                                custo por clique (CPC)
L2  =ORDEM.EQ(I2;$I$2:$I$200;0)                                        ranking por CTR (F111)
```

- Decida uma vez se o CTR é "pessoas que clicaram ÷ entregues" (G) ou "cliques ÷ entregues" (F). Escreva a regra no topo da aba.
- Para uma aba de script, a versão de bloco único é uma QUERY (seção 6). Ela troca as 12 fórmulas por linha.

**Aba PESSOAS: score e classificação**

```
A2  =ÚNICO(FILTRO(BASE!F2:F;BASE!F2:F<>""))                           pessoas
B2  =CONT.SES(BASE!$F:$F;$A2;BASE!$C:$C;B$1;BASE!$G:$G;"clicou")      cliques API   (B1 = "api")
C2  (arrastar para a direita)                                          cliques e-mail (C1 = "email")
D2                                                                     cliques grupo  (D1 = "grupo")
E2  =CONT.SES(BASE!$F:$F;$A2;BASE!$C:$C;"api";BASE!$G:$G;"respondeu") respostas por API
F2  =SOMARPRODUTO(B2:D2;pesos)+E2*peso_resposta                        score (F114); pesos = linha de 3 células na CONFIG
G2  =PROCV(F2;faixas;2;VERDADEIRO)                                     classe (F123); faixas = 0 frio | 3 morno | 7 quente
H2  =SE(OU(B2>0;E2>0);"sim";"não")                                     interage por API (F105)
I2  =SE(SOMA(B2:D2)>0;"clicou";"não clicou")                           (F100)
```

- Alternativa ao PROCV para a classe: `=SE(F2>=lim_quente;"quente";SE(F2>=lim_morno;"morno";"frio"))` (F101). Os limites ficam em células nomeadas e são contínuos, sem buraco (lição da F164).
- Para dar mais peso ao clique recente, acrescente o critério de data `BASE!$A:$A;">="&data_corte` no CONT.SES (F121).

**Quem clicou e quem não clicou numa peça escolhida no painel** (com `PAINEL!B2` = envio_id escolhido numa lista suspensa)

```
clicaram      =SEERRO(ÚNICO(FILTRO(BASE!F:F;(BASE!E:E=B2)*(BASE!G:G="clicou")));"ninguém")
entregues     =ÚNICO(FILTRO(BASE!F:F;(BASE!E:E=B2)*(BASE!G:G="entregue")))
não clicaram  =SEERRO(FILTRO(entregues_lista;CONT.SE(clicaram_lista;entregues_lista)=0);"todos clicaram")
```

É o mesmo padrão de "tirar inscritos antes do disparo": FILTRO + CONT.SE = 0 (F117, F153). Só contagens vão para o painel. A lista nominal fica na planilha de trabalho, nunca no repositório.

**Comparativo entre canais** (linhas: api, email, grupo)

```
enviados   =SOMASES(ENVIOS!$D:$D;ENVIOS!$B:$B;$A2)            (F118)
entregues  =SOMASES(ENVIOS!$E:$E;ENVIOS!$B:$B;$A2)
cliques    =SOMASES(ENVIOS!$G:$G;ENVIOS!$B:$B;$A2)
CTR        =SE(C2=0;"";D2/C2)                                  soma sobre soma, nunca MÉDIA dos CTRs
custo      =SOMASES(ENVIOS!$J:$J;ENVIOS!$B:$B;$A2)
CPC        =SE(D2=0;"-";F2/D2)
part. %    =D2/SOMA($D$2:$D$4)                                  participação nos cliques (F086)
```

**Ranking e top N de peças**

```
top 3 por CTR  =CLASSIFICAR(FILTRO(ENVIOS!C2:I;ENVIOS!E2:E>=100);7;FALSO)    filtrar por amostra mínima evita CTR de 1/1 = 100%
               (para cortar em 3 linhas: SORTN ou ARRAY_CONSTRAIN; não são do curso)
3º maior CTR   =MAIOR(ENVIOS!I:I;3)                                          (F098)
variação       =I3/I2-1                                                      peça nova vs. anterior (F086)
gasto x teto   =SOMA(ENVIOS!J:J)/teto_custo                                  % do teto do evento
```

## 5. Dashboard (aba PAINEL)

**Como o professor monta, e como fica no Sheets**

| Elemento | Como é no curso | Aula | No Sheets | Para o caso |
|---|---|---|---|---|
| Análises antes do Excel | Pergunte a quem vai usar quais análises o painel precisa | F180, F181 | Igual | Defina com a equipe: funil por canal, top peças, custo vs. teto, distribuição frio/morno/quente |
| Motor separado do painel | Base → pivô (duplicada para cada análise) → gráficos. Aba de pivô oculta e sem botão | F180, F183, F195 | Abas ocultas + proteção. A pivô pode virar QUERY | ENVIOS e PESSOAS ocultas; PAINEL só lê delas |
| Uma tela só | Fundo do tamanho exato de uma tela, com zoom 100% | F184 | Pinte células de fundo escuro, oculte as linhas de grade e fixe a largura das colunas por script. Formas são Desenhos, sem transparência | PAINEL cabe em 1366×768 sem rolar |
| Blocos | Fundo cinza-escuro com relevo; blocos mais escuros com 45–50% de transparência; espaçamento igual; sem contorno | F184, F186 | Blocos de células com cor de fundo e borda; gráficos com fundo e borda arredondada no editor | Um bloco por pergunta |
| Cartão de KPI | "Truque da caixa de texto": `=` na barra de fórmulas com a caixa selecionada pela borda. Mostra o valor já formatado da célula | F188 | Desenho não aceita fórmula. Use uma **célula grande** com `=ENVIOS!...` ou o gráfico **Visão geral (scorecard)** | Cartões: Enviados, Entregues (% entrega), Cliques, CTR, Custo, CPC, % do teto |
| Números curtos | `R$ 00. "mil"`: no Excel, o ponto depois dos zeros divide por mil. Ponha o formato **no rótulo do gráfico**, senão ele se perde ao atualizar. Use só "na casa dos mil"; se o valor oscilar, deixe Geral. Com `00`, valores abaixo de 10 mil saem com zero na frente; `0.` é mais seguro | F185, F196 | Formato condicional em sintaxe en-US, que resolve a limitação: `[>=1000000]"R$ "0,," mi";[>=1000]"R$ "0," mil";"R$ "0`. Teste no locale | Custo e enviados no cartão |
| Colunas | Comparar categorias. Agrupada = lado a lado; empilhada = composição; 100% = proporção. Prefira 2D. Nunca ponha o Total no intervalo | F165 | Igual | Cliques por peça; 100% empilhada para o mix de canais por evento |
| Barra | Coluna deitada, boa para nomes longos e muitos itens | F166 | Igual | **Funil** enviados → entregues → cliques por canal; ranking de peças |
| Pizza/rosca | Uma série só, no máximo ~3 fatias, sempre com rótulo em %. Pizza de 2 séries só lê a 1ª | F167, F185 | Pizza com "furo"; rótulo em % | Rosca do mix de cliques por canal ou de frio/morno/quente. Nunca para comparar peças |
| Linha com marcadores | Evolução no tempo, várias séries | F168, F185 | Igual | Cliques ou CTR por dia da régua, uma linha por canal |
| Gráfico de meta | Colunas do top 3 + série "Meta" (`=$E$9` repetido em cada linha) convertida em linha vermelha tracejada. A meta vem de um botão de rotação ligado à célula (passo de 1.000; 30.000 é o teto do controle, não escolha dele). Armadilha: se a série Meta aponta só para E9, a meta aparece só no 1º vendedor | F187 | Gráfico **combinado** com a série Meta como linha tracejada. Não há botão de rotação: meta numa célula com validação. O **Scorecard** tem "valor de referência" e mostra a diferença sozinho. Há também o **medidor (gauge)** | CTR por peça vs. `meta_ctr`; cartão de custo com referência no `teto_custo` |
| Título ligado à célula | `=` na barra de fórmulas com o título selecionado | F165 | Não existe pela interface. Use uma célula de título acima do gráfico ou defina o título por script | Título com a tag do evento |
| Segmentação | Botões de filtro na pivô, com estilo duplicado e editável. Conexões de Relatório ligam a segmentação a todas as pivôs | F173, F189, F190 | **Controle de filtros (slicer)**: filtra tudo na aba que usa o **mesmo intervalo de origem**, sem "conexões". Por script: `insertSlicer`. É dropdown, não grade de botões | Slicers de evento, canal e peça. Por isso pivôs e gráficos apontam para o mesmo intervalo |
| Linha do tempo | Filtro de data por botões de mês, só na pivô | F173, F185 | **Não existe.** Use um slicer na coluna de data ("data entre") ou duas células início/fim alimentando FILTRO e QUERY | Recorte por dia do evento |
| Paleta única | Layout da Página > Cores troca a pasta toda. Ícones todos em escala de cinza. Ação diferente, cor diferente (botão ATUALIZAR) | F191, F193, F196 | Formatar > Tema | Cor por canal fixa em todo o painel (ex.: API verde, e-mail azul, grupo laranja) |
| Navegação | Botões (forma + Link > Colocar neste documento); abas ocultas; nenhum botão para a pivô; botão de volta em cada aba | F195 | Link em **célula**: `=HIPERLINK("#gid=123";"PAINEL")`. Desenho só aceita "Atribuir script" | MENU com links para PAINEL e ENVIOS |
| "Atualizado em" | Função AGORA, inserida pela guia Fórmulas | F008 | AGORA é volátil; o recálculo pode ser por minuto (Arquivo > Configurações > Cálculo) | Carimbo no cartão do painel. Melhor ainda: o script grava a hora da última carga numa célula |
| Atualizar | Pivô do Excel não atualiza sozinha: macro de atualizar num botão de outra cor, arquivo .xlsm. A aula não mostra o VBA; que ele chama "Atualizar Tudo" é inferência da nota | F196 | **Não precisa.** Pivô, QUERY e gráficos recalculam quando o IMPORTDATA traz dado novo (o IMPORTDATA se renova sozinho, cerca de 1 vez por hora; não é do curso). Se quiser um botão: Apps Script | Gatilho por tempo no Apps Script, se 1 hora for pouco |

**Formatação condicional: semáforo, mapa de calor e barra** (F157–F164)

| Recurso do curso | Detalhe do curso | No Sheets | Para o caso |
|---|---|---|---|
| Realce com meta em célula | A regra aponta para a célula da meta, não para um valor digitado | Na mesma aba, a regra aceita `=$J$2`. De outra aba, só por fórmula personalizada com `INDIRETO("CONFIG!B3")` | CTR ≥ meta em verde |
| Regra por fórmula | Escrita para a 1ª célula, com referência relativa. Para pintar a linha: `=$G4>...` | "A fórmula personalizada é", aplicada ao intervalo todo. **A 1ª regra que bate vence**, então a ordem importa | Linha da pessoa inteira pela classe: `=$G2="quente"` |
| Faixas sem buraco | O professor errou ao vivo: `<119` deixou o 119 sem cor, e uma regra antiga esquecida passou por cima | Igual | Semáforo do CTR: `>=meta`, `>=piso` e `<meta`, `<piso` |
| Conjunto de ícones (farol) | Troque o Tipo para Número **antes** de digitar o limite, senão volta a 0 | **Não existe.** Use emoji numa coluna: `=SE(I2>=meta_ctr;"🟢";SE(I2>=piso_ctr;"🟡";"🔴"))` | Farol por peça e por pessoa |
| Escala de cor | Verde-amarelo-vermelho, editável | Existe (mín/médio/máx por número ou percentil) | **Mapa de calor** CTR canal × peça, ou cliques por dia × hora |
| Barra de dados | Mín/máx contra uma meta (Tipo Número, máximo = célula) | **Não existe.** Use `=SPARKLINE(J2;{"charttype"\"bar";"max"\teto_custo})` (em pt-BR a `\` separa colunas da matriz) ou `=REPT("█";ARRED(I2/meta_ctr*10;0))` | Custo de cada envio contra o teto |
| Primeiros/últimos e acima da média | Menus prontos | Só por fórmula: `=I2>=MAIOR($I$2:$I;3)`, `=I2>MÉDIA($I$2:$I)` | Destacar o top 3 de peças |
| Duplicados | Regra pronta, vale para texto | Fórmula: `=CONT.SE($F$2:$F;F2)>1` | Telefone repetido entre bases antes de disparar |
| Gerenciar regras | Cada clique num menu cria uma regra nova; revise em "Esta planilha" | Painel lateral. Por script, recrie todas com `setConditionalFormatRules` a cada build | O script apaga e recria as regras e evita regra fantasma |

**Minigráficos (sparkline):** o curso não ensina. No Sheets: `=SPARKLINE(FILTRO(ENVIOS!I:I;ENVIOS!B:B="api"))` dá a linha do CTR das peças da API numa célula do cartão.

## 6. Tabela dinâmica x QUERY

O que o curso ensina sobre tabela dinâmica (F169–F174, F183):
- Crie numa aba própria, a partir da base **nomeada** (`base_dados`).
- Linhas e Colunas dizem "por quê", Valores diz "quanto", Filtros dizem "de quem".
- Texto em Valores conta; número soma.
- "Mostrar valores como" dá % do total geral. Armadilha: % sobre uma Média dá número sem sentido.
- Formate o número pela configuração do campo de valor.
- Classifique pelo valor, não pelo nome: o top 3 saía em ordem alfabética.
- Uma pivô copiada vira outra análise.
- Armadilhas:
  - Uma aba duplicada continua lendo a base antiga (confira em Alterar Fonte de Dados).
  - A dinâmica recomendada pode somar telefone. Revise sempre.
  - O top 3 por `=B5` depende da posição da pivô.

No Sheets:
- A pivô existe, atualiza sozinha e aceita **campo calculado** (`=SUM(cliques)/SUM(entregues)`), o que evita a média de CTRs.
- Datas não agrupam sozinhas: use "Criar grupo de datas" (não é do curso).
- Para uma planilha **gerada por script**, a QUERY é mais previsível: uma fórmula só, texto fixo e sem depender de posição (não é do curso):

```
funil por envio  =QUERY(BASE!A:H;"select E, C, D, count(F) where E <> '' group by E, C, D pivot G";1)
por canal        =QUERY(BASE!A:H;"select C, count(F) where G = 'clicou' group by C order by count(F) desc";1)
top 3 peças      =QUERY(ENVIOS!A:L;"select C, I where E >= 100 order by I desc limit 3";1)
```

Ela substitui a "mini-tabela do top 3 = B5" do professor sem o risco da posição. A pivô de verdade fica para exploração manual.

## 7. Limpeza de dados (o curso não tem Power Query)

Ferramentas que o curso tem (F032, F060, F061, F135–F146) e o uso aqui:

| Tarefa | Fórmula (pt-BR) | Origem |
|---|---|---|
| Espaço sobrando no nome ou e-mail | `=ARRUMAR(A2)`. Espaço da web: `=ARRUMAR(SUBSTITUIR(A2;CARACT(160);" "))` | F135 |
| Chave do e-mail | `=MINÚSCULA(ARRUMAR(A2))` | F135 (MINÚSCULA não é da aula) |
| Chave do telefone | `=SUBSTITUIR(SUBSTITUIR(SUBSTITUIR(SUBSTITUIR(A2;"(";"");")";"");"-";"");" ";"")` ou, no Sheets, `=REGEXREPLACE(A2;"\D";"")` | F146 |
| Telefone válido | `=NÚM.CARACT(B2)=13` (55 + DDD + 9 dígitos) | F136 |
| Tag do evento no nome do template | `=ESQUERDA(A2;PROCURAR("_";A2)-1)` | F140, F142 |
| Slug do link Switchy | `=EXT.TEXTO(A2;PROCURAR("/";A2;9)+1;100)` (pula o `https://`) ou `=REGEXEXTRACT(A2;"[^/]+$")` | F141, F142 |
| Separar "código-nome-UF" | O 2º separador se acha com `PROCURAR("-";A2;p1+1)`, e o `+1`/`-1` tira o traço. Ou `=DIVIDIR(A2;"-")` | F142 |
| Número que veio com ponto decimal no CSV | `=VALOR(SUBSTITUIR(A2;".";","))`. No Excel, o curso resolve em Texto para colunas > Avançado, que define o separador decimal. No Sheets, o IMPORTDATA recente aceita delimitador e localidade como argumentos, o que resolve já na importação (testar; não é do curso) | F060, F146 |
| Ordenar por frio, morno e quente (não é ordem alfabética) | O curso usa lista personalizada. No Sheets ela não existe: crie uma coluna auxiliar `=CORRESP(G2;{"quente";"morno";"frio"};0)` e ordene por ela | F037, F051 |
| Congelar o resultado de um envio fechado | O curso usa Colar valores. No script: `copyTo(destino;{contentsOnly:true})` numa aba `historico`, para o fechamento não depender do IMPORTDATA | F030 |
| Remover duplicadas | O curso usa Dados > Remover duplicadas com "Expandir seleção" e tira o mesclado antes. Na aba IMPORTDATA use `ÚNICO()`, que não destrói a origem | F061, F148 |
| Texto para colunas | Prefira Delimitado e leia o aviso "deseja substituir?" | F060 (no Sheets: Dividir texto em colunas ou `DIVIDIR`) |
| Zero à esquerda e telefone grande | Guarde como texto e mostre com formato personalizado `+00 (00) 00000-0000`. No CPF o ponto vai entre aspas: `000"."000"."000-00` | F080, F081 |

Regra do curso: limpe numa coluna auxiliar e nunca sobrescreva a origem. Nas abas IMPORTDATA isso é obrigatório, porque a origem é refeita a cada atualização.

## 8. Validação, proteção e layout

- **Validação de dados** (F056, F076–F079):
  - Lista digitada na regra: ninguém altera sem abrir a regra. Lista de intervalo: muda se a fonte mudar.
  - Estilo **Parar** bloqueia. "Aviso" e "Informações" deixam o erro entrar.
  - A validação só vale daqui para frente. Para auditar o que já existia, use Circular dados inválidos (F058). No Sheets, o triângulo vermelho já marca as células inválidas.
  - Colar por cima apaga a validação.
  - No Sheets: menu suspenso e "Rejeitar entrada". Por script: `requireValueInList([...]).setAllowInvalid(false)`.
  - O Sheets não tem o tipo "comprimento do texto". Use fórmula personalizada, escrita para a 1ª célula (`=F44=$E$39`, não o intervalo inteiro como na aula).
  - A validação não vale sobre células preenchidas por fórmula ou pelo IMPORTDATA. Ela é só para o que se digita.
- **Filtros** (F045–F052):
  - Só existe 1 filtro por aba. No Sheets, as "visualizações de filtro" permitem vários filtros e não mudam o que os outros veem.
  - O filtro avançado do curso é estático. No Sheets, troque por FILTRO ou QUERY, que são dinâmicos.
  - Não use cor como dado: a classe vai numa coluna de texto, e a cor sai dela (F048).
  - Use nas abas de lançamento manual: canal, status, peça.
  - Lista dependente (F132): no Sheets, monte uma coluna auxiliar com `FILTRO(pecas;eventos=B1)` e aponte a validação para ela. A peça depende do evento escolhido.
- **Proteção** (F062–F067):
  - Toda célula nasce "bloqueada"; desbloqueie o que pode ser editado antes de proteger.
  - No Sheets a proteção é por e-mail, não por senha (Dados > Proteger páginas e intervalos; por script, `protect()`).
  - Proteja CONFIG, ENVIOS, PESSOAS e PAINEL. Deixe editável só a área de lançamento manual. Isso evita repetir o caso das linhas apagadas no PB em 27/10.
- **Congelar painéis** (F054): no Sheets, linha e coluna congeladas se combinam. Congele o cabeçalho de ENVIOS e PESSOAS.
- **Formatos de número** (F023, F086, F112): formate a coluna antes, nunca digite "R$". O formato é só aparência; o ARRED muda o valor. CTR em `0,0%`, custo em moeda, CPC em `R$ 0,00`.
- **Cadastro automático** (F178, F179): a macro relativa copia a linha do formulário para o fim da tabela. No Apps Script é um `appendRow`. Serve para uma aba "Lançar disparo" (peça, canal, custo extra, bulkId), com o botão fora da linha copiada.
- **Nomes e abas**: nome sem espaço (F087, F170). Cor de aba por tipo: dados, cálculo, painel (F025). Menu primeiro.
- **Tamanho**: o curso manda olhar o peso do arquivo (F006). No Sheets o limite é 10 milhões de células: as abas brutas levam só as colunas necessárias, e o histórico antigo vai para outro arquivo (não é do curso).
- **Link curto clicável na aba de peças**: `=HIPERLINK(url;"abrir")` (F032, F195).
- **Compartilhamento**: haverá dado pessoal (quem clicou). Restrinja o compartilhamento da planilha e deixe no painel só contagens (F067 e regra da casa).
- **Comentário ou nota** (F032): para explicar a regra do CTR e dos pesos sem poluir o painel.

## 9. O que o curso não tem

O curso não cobre:
- Power Query
- LET, LAMBDA, MAP, BYROW
- ARRAYFORMULA
- QUERY
- SEQUÊNCIA, CLASSIFICARPOR
- funções de data (HOJE, DIATRABALHO, DATADIF)
- minigráficos
- os argumentos opcionais do PROCX
- campo calculado em pivô
- agrupamento manual de datas

Para o caso, no Sheets (não é do curso):
- `BYROW` e `LAMBDA` fazem a coluna de score inteira numa fórmula só, sem arrastar: `=BYROW(B2:D;LAMBDA(l;SE(ÍNDICE(l;1)="";"";SOMARPRODUTO(l;pesos))))` (nomes e separador conforme a seção 1).
- `LET` evita repetir o mesmo CONT.SES no CTR.
- `ARRAYFORMULA` faz o mesmo para colunas simples: `=ARRAYFORMULA(SE(E2:E="";;G2:G/E2:E))`.

O pacote de planilhas de apoio (`#Doc001`, `Excel_Inovador_Express_Matheus_do_Excel-001.zip.001`, 8,6 MB) não está no Mac: a pasta `materiais/` está vazia e a busca no disco não achou o arquivo. Por isso não deu para abrir nenhuma planilha do curso.
