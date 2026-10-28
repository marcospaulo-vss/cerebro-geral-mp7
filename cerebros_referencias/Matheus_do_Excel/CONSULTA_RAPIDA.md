---
tipo: consulta
especialista: Matheus do Excel
curso: Excel Inovador Express
atualizado: 2026-10-28
---

# Consulta rápida: "quero fazer X"

Achou a linha, copie a fórmula; o detalhe (passo a passo e pegadinhas) está na nota do módulo. Fórmulas em pt-BR: `;` separa argumentos, vírgula é decimal. `:` lê-se "até", `;` lê-se "e".

Volta para o [[cerebros_referencias/Matheus_do_Excel/PERFIL_E_FRAMEWORKS|dossiê]] · diferenças entre os programas: [[cerebros_referencias/Matheus_do_Excel/EXCEL_X_SHEETS|Excel x Sheets]].

Notas: `M03` = [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-03-primeiros-passos|módulo 03]] e assim por diante (lista completa no [[cerebros_referencias/Matheus_do_Excel/MAPA_MENTAL|mapa mental]]).

## Buscar um valor em outra tabela

| Quero | Excel | Sheets | Nota |
|---|---|---|---|
| Trazer o dado pela chave (ID) | `=PROCV(A2;$Base$A:$D;3;0)` (o `0` é busca exata) | igual | M17-2 |
| Buscar com a resposta à esquerda da chave | `=ÍNDICE(A3:A54;CORRESP(I3;D3:D54;0))` | igual | M17-2 |
| O mesmo, moderno | `=PROCX(I3;D3:D54;A3:A54)` (Excel 2021+/365) | `=PROCX(...)` ou `XLOOKUP` | M19 |
| Comissão por faixa (tabela de limites) | `=F3*PROCV(F3;$I$3:$J$6;2;1)`; 1ª coluna em ordem crescente; pega o último limite **menor ou igual** | igual | M17-2 |
| Esconder `#N/D` quando não achar | `=SEERRO(fórmula;"não achou")`, só depois de conferir que a conta está certa | igual | M17-1 |

Regra: busque sempre por chave única. PROCV e CORRESP param na primeira ocorrência. Os dois intervalos no mesmo formato (os dois `A3:A54` ou os dois `A:A`), senão vem a linha errada sem erro.

## Contar, somar e fazer média com critério

| Quero | Fórmula | Nota |
|---|---|---|
| Contar quantos têm X | `=CONT.SE(C:C;"Live")` | M17-1 |
| Contar com vários critérios | `=CONT.SES(C:C;"Live";J:J;"ENVIADA")` | M17-1 |
| Somar com um critério | `=SOMASE(critério_int;critério;soma_int)`: o que soma vem **por último** | M17-1 |
| Somar com vários critérios | `=SOMASES(soma_int;crit_int1;crit1;crit_int2;crit2)`: o que soma vem **primeiro** | M17-1 |
| Critério com comparação | `">70"` entre aspas; com célula: `">"&J1` | M17-1 |
| Multiplicar coluna por coluna e somar | `=SOMARPRODUTO(B2:B20;C2:C20)` | M17-1 |
| Ranking | `=ORDEM.EQ(B2;$B$2:$B$20)` (empate pula a posição seguinte) | M17-1 |
| 1º, 2º, 3º maior | `=MAIOR($B$2:$B$20;2)` / `MENOR` | M15 |
| Contar sem fórmula | selecione e olhe a barra de status (clique direito liga Máx/Mín) | M15 |

## Decidir com SE

| Quero | Fórmula | Nota |
|---|---|---|
| Classificar em 2 faixas | `=SE(F3>40;"A";"B")` | M16 |
| 3 faixas | `=SE(F3>40;"A";SE(F3=40;"B";"C"))`: o 2º SE fica no lugar do "senão" | M16 |
| Todas as condições | `=SE(E(B2>=70;C2="SP");"ok";"não")` | M16 |
| Qualquer condição | `=SE(OU(B2="SP";B2="RJ");"Sudeste";"outro")` | M16 |

Critérios em células separadas (`$N$3`) deixam a regra editável. Decida `>` ou `>=` antes: muda o resultado na fronteira.

## Listas e filtros que se atualizam sozinhos

