---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "10 Integração do Redis com N8N (Módulo Intermediário)"
tag: "#F250"
message_id: 252
tamanho_mb: 44.59
atualizado: 2026-10-19
---

# #F250 118. Recuperando Dados do Redis com GET

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `10 Integração do Redis com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `44.59 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:10] Agora eu vou resgatar informações do Redis, então a gente já armazenou lá o dado de um lead, eu vou armazenar, eu vou buscar esse dado que eu armazenei
[00:10 - 00:17] Também criei um workflow aqui de exemplo, está disponível aqui na aula para você poder fazer o download e poder acompanhar aqui a aula, tá bom?
[00:17 - 00:19] Então vamos importar aqui esse workflow
[00:19 - 00:26] Então aqui está o workflow para buscar informações do lead
[00:26 - 00:30] Olha só, na aula anterior eu mostrei, eu vou criar aqui, tá?
[00:30 - 00:33] Esse last lead
[00:33 - 00:36] E eu coloquei para ele expirar depois de um minuto
[00:36 - 00:40] Ou seja, ele vai existir no meu banco do Redis por um minuto
[00:40 - 00:45] Se eu rodar aqui o meu workflow agora, eu vou buscar, eu vou dar um get
[00:45 - 00:49] Eu vou buscar a chave last lead
[00:49 - 00:53] E eu vou armazenar ela numa propriedade aqui chamada lead
[00:53 - 00:55] Aqui no meu JSON
[00:55 - 00:58] Então pode ver que ele rodou, ele adicionou, tá?
[00:58 - 01:00] E aí eu consegui buscar o last lead
[01:00 - 01:03] Em algum momento aqui eu vou ultrapassar um minuto
[01:03 - 01:07] Desde a hora que eu criei essa chave
[01:07 - 01:11] E aí ela não vai existir mais automaticamente no meu banco do Redis
[01:11 - 01:13] Então busquei aqui, ela existe ainda
[01:13 - 01:15] Daqui a pouquinho ela já expira
[01:15 - 01:18] Essa chave que ela vai expirar
[01:18 - 01:22] O próprio Redis automaticamente apaga esse item do banco de dados
[01:22 - 01:28] Isso aqui pessoal é interessante utilizar dessa maneira de você colocar a informação e expirar
[01:28 - 01:32] Porque quando você vai buscar ela, você pode fazer algumas verificações
[01:32 - 01:35] Você pode fazer alguns tratamentos de erro ali
[01:35 - 01:40] Para poder garantir que a informação continua no seu banco de dados
[01:40 - 01:43] Ou caso ela já tenha sido removida, você pode recriar novamente
[01:43 - 01:47] Que é o caso que eu dei, o exemplo que eu dei do token do Hotmart
[01:47 - 01:49] Eu vou deixar para vocês que a gente vai ter uma aula disso daí
[01:49 - 01:51] Como que eu vou criar um token do Hotmart
[01:51 - 01:53] Eu vou armazenar por um tempo
[01:53 - 01:55] Essa credencial no Redis
[01:55 - 01:56] E eu vou utilizando ela
[01:56 - 01:59] Daqui a um tempo eu vou colocar para expirar ela
[01:59 - 02:00] Então ele vai expirar
[02:00 - 02:01] E quando eu chamar de novo esse token
[02:01 - 02:04] Eu vou rodar um workflow que vai verificar se ele existe
[02:04 - 02:05] Se ele não existe
[02:05 - 02:06] Eu vou criar um novo, eu vou salvar
[02:06 - 02:10] E aí você cria todo um mecanismo de cache de credenciais
[02:10 - 02:12] Esse mesmo mecanismo
[02:12 - 02:14] Você pode utilizar ele à vontade
[02:14 - 02:15] Para poder criar
[02:15 - 02:19] Os seus workflows e otimizar muito
[02:19 - 02:20] O desempenho do seu NTN
[02:20 - 02:22] Então aqui por exemplo
[02:22 - 02:23] Eu vou rodar agora
[02:23 - 02:24] Já passou de um minuto
[02:24 - 02:27] Então ele já removeu
[02:27 - 02:28] Esse campo dele
[02:28 - 02:29] Ela veio como nulo
[02:29 - 02:30] Então ele removeu
[02:30 - 02:32] Depois de um minuto
[02:32 - 02:34] Essa chave aqui
[02:34 - 02:35] Last lead
[02:35 - 02:37] Então é bem simples
[02:37 - 02:39] Lembrando sempre que eu salvo o string
[02:39 - 02:41] Quando eu for buscar a informação
[02:41 - 02:43] Ela também vem como string para mim
[02:43 - 02:45] Ela vem como string ou ela vem como nulo
[02:45 - 02:47] Se ela vem como nulo
[02:47 - 02:49] Você pode fazer um if ali
[02:49 - 02:51] E trabalhar em cima dela
[02:51 - 02:54] Mas você vai sempre salvar no heads como set
[02:54 - 02:58] E vai buscar a informação como get
[02:58 - 02:59] Vou buscar get
[02:59 - 03:01] Ele pergunta o nome da chave
[03:01 - 03:03] E pergunta onde que eu quero
[03:03 - 03:06] Em qual propriedade aqui desse node
[03:06 - 03:08] Eu quero retornar aqui os dados
[03:08 - 03:10] Caso eles existam ali ainda
[03:10 - 03:11] No banco de dados

