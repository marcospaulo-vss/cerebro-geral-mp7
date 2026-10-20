---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F298"
message_id: 300
tamanho_mb: 71.01
atualizado: 2026-10-19
---

# #F298 166. Removendo Dados da Planilha

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `71.01 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:08] Uma operação que é importante e crucial na gestão de informações de planilha é você poder apagar uma linha.
[00:08 - 00:13] E tem que ser feito com muito cuidado aqui no N8N porque tem um truquezinho envolvido ali.
[00:13 - 00:18] Então aqui eu vou buscar o meu Customer Data Store para poder alimentar aqui o meu dado de exemplo.
[00:19 - 00:20] Busquei aqui um contato.
[00:21 - 00:22] Então o que acontece?
[00:22 - 00:27] Para eu poder apagar um contato, eu primeiro preciso localizar ele na planilha.
[00:28 - 00:30] É importante que você preste bem atenção nesse sentido.
[00:31 - 00:33] Então eu vou utilizar aqui a opção de Remover.
[00:34 - 00:36] Não é Remover planilha, é o Delete.
[00:37 - 00:38] Vou escolher a minha planilha.
[00:39 - 00:41] Eu vou escolher a página.
[00:42 - 00:46] Pode ver que ele pede para mim, ele não pede para mim um campo-chave.
[00:46 - 00:49] Ele pede para mim o número da linha.
[00:49 - 00:51] E eu não tenho essa informação entrando aqui.
[00:51 - 00:52] Eu tenho outras informações aqui.
[00:53 - 00:56] Então eu preciso primeiro ir na planilha, buscar o número da linha,
[00:56 - 00:59] para daí apagar o registro.
[00:59 - 01:03] Então aqui eu vou vir na opção Ler Linhas.
[01:04 - 01:08] Eu vou aplicar um filtro com as informações que eu tenho aqui no meu JSON.
[01:10 - 01:12] E pode ver que quando ele retorna para mim a linha,
[01:12 - 01:16] ele retorna a linha com um campo a mais chamado Row Number.
[01:17 - 01:18] Aqui ó, Row Number.
[01:19 - 01:21] Lembrando pessoal que eu estou trabalhando com uma planilha.
[01:21 - 01:23] Então a planilha começa na linha 2.
[01:23 - 01:25] A linha 1 é o cabeçalho das informações.
[01:26 - 01:31] Então esse primeiro registro que eu tenho, o número da linha dele é 2.
[01:31 - 01:33] Então retornou para mim aqui ó.
[01:33 - 01:35] Agora sim eu posso criar um novo node aqui.
[01:37 - 01:40] Eu vou utilizar a opção de remover né.
[01:41 - 01:42] Aqui o delete.
[01:43 - 01:46] Eu vou escolher Customers.
[01:46 - 01:47] Isso é geral.
[01:48 - 01:48] Olha lá.
[01:48 - 01:50] Eu vou remover linhas ou colunas.
[01:50 - 01:51] No meu caso eu vou remover a linha inteira.
[01:52 - 01:52] E olha aqui ó.
[01:52 - 01:54] Aqui que está a pegadinha.
[01:55 - 01:56] A linha que eu quero remover.
[01:56 - 01:58] A partir da linha 2.
[01:59 - 02:03] Quantas linhas eu quero remover a partir da linha 2?
[02:03 - 02:04] Somente uma.
[02:04 - 02:05] Somente a linha 2.
[02:05 - 02:07] Então isso aqui causa muita confusão.
[02:07 - 02:09] Porque fica um pouco complicado.
[02:09 - 02:11] Muita gente perde informação aqui por causa disso né.
[02:12 - 02:14] Então eu estou posicionando o ponteiro na linha 2.
[02:15 - 02:16] E eu vou fazer um Offset.
[02:16 - 02:17] Vou fazer assim ó.
[02:17 - 02:19] A partir de agora você quer pagar quantos?
[02:19 - 02:20] Eu quero pagar um só.
[02:20 - 02:21] Só a linha 2.
[02:22 - 02:22] Ah ô Luiz.
[02:22 - 02:24] Eu quero pagar a partir da linha 2.
[02:24 - 02:25] Eu quero pagar 100.
[02:26 - 02:27] Então a partir da linha 2.
[02:27 - 02:30] Você vai pôr no Number, Host, Delete ali.
[02:30 - 02:31] Você vai colocar 100.
[02:31 - 02:33] Então ele vai posicionar o cursor na linha 2.
[02:33 - 02:36] E vai apagar todo o restante a partir dali.
[02:36 - 02:38] Então se eu rodar esse meu Workflow aqui.
[02:39 - 02:42] Ele vai remover somente esse JgetsBy aqui ó.
[02:42 - 02:42] Por quê?
[02:42 - 02:44] Porque eu estou removendo somente uma linha.
[02:45 - 02:47] A partir da linha 2.
[02:47 - 02:50] Ela removeu o JgetsBy aqui da minha planilha.
[02:50 - 02:54] Então não perdi informação nenhuma que eu não queria perder.
[02:54 - 02:56] Então eu rodei aqui ó.
[02:56 - 02:57] Ele rodou aqui.
[02:57 - 02:59] Rodou e retornou o sucesso.
[02:59 - 03:03] E removeu aqui o JgetsBy da minha planilha.
[03:03 - 03:03] Então pessoal.
[03:04 - 03:05] Ficar atento a isso daí.
[03:06 - 03:08] Esse detalhezinho pode ser fatal aí.
[03:08 - 03:09] Para você poder perder informações né.
[03:10 - 03:11] Lembra que é um cursor.
[03:11 - 03:13] Então ele vai posicionar naquela posição.
[03:13 - 03:15] E pergunta quantos que você quer remover.
[03:16 - 03:17] Por padrão ele vai remover um.
[03:17 - 03:19] Somente aquele item que ele posicionou o cursor.
[03:19 - 03:23] Então é assim que você geralmente vai querer apagar dados aí.
[03:23 - 03:24] Do seu NTN.

---

## 📄 Transcrição Integral Contínua

Uma operação que é importante e crucial na gestão de informações de planilha é você poder apagar uma linha.
E tem que ser feito com muito cuidado aqui no N8N porque tem um truquezinho envolvido ali.
Então aqui eu vou buscar o meu Customer Data Store para poder alimentar aqui o meu dado de exemplo.
Busquei aqui um contato.
Então o que acontece?
Para eu poder apagar um contato, eu primeiro preciso localizar ele na planilha.
É importante que você preste bem atenção nesse sentido.
Então eu vou utilizar aqui a opção de Remover.
Não é Remover planilha, é o Delete.
Vou escolher a minha planilha.
Eu vou escolher a página.
Pode ver que ele pede para mim, ele não pede para mim um campo-chave.
Ele pede para mim o número da linha.
E eu não tenho essa informação entrando aqui.
Eu tenho outras informações aqui.
Então eu preciso primeiro ir na planilha, buscar o número da linha,
para daí apagar o registro.
Então aqui eu vou vir na opção Ler Linhas.
Eu vou aplicar um filtro com as informações que eu tenho aqui no meu JSON.
E pode ver que quando ele retorna para mim a linha,
ele retorna a linha com um campo a mais chamado Row Number.
Aqui ó, Row Number.
Lembrando pessoal que eu estou trabalhando com uma planilha.
Então a planilha começa na linha 2.
A linha 1 é o cabeçalho das informações.
Então esse primeiro registro que eu tenho, o número da linha dele é 2.
Então retornou para mim aqui ó.
Agora sim eu posso criar um novo node aqui.
Eu vou utilizar a opção de remover né.
Aqui o delete.
Eu vou escolher Customers.
Isso é geral.
Olha lá.
Eu vou remover linhas ou colunas.
No meu caso eu vou remover a linha inteira.
E olha aqui ó.
Aqui que está a pegadinha.
A linha que eu quero remover.
A partir da linha 2.
Quantas linhas eu quero remover a partir da linha 2?
Somente uma.
Somente a linha 2.
Então isso aqui causa muita confusão.
Porque fica um pouco complicado.
Muita gente perde informação aqui por causa disso né.
Então eu estou posicionando o ponteiro na linha 2.
E eu vou fazer um Offset.
Vou fazer assim ó.
A partir de agora você quer pagar quantos?
Eu quero pagar um só.
Só a linha 2.
Ah ô Luiz.
Eu quero pagar a partir da linha 2.
Eu quero pagar 100.
Então a partir da linha 2.
Você vai pôr no Number, Host, Delete ali.
Você vai colocar 100.
Então ele vai posicionar o cursor na linha 2.
E vai apagar todo o restante a partir dali.
Então se eu rodar esse meu Workflow aqui.
Ele vai remover somente esse JgetsBy aqui ó.
Por quê?
Porque eu estou removendo somente uma linha.
A partir da linha 2.
Ela removeu o JgetsBy aqui da minha planilha.
Então não perdi informação nenhuma que eu não queria perder.
Então eu rodei aqui ó.
Ele rodou aqui.
Rodou e retornou o sucesso.
E removeu aqui o JgetsBy da minha planilha.
Então pessoal.
Ficar atento a isso daí.
Esse detalhezinho pode ser fatal aí.
Para você poder perder informações né.
Lembra que é um cursor.
Então ele vai posicionar naquela posição.
E pergunta quantos que você quer remover.
Por padrão ele vai remover um.
Somente aquele item que ele posicionou o cursor.
Então é assim que você geralmente vai querer apagar dados aí.
Do seu NTN.