| Quero | Excel 365 | Sheets | Nota |
|---|---|---|---|
| Lista sem repetidos | `=ÚNICO(D2:D51)` | `=UNIQUE(D2:D)` | M19 |
| Só os que aparecem uma vez | `=ÚNICO(D2:D51;0;1)` | `=UNIQUE(D2:D;FALSO;VERDADEIRO)` | M19 |
| Lista sem repetidos e em ordem | `=CLASSIFICAR(ÚNICO(D2:D51))` | `=SORT(UNIQUE(D2:D))` | M19 |
| Linhas que atendem 1 critério | `=FILTRO(A:E;D:D="Brasil";"Não localizado")` | `=SEERRO(FILTER(A:E;D:D="Brasil");"Não localizado")` | M19 |
| Dois critérios, os dois valem (E) | `=FILTRO(A:E;(C:C="Cadeira")*(D:D="Brasil"))` | `FILTER(A:E;C:C="Cadeira";D:D="Brasil")` | M19 |
| Um ou outro (OU) | `=FILTRO(A:E;(D:D="Brasil")+(D:D="México"))` | igual com FILTER | M19 |
| Top 3 | pivô ordenada + mini-tabela `=B5` | `=SORTN(C2:D;3;0;2;FALSO)` | M25 |

O resultado "despeja" para baixo: deixe a área livre. Com a base formatada como tabela, pega linhas novas sozinho.

## Texto: limpar, cortar, juntar

| Quero | Fórmula | Nota |
|---|---|---|
| Tirar espaço sobrando | `=ARRUMAR(C5)`; espaço invisível (colado da web, CARACT 160): `=ARRUMAR(SUBSTITUIR(C5;CARACT(160);" "))` | M18 |
| Contar caracteres | `=NÚM.CARACT(C5)` | M18 |
| Primeiro nome | `=ESQUERDA(C5;PROCURAR(" ";C5)-1)` | M18 |
| Sobrenome | `=DIREITA(C5;NÚM.CARACT(C5)-PROCURAR(" ";C5))` | M18 |
| Separar "código-nome-UF" | `PROCURAR("-";B5)` acha o separador; ESQUERDA, EXT.TEXTO e DIREITA cortam com a posição ±1 | M18 |
| Separar tudo de uma vez | Dados > Texto para Colunas (Delimitado) ou `Ctrl+E`; no Sheets, `=SPLIT(B5;"-")` | M10, M06 |
| Juntar | `=B2&" · "&C2` ou `CONCATENAR` | M18 |
| Juntar com data/moeda sem perder o formato | `="Live em "&TEXTO(B2;"dd/mm/aaaa")` | M18 |
| Trocar um pedaço | `=SUBSTITUIR(texto;"antigo";"novo")` (sem o 4º argumento troca todos) | M18 |
| Número que veio como texto | `=VALOR(ESQUERDA(B5;3))` | M18 |
| Mês abreviado de uma data | `=TEXTO(B2;"mmm")` | M25 |

Depois de transformar com fórmula, **cole como valores** antes de apagar a coluna de origem.

## Padronizar o que os outros digitam

| Quero | Como | Nota |
|---|---|---|
| Lista suspensa | Dados > Validação de Dados > Lista; estilo **Parar** (Aviso e Informações deixam o erro entrar) | M10, M13 |
| Lista suspensa dependente (estado → cidades) | nomeie cada lista com o texto exato da 1ª lista e use `=INDIRETO(J3)` na fonte | M17-2 |
| Lista que cresce sem tabela | fonte `=DESLOC($B$2;1;0;CONT.VALORES($B$3:$B$7000))`, sem linha em branco | M17-2 |
| Achar o que já estava errado antes da regra | Circular Dados Inválidos | M10 |
| Texto com tamanho certo (ex.: CPF com 11) | validação personalizada `=NÚM.CARACT(A2)=11` | M10 |
| Mostrar CPF formatado sem mudar o dado | formato personalizado `000"."000"."000-00` (ponto entre aspas) | M13 |
| Mostrar celular formatado | `(00) 00000-0000`; fixo e celular juntos: `[<=9999999999](00) 0000-0000;(00) 00000-0000` | M13 |

## Organizar a base

