---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F312"
message_id: 314
tamanho_mb: 53.18
atualizado: 2026-10-19
---

# #F312 180. Filtrando Mensagens do Gmail com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `53.18 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:13] Então além de você poder ir lá e buscar as mensagens no Gmail, você pode ainda aplicar um filtro nas mensagens, para ficar ainda melhor essa busca do que na sua caixa de entrada
[00:13 - 00:21] Então olhando aqui para o meu Gmail, eu tenho a opção aqui do GetMany, de buscar as mensagens no Gmail, eu tenho aqui a opção de filtro
[00:21 - 00:27] Aqui o Ntn já nos dá algumas opções pré-prontas da API do Gmail
[00:27 - 00:32] Então por exemplo, eu posso pegar todos os e-mails que não estão lidos
[00:32 - 00:38] Todos os e-mails somente os lidos, somente os não lido ou tanto faz
[00:38 - 00:42] Então se eu clicar aqui, por exemplo, veio 5 mensagens, se eu clicar no só não lido
[00:42 - 00:48] Ele vai trazer para mim aqui duas mensagens, que são as duas mensagens que não estão lidas aqui na minha caixa de entrada
[00:48 - 00:53] Então eu tenho dois exemplos de e-mail ali, uma de fatura e um de boas-vindas, que são e-mails fictícios
[00:53 - 00:57] Mas eu busquei só e-mail não lido
[00:57 - 01:01] Eu posso vir aqui ainda e colocar para, ó, inclui ainda o spam e o lixo
[01:01 - 01:05] Caso por algum motivo o Gmail coloca a mensagem no spam, tudo, né
[01:05 - 01:10] Eu posso buscar com algum label específico, né, aqui do meu Gmail, ó
[01:10 - 01:14] Os labels padrões do Gmail, inclusive os labels que eu criar também, né
[01:14 - 01:20] Eu posso fazer uma busca no search, é o mesmo search que você utiliza aqui, ó, nessa pesquisa
[01:20 - 01:26] Então você pode vir aqui, inclusive, montar aqui o seu search, pegar o texto que ele escreveu ali e colar aqui, né
[01:26 - 01:30] Você pode pôr um período de data, recebidos entre um período específico, né
[01:30 - 01:36] Então eu quero as 10 mensagens do Luiz que não estão lidas de segunda-feira até sexta
[01:36 - 01:40] Então você consegue filtrar mensagens específicas na sua caixa de entrada
[01:40 - 01:45] E também poder pôr o remetente aqui, né, ó, o remetente ou parte do domínio, né
[01:45 - 01:51] Então eu quero todos os e-mails da PowerTik de segunda a sexta que não estão lidos, né
[01:51 - 01:57] Então você pode filtrar, afunilar aí essa busca da mensagem, né, na sua caixa de entrada de e-mail
[01:57 - 02:00] E aí você vai automatizar muito o seu processo
[02:00 - 02:04] De novo, pessoal, isso aqui abre muita, muita opção de automação
[02:04 - 02:07] Principalmente pra quem empresta serviço, né, quem vai emprestar algum tipo de serviço aí
[02:07 - 02:11] Você acaba englobando o Ntn em diversas áreas da empresa
[02:11 - 02:15] E o legal do Ntn é isso, né, você às vezes começa com ele pelo marketing
[02:15 - 02:17] Pra poder fazer uma mensagem de WhatsApp
[02:17 - 02:19] Sincronizar o lead do Malti
[02:19 - 02:21] Você começa de tranquilinho lá
[02:21 - 02:24] E quando você vê, você já tá dominando o financeiro
[02:24 - 02:26] Dominando o setor de estoque
[02:26 - 02:27] Dominando o marketing
[02:27 - 02:29] Ali é o operacional
[02:29 - 02:34] Então você consegue trazer ele pra diversas áreas da empresa, né
[02:34 - 02:35] De novo, isso aqui é fantástico
[02:35 - 02:38] Então eu recomendo mesmo que vocês deem uma olhada
[02:38 - 02:42] Avaliem aqui, né, a resposta que ele te dá
[02:42 - 02:44] Você poder ter os cabeçalhos do e-mail
[02:44 - 02:47] Você poder ter todas as informações aqui
[02:47 - 02:48] Isso aqui é extremamente valioso
[02:48 - 02:51] Pra quem quer fazer algum tipo de automação
[02:51 - 02:55] Quem quer fazer algum tipo de processamento automático aí
[02:55 - 02:57] E ganhar tempo, né
[02:57 - 02:59] O principal objetivo é que é ganhar tempo
[02:59 - 03:02] Então manipular o e-mail você vai ganhar muito tempo