---

## 📄 Transcrição Integral Contínua

Agora eu vou resgatar informações do Redis, então a gente já armazenou lá o dado de um lead, eu vou armazenar, eu vou buscar esse dado que eu armazenei
Também criei um workflow aqui de exemplo, está disponível aqui na aula para você poder fazer o download e poder acompanhar aqui a aula, tá bom?
Então vamos importar aqui esse workflow
Então aqui está o workflow para buscar informações do lead
Olha só, na aula anterior eu mostrei, eu vou criar aqui, tá?
Esse last lead
E eu coloquei para ele expirar depois de um minuto
Ou seja, ele vai existir no meu banco do Redis por um minuto
Se eu rodar aqui o meu workflow agora, eu vou buscar, eu vou dar um get
Eu vou buscar a chave last lead
E eu vou armazenar ela numa propriedade aqui chamada lead
Aqui no meu JSON
Então pode ver que ele rodou, ele adicionou, tá?
E aí eu consegui buscar o last lead
Em algum momento aqui eu vou ultrapassar um minuto
Desde a hora que eu criei essa chave
E aí ela não vai existir mais automaticamente no meu banco do Redis
Então busquei aqui, ela existe ainda
Daqui a pouquinho ela já expira
Essa chave que ela vai expirar
O próprio Redis automaticamente apaga esse item do banco de dados
Isso aqui pessoal é interessante utilizar dessa maneira de você colocar a informação e expirar
Porque quando você vai buscar ela, você pode fazer algumas verificações
Você pode fazer alguns tratamentos de erro ali
Para poder garantir que a informação continua no seu banco de dados
Ou caso ela já tenha sido removida, você pode recriar novamente
Que é o caso que eu dei, o exemplo que eu dei do token do Hotmart
Eu vou deixar para vocês que a gente vai ter uma aula disso daí
Como que eu vou criar um token do Hotmart
Eu vou armazenar por um tempo
Essa credencial no Redis
E eu vou utilizando ela
Daqui a um tempo eu vou colocar para expirar ela
Então ele vai expirar
E quando eu chamar de novo esse token
Eu vou rodar um workflow que vai verificar se ele existe
Se ele não existe
Eu vou criar um novo, eu vou salvar
E aí você cria todo um mecanismo de cache de credenciais
Esse mesmo mecanismo
Você pode utilizar ele à vontade
Para poder criar
Os seus workflows e otimizar muito
O desempenho do seu NTN
Então aqui por exemplo
Eu vou rodar agora
Já passou de um minuto
Então ele já removeu
Esse campo dele
Ela veio como nulo
Então ele removeu
Depois de um minuto
Essa chave aqui
Last lead
Então é bem simples
Lembrando sempre que eu salvo o string
Quando eu for buscar a informação
Ela também vem como string para mim
Ela vem como string ou ela vem como nulo
Se ela vem como nulo
Você pode fazer um if ali
E trabalhar em cima dela
Mas você vai sempre salvar no heads como set
E vai buscar a informação como get
Vou buscar get
Ele pergunta o nome da chave
E pergunta onde que eu quero
Em qual propriedade aqui desse node
Eu quero retornar aqui os dados
Caso eles existam ali ainda
No banco de dados