| Quero | Como | Nota |
|---|---|---|
| Base que cresce e leva fórmula junto | `Ctrl+T` (Formatar como Tabela) e dê um nome: `=SOMA(Vendas[Valor])` | M13 |
| Tirar repetidos de vez | Dados > Remover Duplicadas, com "Expandir a seleção", numa cópia | M10 |
| Ordenar por vários critérios | Dados > Classificar > níveis (o 1º manda, os outros desempatam) | M09 |
| Filtro com critérios numa área à parte | Filtro Avançado (base + critérios + "Copiar para outro local") | M09 |
| Travar cabeçalho | Exibir > Congelar Painéis na célula abaixo e à direita | M10 |
| Tirar a fórmula e ficar com o número | Colar Especial > Valores (`Alt, C, V, V`) | M04, M12 |
| Ligar células sem digitar | Colar Especial > Colar Vínculo | M04 |
| Sequência (pares, 15 em 15 min, dias úteis) | dois exemplos + alça de preenchimento; datas pelo botão de opções | M06 |
| Separar ou juntar texto por exemplo | `Ctrl+E` (resultado fixo, não fórmula) | M06 |
| Não centralizar mesclando | `Ctrl+1` > Alinhamento > Centralizar seleção | M03 |

## Travar e proteger

| Quero | Como | Nota |
|---|---|---|
| Deixar só algumas células editáveis | desmarque "Bloqueadas" nelas (`Ctrl+1` > Proteção) **e depois** Revisão > Proteger Planilha | M07, M11 |
| Área com dono e senha própria | Permitir Edição de Intervalos | M11 |
| Ninguém mexer nas abas | Proteger Pasta de Trabalho | M11 |
| Ninguém abrir | senha de abertura do arquivo (guarde a senha fora do arquivo) | M11 |
| Travar uma célula na fórmula | `F4` alterna `$A$1` → `A$1` → `$A1` | M14 |

## Ver e apresentar

| Quero | Como | Nota |
|---|---|---|
| Pintar por regra | Formatação Condicional > Nova Regra > fórmula `=$J2="ENVIADA"` (`$` na coluna); a meta numa célula | M20 |
| Conferir regras esquecidas | Formatação Condicional > Gerenciar Regras > Esta Planilha | M20 |
| Barra dentro da célula | Barra de Dados (Sheets: `=SPARKLINE(G4;{"charttype"\"bar";"max"\$G$7})`) | M20 |
| Comparar categorias | gráfico de coluna (barra se os nomes forem longos) | M21 |
| Evolução no tempo | gráfico de linha | M21 |
| Composição | pizza/rosca com uma série e até 3 fatias, sempre com rótulos | M21 |
| Título do gráfico que acompanha a célula | selecione o título, digite `=` na barra e clique na célula | M21 |
| Resumir por categoria sem fórmula | Tabela Dinâmica de uma tabela nomeada, em aba separada; trocar soma/contagem/% em Configurações do Campo de Valor | M22 |
| Filtro em botão | Segmentação de Dados (e Linha do Tempo para datas) | M22 |
| Gráfico que obedece à dinâmica | `Alt+F1` com o cursor na dinâmica | M23 |
| Valor em "mil" | formato `R$ 00. "mil"` (Sheets: `"R$ "0," mil"`) | M25 |
| Número vivo numa caixa de texto | clique na borda da caixa, `=` na barra, aponte a célula | M25 |
| Painel completo | receita em 10 passos no [[cerebros_referencias/Matheus_do_Excel/frameworks/06-design-executivo-e-criacao-de-dashboards|framework 06]] | M25 |

## Automatizar

| Quero | Como | Nota |
|---|---|---|
| Repetir passos com um clique | Desenvolvedor > Gravar Macro, fazer pelo teclado, Parar; salvar em `.xlsm` | M24 |
| Macro que cola no fim da lista | ligar **Usar Referências Relativas** antes (e desligar depois) | M24 |
| Botão | forma > clique direito > Atribuir Macro, longe das células copiadas | M24 |
| Atualizar todas as dinâmicas | macro com Dados > Atualizar Tudo (no Sheets não precisa) | M25 |
| Comandos sem mouse | apertar `Alt` e seguir as letras | M12 |
