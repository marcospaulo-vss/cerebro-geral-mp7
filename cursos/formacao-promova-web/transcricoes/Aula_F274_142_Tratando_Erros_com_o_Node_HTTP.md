---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "12 Tratamento de Erros no N8N (Módulo Intermediário)"
tag: "#F274"
message_id: 276
tamanho_mb: 168.49
atualizado: 2026-10-19
---

# #F274 142. Tratando Erros com o Node HTTP

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `12 Tratamento de Erros no N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `168.49 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Eu comentei com vocês que a melhor maneira de tratar a exceção no N8N, além de utilizar a fila, é você utilizar o Node.http
[00:09 - 00:16] Porque, por exemplo, se eu for utilizar o Node.maltic, o tratamento de exceção está dentro do Node.maltic e ele é bem simples
[00:16 - 00:20] Em geral, no N8N, o tratamento de exceção é bem simples
[00:20 - 00:26] Mas eu posso montar as minhas próprias regras de negócio para lidar com as exceções
[00:26 - 00:32] O Node.http tem uma opçãozinha que é bem escondidinha, mas ela é muito útil
[00:32 - 00:36] Que é justamente para que você possa tratar o código de resposta
[00:36 - 00:40] Como na grande maioria das vezes você vai estar lidando com uma API
[00:40 - 00:44] É só você ver na documentação da API qual é a resposta para sucesso
[00:44 - 00:50] Se a resposta da API foi o número 200, 205, 201
[00:50 - 00:52] Significa que deu tudo certo
[00:52 - 00:56] Qualquer outro número, é só você olhar na tabela de respostas
[00:56 - 00:57] Para você poder ver
[00:57 - 01:03] Eu vou deixar um link para vocês aqui com uma série de códigos de resposta
[01:03 - 01:06] Ou eu ponho aqui no corpo da página os erros mais comuns de HTTP
[01:06 - 01:09] Para vocês poderem acompanhar
[01:09 - 01:13] Por exemplo, 429 é um erro de rate limit
[01:13 - 01:16] 400 é um erro de bad request
[01:16 - 01:19] Erro 500 é um erro interno do servidor
[01:19 - 01:20] É um erro lá, não é um erro aqui
[01:20 - 01:24] Então é bom você entender qual foi o erro que deu
[01:24 - 01:28] Para você poder ali no seu workflow fazer o tratamento adequado
[01:28 - 01:32] Então olha só, aqui no node HTTP eu vou fazer uma requisição bem simples
[01:32 - 01:33] Só para vocês verem
[01:33 - 01:35] Eu vou chamar o próprio workflow aqui
[01:35 - 01:36] Então ele vai fazer o que?
[01:36 - 01:37] Ele vai gerar um erro
[01:37 - 01:41] Com certeza um erro é um erro 400, 401
[01:41 - 01:44] Então a autorização falhou
[01:44 - 01:45] Então quer dizer o que?
[01:45 - 01:46] Quer dizer que eu não tenho senha
[01:46 - 01:48] Ou coloquei uma senha errada ou não tenho senha
[01:48 - 01:49] 401
[01:49 - 01:52] Usando o node HTTP
[01:52 - 01:54] Eu tenho uma opção aqui no node
[01:54 - 01:56] Você vem aqui em options
[01:56 - 01:58] Vai ter aqui no response
[01:58 - 02:02] Eu tenho esses dois caras aqui que são fantásticos
[02:02 - 02:03] É o Coringa da jogada
[02:03 - 02:05] É a opção never error
[02:05 - 02:08] Pode ver que gerou erro aqui
[02:08 - 02:10] Essa marcação do N2N é de erro
[02:10 - 02:12] Quando eu marcar o never error
[02:12 - 02:14] Ele continua com a execução
[02:14 - 02:16] Ele não vai funcionar
[02:16 - 02:18] Continua não funcionando
[02:18 - 02:18] Mas olha só
[02:18 - 02:20] O node rodou com sucesso
[02:20 - 02:24] Ele retornou lá para mim uma mensagem
[02:24 - 02:26] Mas ele não travou meu workflow
[02:26 - 02:27] Beleza
[02:27 - 02:29] Aqui eu posso utilizar essa opção
[02:29 - 02:32] Incluir os cabeçalhos de resposta
[02:32 - 02:34] Esse daqui que é o Coringa
[02:34 - 02:36] Então eu configurei o meu node HTTP
[02:36 - 02:38] Para ele não gerar uma exceção
[02:38 - 02:41] Porém eu vou verificar a resposta dele
[02:41 - 02:43] Ali na resposta
[02:43 - 02:46] Eu vou tratar os possíveis problemas
[02:46 - 02:47] Então olha só
[02:47 - 02:50] Quando eu rodar de novo agora esse workflow
[02:50 - 02:53] Ele vai vir além da resposta
[02:53 - 02:55] Aqui a resposta foi essa daqui
[02:55 - 02:56] Data
[02:56 - 02:58] Não autorizado
[02:58 - 03:00] Mas pode ver que ele mandou aqui para mim alguns readers
[03:00 - 03:01] Certo?
[03:01 - 03:03] E o principal é esse daqui
[03:03 - 03:05] O código do status
[03:05 - 03:06] Então eu falei para vocês
[03:06 - 03:07] Se for 200
[03:07 - 03:08] 201
[03:08 - 03:10] 205
[03:10 - 03:10] Geralmente
[03:10 - 03:12] Significa que deu certo
[03:12 - 03:15] Então é só você olhar a API que você está manipulando
[03:15 - 03:19] Se o código retornado aqui é o mesmo código
[03:19 - 03:22] No mesmo número que ela disse para sucesso
[03:22 - 03:23] O que é isso?
[03:23 - 03:29] E geralmente nessas APIs você vai ter uma tabela também informando quais são os possíveis códigos de erro que pode ter
[03:29 - 03:30] Ah Luiz
[03:30 - 03:31] Deu 429
[03:31 - 03:34] Deu 300
[03:34 - 03:34] Alguma outra coisa
[03:34 - 03:35] 302
[03:35 - 03:36] Deu um redirect
[03:36 - 03:38] Enfim
[03:38 - 03:40] Tem uma tabela enorme de código de erro
[03:40 - 03:41] E aí você pode vir aqui agora
[03:41 - 03:43] No seu workflow
[03:43 - 03:44] E fazer um if
[03:44 - 03:45] Fazer um switch
[03:45 - 03:45] Por exemplo
[03:45 - 03:47] E verificar o código
[03:47 - 03:49] Então por exemplo
[03:49 - 03:51] Se o código aqui
[03:51 - 03:54] Se eu arrastar aqui o meu status code
[03:54 - 03:55] Cadê?
[03:55 - 03:56] Status code
[03:56 - 03:58] Se ele foi
[03:58 - 03:59] Igual
[03:59 - 04:01] A 200
[04:01 - 04:06] Então o input 0
[04:06 - 04:08] Vai ser o meu workflow
[04:08 - 04:09] Vai continuar o meu workflow
[04:09 - 04:12] Porque eu fiz a chamada HTTP
[04:12 - 04:13] E deu certo
[04:13 - 04:14] Retornou 200
[04:14 - 04:15] Então beleza
[04:15 - 04:18] Retornou o código que eu esperava que ele retornasse
[04:18 - 04:21] Para que a partir daqui o meu workflow continue normalmente
[04:21 - 04:22] Não
[04:22 - 04:24] Retornou outra coisa
[04:24 - 04:25] Retornou 401
[04:25 - 04:26] 401
[04:26 - 04:27] Ou seja
[04:27 - 04:28] Deu um erro de autenticação
[04:28 - 04:31] Então eu vou jogar o output no 1
[04:31 - 04:32] Ah
[04:32 - 04:33] Deu 429 aqui
[04:33 - 04:35] Um erro foi 429
[04:35 - 04:36] Ou seja
[04:36 - 04:37] Bati no rate limit
[04:37 - 04:40] Eu vou jogar então no 2
[04:40 - 04:41] E por aí vai
[04:41 - 04:44] Por aí você vai construindo ali os principais códigos de erro
[04:44 - 04:46] Código de erro de crédito
[04:46 - 04:46] De rate limit
[04:46 - 04:48] Autenticação
[04:48 - 04:49] Ah deu o erro 500
[04:49 - 04:51] Então você pode criar um outro switch aqui
[04:51 - 04:54] E verificar por exemplo os códigos 500
[04:54 - 04:55] O que fazer?
[04:55 - 04:56] O que o seu workflow vai fazer?
[04:57 - 04:58] Quando der um erro 401
[04:58 - 05:02] Vai ser o que eu vou pegar o que tiver aqui amarrado no número 1 para frente
[05:02 - 05:06] Ah eu vou enviar um telegram aqui para o Luiz informando que a senha está errada
[05:06 - 05:09] Ah e quando der um 429
[05:09 - 05:11] Eu vou pegar aqui
[05:11 - 05:12] Eu vou dar um wait
[05:12 - 05:14] Nesse workflow de um minuto
[05:14 - 05:16] Para ele esperar um minuto
[05:16 - 05:17] Aí ele depois continua a execução
[05:17 - 05:19] Se estiver em fila é assim
[05:19 - 05:21] A fila ele só vai puxar o próximo
[05:21 - 05:22] Depois que isso acabar
[05:22 - 05:23] Então se der 429
[05:23 - 05:25] É só você colocar um wait logo depois ali
[05:25 - 05:27] Para ele aguardar 30 segundos
[05:27 - 05:28] 40 segundos
[05:28 - 05:29] Aí você pode puxar o próximo
[05:29 - 05:31] Com certeza você já saiu
[05:31 - 05:32] Do seu rate limit
[05:32 - 05:34] Então fica muito mais prático
[05:34 - 05:36] De você tratar essa exceção desse jeito
[05:36 - 05:38] A programação é assim que a gente faz
[05:38 - 05:40] Eu vou fazer um trycat lá
[05:40 - 05:41] E nesse trycat eu vou pegar o que?
[05:41 - 05:43] Eu vou ver qual foi o erro que deu
[05:43 - 05:45] Ah é um erro de autenticação?
[05:45 - 05:45] Beleza
[05:45 - 05:47] Eu coloco em uma outra fila
[05:47 - 05:48] Eu armazeno isso no banco de dados
[05:48 - 05:50] Então você consegue
[05:50 - 05:52] Usando essa abordagem aqui
[05:52 - 05:54] De utilizar o node HTTP
[05:54 - 05:56] E manipular a API por ele
[05:56 - 05:58] Tratar o erro da melhor maneira possível
[05:58 - 05:59] Para o seu negócio
[05:59 - 06:00] Então Luiz
[06:00 - 06:01] Putz cara
[06:01 - 06:01] Deu o rate limit
[06:01 - 06:02] Deu o erro de autorização
[06:02 - 06:03] Aqui por exemplo
[06:03 - 06:04] Não
[06:04 - 06:05] Um exemplo simples
[06:05 - 06:06] Deu o erro de autorização
[06:06 - 06:07] Você pode vir aqui
[06:07 - 06:10] Utilizar o próprio node do NTN
[06:10 - 06:12] E desativar esse workflow
[06:12 - 06:14] Porque não está autorizando
[06:14 - 06:15] Eu não estou conseguindo rodar o negócio
[06:15 - 06:17] Deu o erro de autorização
[06:17 - 06:18] Eu venho aqui e desabilito
[06:18 - 06:20] Eu posso mandar uma notificação
[06:20 - 06:21] Para o WhatsApp
[06:21 - 06:21] Para o Telegram
[06:21 - 06:22] Aqui no meu workflow
[06:22 - 06:23] Olha Luiz
[06:23 - 06:24] Verifica lá
[06:24 - 06:25] Eu desabilitei o workflow
[06:25 - 06:26] Para não ficar dando erro internamente
[06:26 - 06:30] Mas verifica lá
[06:30 - 06:31] Eu vou vir aqui
[06:31 - 06:32] Eu vou refazer a autenticação
[06:32 - 06:34] Eu vou corrigir o problema
[06:34 - 06:36] E aí então eu vou voltar a colocar
[06:36 - 06:38] Esse workflow em produção
[06:38 - 06:39] Essa pessoal
[06:39 - 06:41] Pode ser muito óbvio
[06:41 - 06:42] Mas muita gente não faz isso
[06:42 - 06:43] Então você pode
[06:43 - 06:45] Inclusive de acordo com o código de erro
[06:45 - 06:46] Que ele tornou ali
[06:46 - 06:47] Desativar o workflow
[06:47 - 06:49] Eu vou desativar o workflow
[06:49 - 06:51] E o workflow que vai notificar
[06:51 - 06:54] Uma pessoa responsável aqui
[06:54 - 06:55] Para vir corrigir esse erro
[06:55 - 06:57] Principalmente se for erro
[06:57 - 06:58] De autenticação
[06:58 - 07:00] Erro de falta de crédito
[07:00 - 07:01] Rate limit não
[07:01 - 07:03] Que ele vira todo minuto
[07:03 - 07:04] Mas tem alguns erros
[07:04 - 07:05] Que quando gera ele
[07:05 - 07:06] É melhor parar mesmo
[07:06 - 07:07] Autenticação
[07:07 - 07:08] Autenticação não se fala
[07:08 - 07:09] Vamos supor que eu fui lá
[07:09 - 07:10] E apaguei a senha
[07:10 - 07:11] Então meu workflow
[07:11 - 07:12] Vai ficar tentando
[07:12 - 07:12] Toda hora
[07:12 - 07:13] Vai ficar tirando erro
[07:13 - 07:15] Não é assim que funciona
[07:15 - 07:16] Você pode vir aqui
[07:16 - 07:16] Configurar
[07:16 - 07:17] Olha
[07:17 - 07:18] Deu um erro da autenticação
[07:18 - 07:19] Eu vou desativar o workflow
[07:19 - 07:20] Eu vou avisar o Luiz
[07:20 - 07:21] E vou desativar o workflow
[07:21 - 07:22] Funciona perfeitamente
[07:22 - 07:24] Você consegue entregar
[07:24 - 07:25] Lembra que eu falei para vocês
[07:25 - 07:26] Uma entrega melhor
[07:26 - 07:27] O seu workflow
[07:27 - 07:28] Ficar mais consistente
[07:28 - 07:31] Você não vai processar a fila
[07:31 - 07:32] Porque você está com problema
[07:32 - 07:33] De autenticação
[07:33 - 07:34] Em alguns sistemas
[07:34 - 07:36] E você notificou o responsável
[07:36 - 07:37] Para ele vir aqui e corrigir
[07:37 - 07:38] Depois da correção
[07:38 - 07:40] Tudo volta a funcionar de novo
[07:40 - 07:40] Então
[07:40 - 07:42] Isso que é tratar o erro
[07:42 - 07:43] Isso que é você fazer
[07:43 - 07:45] Um bom tratamento de erro
[07:45 - 07:46] Para o seu sistema
[07:46 - 07:48] Ficar consistente