---

## 📄 Transcrição Integral Contínua

Então além de você poder ir lá e buscar as mensagens no Gmail, você pode ainda aplicar um filtro nas mensagens, para ficar ainda melhor essa busca do que na sua caixa de entrada
Então olhando aqui para o meu Gmail, eu tenho a opção aqui do GetMany, de buscar as mensagens no Gmail, eu tenho aqui a opção de filtro
Aqui o Ntn já nos dá algumas opções pré-prontas da API do Gmail
Então por exemplo, eu posso pegar todos os e-mails que não estão lidos
Todos os e-mails somente os lidos, somente os não lido ou tanto faz
Então se eu clicar aqui, por exemplo, veio 5 mensagens, se eu clicar no só não lido
Ele vai trazer para mim aqui duas mensagens, que são as duas mensagens que não estão lidas aqui na minha caixa de entrada
Então eu tenho dois exemplos de e-mail ali, uma de fatura e um de boas-vindas, que são e-mails fictícios
Mas eu busquei só e-mail não lido
Eu posso vir aqui ainda e colocar para, ó, inclui ainda o spam e o lixo
Caso por algum motivo o Gmail coloca a mensagem no spam, tudo, né
Eu posso buscar com algum label específico, né, aqui do meu Gmail, ó
Os labels padrões do Gmail, inclusive os labels que eu criar também, né
Eu posso fazer uma busca no search, é o mesmo search que você utiliza aqui, ó, nessa pesquisa
Então você pode vir aqui, inclusive, montar aqui o seu search, pegar o texto que ele escreveu ali e colar aqui, né
Você pode pôr um período de data, recebidos entre um período específico, né
Então eu quero as 10 mensagens do Luiz que não estão lidas de segunda-feira até sexta
Então você consegue filtrar mensagens específicas na sua caixa de entrada
E também poder pôr o remetente aqui, né, ó, o remetente ou parte do domínio, né
Então eu quero todos os e-mails da PowerTik de segunda a sexta que não estão lidos, né
Então você pode filtrar, afunilar aí essa busca da mensagem, né, na sua caixa de entrada de e-mail
E aí você vai automatizar muito o seu processo
De novo, pessoal, isso aqui abre muita, muita opção de automação
Principalmente pra quem empresta serviço, né, quem vai emprestar algum tipo de serviço aí
Você acaba englobando o Ntn em diversas áreas da empresa
E o legal do Ntn é isso, né, você às vezes começa com ele pelo marketing
Pra poder fazer uma mensagem de WhatsApp
Sincronizar o lead do Malti
Você começa de tranquilinho lá
E quando você vê, você já tá dominando o financeiro
Dominando o setor de estoque
Dominando o marketing
Ali é o operacional
Então você consegue trazer ele pra diversas áreas da empresa, né
De novo, isso aqui é fantástico
Então eu recomendo mesmo que vocês deem uma olhada
Avaliem aqui, né, a resposta que ele te dá
Você poder ter os cabeçalhos do e-mail
Você poder ter todas as informações aqui
Isso aqui é extremamente valioso
Pra quem quer fazer algum tipo de automação
Quem quer fazer algum tipo de processamento automático aí
E ganhar tempo, né
O principal objetivo é que é ganhar tempo
Então manipular o e-mail você vai ganhar muito tempo