---

## 📄 Transcrição Integral Contínua

Eu comentei com vocês que a melhor maneira de tratar a exceção no N8N, além de utilizar a fila, é você utilizar o Node.http
Porque, por exemplo, se eu for utilizar o Node.maltic, o tratamento de exceção está dentro do Node.maltic e ele é bem simples
Em geral, no N8N, o tratamento de exceção é bem simples
Mas eu posso montar as minhas próprias regras de negócio para lidar com as exceções
O Node.http tem uma opçãozinha que é bem escondidinha, mas ela é muito útil
Que é justamente para que você possa tratar o código de resposta
Como na grande maioria das vezes você vai estar lidando com uma API
É só você ver na documentação da API qual é a resposta para sucesso
Se a resposta da API foi o número 200, 205, 201
Significa que deu tudo certo
Qualquer outro número, é só você olhar na tabela de respostas
Para você poder ver
Eu vou deixar um link para vocês aqui com uma série de códigos de resposta
Ou eu ponho aqui no corpo da página os erros mais comuns de HTTP
Para vocês poderem acompanhar
Por exemplo, 429 é um erro de rate limit
400 é um erro de bad request
Erro 500 é um erro interno do servidor
É um erro lá, não é um erro aqui
Então é bom você entender qual foi o erro que deu
Para você poder ali no seu workflow fazer o tratamento adequado
Então olha só, aqui no node HTTP eu vou fazer uma requisição bem simples
Só para vocês verem
Eu vou chamar o próprio workflow aqui
Então ele vai fazer o que?
Ele vai gerar um erro
Com certeza um erro é um erro 400, 401
Então a autorização falhou
Então quer dizer o que?
Quer dizer que eu não tenho senha
Ou coloquei uma senha errada ou não tenho senha
401
Usando o node HTTP
Eu tenho uma opção aqui no node
Você vem aqui em options
Vai ter aqui no response
Eu tenho esses dois caras aqui que são fantásticos
É o Coringa da jogada
É a opção never error
Pode ver que gerou erro aqui
Essa marcação do N2N é de erro
Quando eu marcar o never error
Ele continua com a execução
Ele não vai funcionar
Continua não funcionando
Mas olha só
O node rodou com sucesso
Ele retornou lá para mim uma mensagem
Mas ele não travou meu workflow
Beleza
Aqui eu posso utilizar essa opção
Incluir os cabeçalhos de resposta
Esse daqui que é o Coringa
Então eu configurei o meu node HTTP
Para ele não gerar uma exceção
Porém eu vou verificar a resposta dele
Ali na resposta
Eu vou tratar os possíveis problemas
Então olha só
Quando eu rodar de novo agora esse workflow
Ele vai vir além da resposta
Aqui a resposta foi essa daqui
Data
Não autorizado
Mas pode ver que ele mandou aqui para mim alguns readers
Certo?
E o principal é esse daqui
O código do status
Então eu falei para vocês
Se for 200
201
205
Geralmente
Significa que deu certo
Então é só você olhar a API que você está manipulando
Se o código retornado aqui é o mesmo código
No mesmo número que ela disse para sucesso
O que é isso?
E geralmente nessas APIs você vai ter uma tabela também informando quais são os possíveis códigos de erro que pode ter
Ah Luiz
Deu 429
Deu 300
Alguma outra coisa
302
Deu um redirect
Enfim
Tem uma tabela enorme de código de erro
E aí você pode vir aqui agora
No seu workflow
E fazer um if
Fazer um switch
Por exemplo
E verificar o código
Então por exemplo
Se o código aqui
Se eu arrastar aqui o meu status code
Cadê?
Status code
Se ele foi
Igual
A 200
Então o input 0
Vai ser o meu workflow
Vai continuar o meu workflow
Porque eu fiz a chamada HTTP
E deu certo
Retornou 200
Então beleza
Retornou o código que eu esperava que ele retornasse
Para que a partir daqui o meu workflow continue normalmente
Não
Retornou outra coisa
Retornou 401
401
Ou seja
Deu um erro de autenticação
Então eu vou jogar o output no 1
Ah
Deu 429 aqui
Um erro foi 429
Ou seja
Bati no rate limit
Eu vou jogar então no 2
E por aí vai
Por aí você vai construindo ali os principais códigos de erro
Código de erro de crédito
De rate limit
Autenticação
Ah deu o erro 500
Então você pode criar um outro switch aqui
E verificar por exemplo os códigos 500
O que fazer?
O que o seu workflow vai fazer?
Quando der um erro 401
Vai ser o que eu vou pegar o que tiver aqui amarrado no número 1 para frente
Ah eu vou enviar um telegram aqui para o Luiz informando que a senha está errada
Ah e quando der um 429
Eu vou pegar aqui
Eu vou dar um wait
Nesse workflow de um minuto
Para ele esperar um minuto
Aí ele depois continua a execução
Se estiver em fila é assim
A fila ele só vai puxar o próximo
Depois que isso acabar
Então se der 429
É só você colocar um wait logo depois ali
Para ele aguardar 30 segundos
40 segundos
Aí você pode puxar o próximo
Com certeza você já saiu
Do seu rate limit
Então fica muito mais prático
De você tratar essa exceção desse jeito
A programação é assim que a gente faz
Eu vou fazer um trycat lá
E nesse trycat eu vou pegar o que?
Eu vou ver qual foi o erro que deu
Ah é um erro de autenticação?
Beleza
Eu coloco em uma outra fila
Eu armazeno isso no banco de dados
Então você consegue
Usando essa abordagem aqui
De utilizar o node HTTP
E manipular a API por ele
Tratar o erro da melhor maneira possível
Para o seu negócio
Então Luiz
Putz cara
Deu o rate limit
Deu o erro de autorização
Aqui por exemplo
Não
Um exemplo simples
Deu o erro de autorização
Você pode vir aqui
Utilizar o próprio node do NTN
E desativar esse workflow
Porque não está autorizando
Eu não estou conseguindo rodar o negócio
Deu o erro de autorização
Eu venho aqui e desabilito
Eu posso mandar uma notificação
Para o WhatsApp
Para o Telegram
Aqui no meu workflow
Olha Luiz
Verifica lá
Eu desabilitei o workflow
Para não ficar dando erro internamente
Mas verifica lá
Eu vou vir aqui
Eu vou refazer a autenticação
Eu vou corrigir o problema
E aí então eu vou voltar a colocar
Esse workflow em produção
Essa pessoal
Pode ser muito óbvio
Mas muita gente não faz isso
Então você pode
Inclusive de acordo com o código de erro
Que ele tornou ali
Desativar o workflow
Eu vou desativar o workflow
E o workflow que vai notificar
Uma pessoa responsável aqui
Para vir corrigir esse erro
Principalmente se for erro
De autenticação
Erro de falta de crédito
Rate limit não
Que ele vira todo minuto
Mas tem alguns erros
Que quando gera ele
É melhor parar mesmo
Autenticação
Autenticação não se fala
Vamos supor que eu fui lá
E apaguei a senha
Então meu workflow
Vai ficar tentando
Toda hora
Vai ficar tirando erro
Não é assim que funciona
Você pode vir aqui
Configurar
Olha
Deu um erro da autenticação
Eu vou desativar o workflow
Eu vou avisar o Luiz
E vou desativar o workflow
Funciona perfeitamente
Você consegue entregar
Lembra que eu falei para vocês
Uma entrega melhor
O seu workflow
Ficar mais consistente
Você não vai processar a fila
Porque você está com problema
De autenticação
Em alguns sistemas
E você notificou o responsável
Para ele vir aqui e corrigir
Depois da correção
Tudo volta a funcionar de novo
Então
Isso que é tratar o erro
Isso que é você fazer
Um bom tratamento de erro
Para o seu sistema
Ficar consistente
