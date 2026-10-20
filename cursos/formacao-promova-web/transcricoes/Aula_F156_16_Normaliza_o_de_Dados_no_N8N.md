---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "3 Fundamentos dos Core Nodes do N8N (Módulo Básico)"
tag: "#F156"
message_id: 158
tamanho_mb: 185.36
atualizado: 2026-10-19
---

# #F156 16. Normalização de Dados no N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `3 Fundamentos dos Core Nodes do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `185.36 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Pessoal, então aqui falando sobre normalização, esse é o primeiro processo, geralmente a primeira coisa que você faz no workflow é você normalizar os dados, não é uma obrigatoriedade, mas eu falei para vocês, eu particularmente gosto de fazer isso no começo, porque de novo, eu vou sempre obedecer o meu padrão, vai ficar mais fácil para você poder trabalhar.
[00:29 - 00:57] Pessoal, aqui no N8N, nessas ferramentas no code, é importante entender que ele tem uma questão que é a seguinte, geralmente é você que vai trabalhar com ele, o N8N por exemplo, ele tem a função de colaboração na versão enterprise dele, mas geralmente um workflow é de uma pessoa só, uma pessoa só que vai mexer, é você que vai mexer no workflow, é muito complicado pegar um workflow de um terceiro e trabalhar nele, eu prefiro copiar, fazer o meu aqui,
[00:58 - 01:18] mas vocês vão ver com o tempo que assim, vocês vão sempre trazer o workflow para o seu modo de trabalhar, o que não acontece na programação, na programação a gente obedece um padrão ali, até para nomear as coisas tem padrão, então na programação a gente acaba indo mais por esse caminho, aqui não, aqui pessoal, quanto mais amigável for para você, melhor.
[01:18 - 01:37] Para mostrar para vocês, qual que é o problema que eu tenho hoje? Lá atrás eu montava de um jeito, tem alguns workflows que eu não nomeava os nodes, eu não documentava os nodes, a gente vai ver mais para frente também isso daí, então fica difícil, sabe gente, fica difícil assim de você trabalhar bagunçado,
[01:37 - 01:48] talvez hoje, talvez hoje, estou na correria, estou na pressa aqui, não vou ficar nomeando o node, colocando comentário na tela, não vou fazer assim, mas lá no futuro pessoal, faz toda a diferença, tá bom?
[01:48 - 01:53] Então esse processo de normalização que eu vou mostrar para vocês aqui, ele tem muito a ver com isso, tá?
[01:54 - 01:57] O que eu vou fazer aqui, tá pessoal? Eu vou pegar esse dado aqui, eu vou deixar para vocês, tá?
[01:57 - 02:02] Eu vou deixar esse link aqui, para que vocês possam baixar esse JSON, quem quiser utilizar, tá?
[02:02 - 02:09] Eu vou deixar o workflow também depois, para vocês poderem baixar na aula aí e poder ganhar tempo, mas assim, eu vou fazer o que?
[02:09 - 02:17] Eu vou colocar informação aqui, né? Já mostrei para vocês, a gente viu na aula do curso anterior, que vocês podem vir aqui e pinar uma informação, né?
[02:17 - 02:25] Vocês vão deixar uma informação salva aqui já, então esse meu node aqui, olha, ele não está mais zerado, esse meu node aqui, ele já está com uma informação nele,
[02:25 - 02:28] Então se eu rodar aqui, ele já tem informação nele, né?
[02:29 - 02:33] E aqui pessoal, observando esse JSON, eu vou olhar aqui que eu acho que fica melhor para vocês verem
[02:33 - 02:39] Observando aqui esse JSON, o que está mais claro aqui para vocês é o seguinte
[02:39 - 02:43] A gente viu na aula de ontem que o JSON, ele é tipado
[02:43 - 02:50] Ou seja, eu vou ter string, eu vou ter texto, eu vou ter número, eu vou ter boleano, eu vou ter objetos, né?
[02:50 - 02:53] Que são, no caso aqui, esse do cliente aqui, por exemplo, né?
[02:53 - 02:56] Eu vou ter arrays, né? Que é o caso do itens aqui, por exemplo, ó
[02:56 - 02:59] Então o JSON, ele é uma estrutura bem organizadinha, tá?
[03:00 - 03:05] Lá na aula de ontem, eu deixei para vocês o link na aula, lá para vocês poderem acompanhar uma página bem legal ali
[03:05 - 03:08] Que explica o JSON, eu expliquei bastante na aula também
[03:08 - 03:14] Mas o que acontece? Não é uma... o JSON, pessoal, ele não é um padrão, tá bom?
[03:14 - 03:21] Então não existe uma norma que informe como que a tray tem que mandar o JSON para mim
[03:21 - 03:24] Não existe essa regra, tá?
[03:25 - 03:30] Então aqui, por exemplo, pessoal, se você olhar aqui na tray, ele manda tudo como string
[03:30 - 03:31] Tudo como texto, ó
[03:31 - 03:33] Então os números estão como texto, tá vendo?
[03:34 - 03:36] Se tivesse um boleano aqui, ia estar como texto também
[03:36 - 03:38] Então assim, a tray trabalha assim
[03:38 - 03:39] O hotmart, não
[03:39 - 03:42] O hotmart já manda um número como número mesmo
[03:42 - 03:45] Então, pessoal, cada sistema que vocês forem trabalhar
[03:45 - 03:46] Se comporta de um jeito
[03:46 - 03:48] Não existe uma norma para isso
[03:48 - 03:50] Infelizmente, não existe uma norma para isso
[03:50 - 03:52] O W3C, né?
[03:52 - 03:53] Que é o consórcio da web
[03:53 - 03:56] Ele trabalha muito em criar regra
[03:56 - 03:58] E engessar muita coisa
[03:58 - 04:01] Mas no que é prático para a gente, eles não fazem, né?
[04:02 - 04:05] Então assim, como não tem essa obrigatoriedade
[04:05 - 04:07] Olha, você tem que seguir esse padrão aqui
[04:07 - 04:09] Isso é difícil, tá gente?
[04:09 - 04:10] Porque assim, ó
[04:10 - 04:11] Eu tenho duas situações
[04:11 - 04:12] A gente vai ver no curso
[04:12 - 04:14] Dois cursos independentes sobre isso
[04:14 - 04:17] Eu tenho informação que eu vou buscar
[04:17 - 04:20] Então eu vou acessar uma API
[04:20 - 04:23] Existe norma para API
[04:23 - 04:25] Chama JSON API
[04:25 - 04:26] Existe uma norma
[04:26 - 04:30] Então, se eu fosse acessar os dados da TREI pela API
[04:30 - 04:32] Em teoria, tá gente?
[04:32 - 04:33] Eles não são obrigados
[04:33 - 04:36] Mas eu tenho certeza que tem algum gerente de TI lá
[04:36 - 04:37] Tem um programador
[04:37 - 04:38] Tem algum cara lá que vai falar assim
[04:38 - 04:40] Ô, vamos seguir a norma aí, tá?
[04:41 - 04:44] Aí talvez esses números viessem como números mesmo para mim
[04:44 - 04:46] Porque na especificação do JSON API
[04:46 - 04:47] Fica bem claro isso
[04:47 - 04:50] Como isso daqui veio para o webhook para mim
[04:50 - 04:53] Aí esse webhook não tem especificação
[04:53 - 04:54] Aí acontece a bagunça
[04:54 - 04:56] Então olha que loucura que é, né?
[04:56 - 04:57] Que coisa interessante que é
[04:57 - 04:58] Eu vou buscar a mesma informação
[04:58 - 05:00] Se eu fosse buscar por API
[05:00 - 05:03] Com certeza ela viria certinho para mim
[05:03 - 05:05] Como ela veio por webhook para mim
[05:05 - 05:07] Ele chega bagunçado
[05:07 - 05:09] Então assim, vai muito da equipe, pessoal
[05:09 - 05:10] Vai muito do programador ali
[05:10 - 05:13] Vai muito da galera que está desenvolvendo o sistema
[05:13 - 05:15] Se atentar a isso, tá gente?
[05:15 - 05:16] Então a gente percebe que
[05:16 - 05:18] Nem toda empresa segue, tá gente?
[05:18 - 05:20] Existe padrão para API
[05:20 - 05:21] Não existe padrão para webhook
[05:21 - 05:24] As empresas que são um pouco mais
[05:24 - 05:26] Focadas em equipe técnica
[05:26 - 05:27] Que já tem lá um líder técnico
[05:27 - 05:29] Já tem um cara que é mais
[05:29 - 05:31] O nerdzinho lá da turma
[05:31 - 05:33] Esse cara na reunião ali
[05:33 - 05:33] No sprint
[05:33 - 05:34] Falou assim
[05:34 - 05:35] Ô, vamos fazer igual
[05:35 - 05:38] Então vamos pegar a mesma chamadinha
[05:38 - 05:39] Aqui da API
[05:39 - 05:40] Vamos colocar do mesmo jeitinho
[05:40 - 05:40] No webhook
[05:40 - 05:42] Para o cara poder receber igual lá
[05:42 - 05:43] Esse cara aí, pessoal
[05:43 - 05:44] Se você vê ele na rua
[05:44 - 05:46] Dá um abraço nele
[05:46 - 05:46] Final de ano
[05:46 - 05:48] Com o panetone para ele
[05:48 - 05:48] Você falou
[05:48 - 05:49] Obrigado aí, cara
[05:49 - 05:50] Toda vez que você vê ele na rua
[05:50 - 05:51] Valeu lá, tá cara
[05:51 - 05:51] Você me quebrou
[05:51 - 05:52] Você me eliminou
[05:52 - 05:53] Um monte de etapa
[05:53 - 05:54] Aqui no NETN
[05:54 - 05:56] Para poder trabalhar com seus dados, tá bom?
[05:57 - 05:58] Mas não são todas as empresas
[05:58 - 05:59] Que são assim, pessoal
[05:59 - 06:00] Infelizmente, tá?
[06:00 - 06:01] O Maltico obedece isso
[06:01 - 06:03] Vários sistemas obedecem isso, tá?
[06:03 - 06:04] Mas nem todos, tá bom?
[06:05 - 06:06] Esse caso aqui, pessoal
[06:06 - 06:07] Eu peguei esse caso aqui
[06:07 - 06:08] Porque ele é um caso interessante
[06:08 - 06:10] Porque de todas as APIs
[06:10 - 06:11] Que eu trabalhei até hoje
[06:11 - 06:12] O da Trey
[06:12 - 06:14] É a primeira que vem em português
[06:14 - 06:15] Para mim
[06:15 - 06:17] É muito, muito, muito comum, pessoal
[06:17 - 06:19] Você trabalhar com APIs
[06:19 - 06:20] Ou com webhooks
[06:20 - 06:21] Que enviem para vocês
[06:21 - 06:23] Informações em inglês
[06:23 - 06:23] Tá?
[06:23 - 06:24] Então aqui
[06:24 - 06:25] Os nomes dos campos
[06:25 - 06:26] Estão em português
[06:26 - 06:27] A Trey até hoje
[06:27 - 06:28] Foi a única que eu trabalhei
[06:28 - 06:28] Que é assim
[06:28 - 06:30] É claro que com certeza
[06:30 - 06:31] É uma opção de negócio deles
[06:31 - 06:32] Porque é uma loja
[06:32 - 06:33] Voltada para o Brasil
[06:33 - 06:35] Então faz sentido
[06:35 - 06:36] A camada dele
[06:36 - 06:38] De ser em português
[06:38 - 06:39] Para e pensa, pessoal
[06:39 - 06:40] O programador
[06:40 - 06:41] Ele escreve o código
[06:41 - 06:42] E em inglês
[06:42 - 06:43] Então o programador
[06:43 - 06:44] Escreve um if
[06:44 - 06:46] É uma palavra em inglês
[06:46 - 06:47] Então para o programador
[06:47 - 06:49] Trabalhar com nomes em inglês
[06:49 - 06:50] Tá ok
[06:50 - 06:52] Mas vamos pensar no cara no code
[06:52 - 06:53] Vamos pensar, pessoal
[06:53 - 06:54] Nessa geração aí
[06:54 - 06:55] Que está chegando agora
[06:55 - 06:56] Vocês aí que estão fazendo esse curso
[06:56 - 06:58] Que não são programadores
[06:58 - 07:00] Mas estão lidando com uma API
[07:00 - 07:01] Para o programador
[07:01 - 07:02] É muito legal ver isso daí
[07:02 - 07:03] Porque até então
[07:03 - 07:04] Era um item restrito
[07:04 - 07:06] A programador
[07:06 - 07:06] A API
[07:06 - 07:07] A coisa do programador
[07:07 - 07:08] Hoje não
[07:08 - 07:09] Hoje o não programador
[07:09 - 07:11] Consegue manipular uma API
[07:11 - 07:12] Então pensa, pessoal
[07:12 - 07:14] Um cara que nunca trabalhou muito com isso
[07:14 - 07:15] Ele talvez está começando
[07:15 - 07:15] Está iniciante
[07:15 - 07:17] Ele poder pegar as informações
[07:17 - 07:18] Em português
[07:18 - 07:19] É maravilhoso para ele
[07:19 - 07:21] Porque ele já está no idioma dele
[07:21 - 07:22] Está mais fácil de entender aqui
[07:22 - 07:24] Então eu achei legal
[07:24 - 07:25] Essa abordagem
[07:25 - 07:26] Da trade
[07:26 - 07:27] Ter essa
[07:27 - 07:29] API em português
[07:29 - 07:29] Mas
[07:29 - 07:31] É um caso muito fora da curva
[07:31 - 07:31] Tá gente
[07:31 - 07:32] Vocês
[07:32 - 07:33] 99% que vocês vão lidar aí
[07:33 - 07:35] Vai estar em inglês
[07:35 - 07:35] Tá
[07:35 - 07:36] Então eu coloquei aqui
[07:36 - 07:37] Pessoal
[07:37 - 07:38] Coloquei aqui os meus
[07:38 - 07:40] Os dados de exemplo
[07:40 - 07:40] Tá
[07:40 - 07:41] De novo
[07:41 - 07:41] Tá gente
[07:41 - 07:42] Isso aqui
[07:42 - 07:44] É uma coisa que vocês
[07:44 - 07:45] Vão ter que aprender a trabalhar
[07:45 - 07:46] Tá
[07:46 - 07:47] Não existe, pessoal
[07:47 - 07:48] Assim
[07:48 - 07:50] Eu não gosto
[07:50 - 07:50] Eu não recomendo
[07:50 - 07:51] Eu não ensino assim
[07:51 - 07:52] Tá
[07:52 - 07:52] Luiz
[07:52 - 07:53] Quer dizer então
[07:53 - 07:54] Que toda vez que eu for testar
[07:54 - 07:54] Esse workflow
[07:54 - 07:55] Eu vou ter que ir na trade
[07:55 - 07:56] Criar um pedido
[07:56 - 07:57] Ah não, cara
[07:57 - 07:58] O Anetine já resolveu
[07:58 - 08:00] Para vocês com esse lapizinho aqui
[08:00 - 08:01] De vocês poderem pegar
[08:01 - 08:02] O payload que vai vir
[08:02 - 08:02] E colocar aqui
[08:02 - 08:04] Eu não preciso ficar mais
[08:04 - 08:06] Criando pedido na trade
[08:06 - 08:07] Para poder testar o meu workflow
[08:07 - 08:09] Não faça isso, tá pessoal
[08:09 - 08:10] Fica ruim pro caramba
[08:10 - 08:11] Trabalhar assim
[08:11 - 08:12] Suja o banco de dados
[08:12 - 08:13] Tem cliente
[08:13 - 08:14] Que tem banco em produção
[08:14 - 08:15] Que vocês não vão poder
[08:15 - 08:16] Ficar mexendo assim
[08:16 - 08:18] Então já cria esse hábito
[08:18 - 08:19] Aqui no começo do curso
[08:19 - 08:20] De
[08:20 - 08:21] Vai montar um workflow
[08:21 - 08:23] Pega a informação
[08:23 - 08:24] Que é a informação inicial dele
[08:24 - 08:26] Que pode ser um webhook
[08:26 - 08:28] Pode ser algum outro tipo de node
[08:28 - 08:29] Que vai receber informação
[08:29 - 08:30] Já vem aqui
[08:30 - 08:31] E já cola um exemplo
[08:31 - 08:33] Já cola como é que vai vir
[08:33 - 08:33] Essa informação
[08:33 - 08:35] Pega lá um pedido do Hotmart
[08:35 - 08:36] Vem aqui
[08:36 - 08:36] Coloca aqui
[08:36 - 08:37] Não precisa ficar
[08:37 - 08:38] Tudo da hora criando, tá gente?
[08:39 - 08:40] Porque vai mais atrapalhar vocês
[08:40 - 08:42] Do que ajudar, tá bom?
[08:42 - 08:43] Então já tem aqui
[08:43 - 08:43] Então já tem aqui minha informação
[08:43 - 08:45] E eu vou usar aqui pessoal
[08:45 - 08:45] Um node
[08:45 - 08:48] Que eu gosto de utilizar
[08:48 - 08:49] Esse node
[08:49 - 08:50] Que é o node 7
[08:50 - 08:52] Pode ver pessoal
[08:52 - 08:53] Que esse node 7
[08:53 - 08:56] O 7 é o antigo nome dele
[08:56 - 08:57] Era só 7
[08:57 - 08:58] Hoje ele ficou
[08:58 - 08:59] Editar campos
[08:59 - 09:00] Edit fields
[09:00 - 09:01] Esse daqui pessoal
[09:01 - 09:03] É o nosso normalizador
[09:03 - 09:04] Do NHN
[09:04 - 09:06] Então esse node aqui
[09:06 - 09:07] Que é esse lapisinho
[09:07 - 09:08] Ele é o cara
[09:08 - 09:09] Que eu vou utilizar
[09:09 - 09:11] Para aplicar
[09:11 - 09:12] As minhas regras
[09:12 - 09:12] De normalização
[09:12 - 09:14] Através dele pessoal
[09:14 - 09:15] Eu vou pegar
[09:15 - 09:16] Todo esse input
[09:16 - 09:16] Aqui
[09:16 - 09:18] E eu vou montar
[09:18 - 09:19] O output
[09:19 - 09:20] Do meu modo
[09:20 - 09:22] Isso que é importante
[09:22 - 09:23] Que vocês entendam
[09:23 - 09:24] Então ele vai ser
[09:24 - 09:25] Essa conversão
[09:25 - 09:26] Luiz
[09:26 - 09:27] Aqui na empresa
[09:27 - 09:28] Nós temos um padrão
[09:28 - 09:29] Aqui de desenvolvimento
[09:29 - 09:31] E o meu líder técnico
[09:31 - 09:31] Aqui
[09:31 - 09:32] Ele cobra muito
[09:32 - 09:33] Que tudo
[09:33 - 09:34] Tudo tem que ser em inglês
[09:34 - 09:36] Então você vai utilizar
[09:36 - 09:37] O node code
[09:37 - 09:38] E boa sorte
[09:38 - 09:38] Aí
[09:38 - 09:39] Para poder renomear
[09:39 - 09:40] Todos os campos
[09:40 - 09:41] Aqui para inglês
[09:41 - 09:43] Então assim
[09:43 - 09:43] Alguém vai ter que fazer
[09:43 - 09:44] Serviço pessoal
[09:44 - 09:45] Alguém vai ter que fazer
[09:45 - 09:45] Isso daí
[09:45 - 09:47] Geralmente
[09:47 - 09:48] Vai pegar um estagiário
[09:48 - 09:48] Vai pegar alguém
[09:48 - 09:49] Para poder fazer isso daí
[09:49 - 09:51] Mas dando só um exemplo
[09:51 - 09:52] De absurdo
[09:52 - 09:53] Mas é essa a ideia
[09:53 - 09:54] Então aqui pessoal
[09:54 - 09:55] Como é que funciona
[09:55 - 09:56] Vocês vão vir aqui
[09:56 - 09:57] Ele tem dois modos
[09:57 - 09:58] De trabalhar
[09:58 - 09:59] O modo manual
[09:59 - 10:00] E o modo JSON
[10:00 - 10:02] Está vendo aqui
[10:02 - 10:04] No modo JSON
[10:04 - 10:04] Pessoal
[10:04 - 10:05] Eu não gosto muito de utilizar
[10:05 - 10:07] Porque eu acho que ele é muito contra mão
[10:07 - 10:09] A ideia de eu ter um editor visual
[10:09 - 10:11] É para que eu não tenha que rodar
[10:11 - 10:12] Esse JSON aqui
[10:12 - 10:14] Mas caso você queira
[10:14 - 10:14] Beleza
[10:14 - 10:15] Você é livre
[10:15 - 10:15] Para poder fazer isso
[10:15 - 10:16] Está bom
[10:16 - 10:17] Mas vamos dizer assim
[10:17 - 10:18] A produtividade
[10:18 - 10:19] Que você vai ter aqui
[10:19 - 10:20] É bem maior
[10:20 - 10:22] Do que o que você vai ter aqui
[10:22 - 10:23] A não ser que você realmente
[10:23 - 10:24] Queira montar algo
[10:24 - 10:25] Muito cabeludo
[10:25 - 10:26] Aí beleza
[10:26 - 10:28] Mas no dia a dia
[10:28 - 10:29] Para quem está começando
[10:29 - 10:32] Para quem está dando seus primeiros passos
[10:32 - 10:34] Eu não acho que seria legal
[10:34 - 10:35] Você gastar o seu tempo
[10:35 - 10:36] Sua energia com isso daqui não
[10:36 - 10:38] Isso aqui mais para frente
[10:38 - 10:39] Você vai pegar
[10:39 - 10:40] E você vai ver
[10:40 - 10:41] Até que está aqui
[10:41 - 10:42] Para situações muito
[10:42 - 10:44] Muito específicas
[10:44 - 10:45] Porque é muito trabalhoso
[10:45 - 10:45] Fazer assim
[10:45 - 10:46] Vem aqui
[10:46 - 10:48] E faz desse modo
[10:48 - 10:49] Que vai ser mais prático
[10:49 - 10:50] Então como é que funciona
[10:50 - 10:50] Pessoal
[10:50 - 10:52] Se eu rodar aqui ele
[10:52 - 10:53] Só apertar aqui o teste
[10:53 - 10:54] Olha que interessante
[10:54 - 10:55] Que é esse node aqui
[10:55 - 10:56] Pessoal
[10:56 - 10:57] Entrou
[10:57 - 10:59] Vários campos aqui
[10:59 - 11:00] E não saiu nenhum
[11:00 - 11:01] Por que?
[11:01 - 11:02] Porque eu não mapeei nada
[11:02 - 11:04] O comportamento padrão dele
[11:04 - 11:05] Pessoal
[11:05 - 11:07] É só passar para o output
[11:07 - 11:09] O que eu defini aqui
[11:09 - 11:10] Nesse meinho aqui
[11:10 - 11:12] Então se eu vier agora
[11:12 - 11:13] Que não é de field
[11:13 - 11:14] Por exemplo pessoal
[11:14 - 11:16] Nesse payload aqui
[11:16 - 11:17] Da
[11:17 - 11:18] Da Trey
[11:18 - 11:20] O número do pedido
[11:20 - 11:21] É o campo número
[11:21 - 11:23] Então beleza
[11:23 - 11:24] Em português pessoal
[11:24 - 11:25] Faz muito sentido
[11:25 - 11:27] Qualquer outro sistema
[11:27 - 11:29] Que você for utilizar
[11:29 - 11:29] Pessoal
[11:29 - 11:30] Vai se chamar
[11:30 - 11:30] ID
[11:30 - 11:31] ID
[11:31 - 11:34] É o padrão da maioria
[11:34 - 11:35] O Commerce te manda um ID
[11:35 - 11:37] O Hotmart te manda
[11:37 - 11:38] Um outro código lá
[11:38 - 11:38] Então
[11:38 - 11:39] Luiz
[11:39 - 11:40] Eu queria pegar esse número aqui
[11:40 - 11:41] Cara
[11:41 - 11:42] E eu queria
[11:42 - 11:43] Arrastar ele aqui
[11:43 - 11:45] E converter ele
[11:45 - 11:47] Para ID
[11:47 - 11:49] Então ele vai chamar ID
[11:49 - 11:51] Pessoal
[11:51 - 11:52] O que acontece aqui?
[11:53 - 11:54] O que vai acontecer aqui?
[11:55 - 11:56] O NHN
[11:56 - 11:57] Ele não vai fazer a conversão
[11:57 - 11:58] Para mim
[11:58 - 11:59] Pode ver que tem
[11:59 - 11:59] Esse A
[11:59 - 12:00] Também nesse A
[12:00 - 12:01] Que tem aqui
[12:01 - 12:02] Nesse número
[12:02 - 12:03] No meu número
[12:03 - 12:04] Eu vou deixar ele como
[12:04 - 12:04] Número mesmo
[12:04 - 12:05] Para ficar mais fácil
[12:05 - 12:06] Para vocês entenderem
[12:06 - 12:06] Que esse processo
[12:06 - 12:07] Então eu vou pôr
[12:07 - 12:08] Como número mesmo aqui
[12:08 - 12:09] Então
[12:09 - 12:10] Olha só
[12:10 - 12:11] Esse número
[12:11 - 12:12] Ele é um número
[12:12 - 12:12] Pessoal
[12:12 - 12:13] Ele não é um texto
[12:13 - 12:14] E a Trame
[12:14 - 12:16] Mandou ele como texto
[12:16 - 12:17] Se eu venho aqui
[12:17 - 12:17] Nesse node
[12:17 - 12:19] Então eu arrastei
[12:19 - 12:20] Esse campo para cá
[12:20 - 12:21] Eu coloquei o valor aqui
[12:21 - 12:23] Ele saiu no meu output
[12:23 - 12:24] Como texto
[12:24 - 12:25] Como texto ainda
[12:25 - 12:26] Você pode vir aqui
[12:26 - 12:27] Tem esse A
[12:27 - 12:27] Aqui
[12:27 - 12:29] No NHN pessoal
[12:29 - 12:29] O A
[12:29 - 12:30] Esse símbolo
[12:30 - 12:31] Desse A
[12:31 - 12:32] É um texto
[12:32 - 12:33] A cerquilha
[12:33 - 12:34] Que é a hashtag
[12:34 - 12:34] É um número
[12:34 - 12:36] Esse checkbox
[12:36 - 12:37] É um boleano
[12:37 - 12:38] Essa listinha
[12:38 - 12:39] É um array
[12:39 - 12:40] E essa caixinha
[12:40 - 12:41] É um objeto
[12:41 - 12:42] Então se vocês
[12:42 - 12:43] Vem aqui no esquema
[12:43 - 12:44] Olha só o esquema
[12:44 - 12:44] Está tudo A
[12:44 - 12:45] Aqui
[12:45 - 12:45] Tudo A
[12:45 - 12:46] Pode ver
[12:46 - 12:47] Encontrou um objeto
[12:47 - 12:49] É o quadradinho
[12:49 - 12:49] Ali
[12:49 - 12:51] Então você pode vir aqui
[12:51 - 12:51] Que tem quadradinho
[12:51 - 12:52] Do objeto
[12:52 - 12:52] Aqui
[12:52 - 12:53] Encontrou uma lista
[12:53 - 12:54] Que é o itens
[12:54 - 12:54] Olha lá
[12:54 - 12:56] É o símbolozinho
[12:56 - 12:57] Da lista
[12:57 - 12:58] Então é um padrão visual
[12:58 - 12:59] Que eles estão começando
[12:59 - 13:00] A adotar
[13:00 - 13:00] Tá bom pessoal
[13:00 - 13:02] Quem está chegando novo
[13:02 - 13:02] Aqui no NHN
[13:02 - 13:03] Já vai se acostumar com isso
[13:03 - 13:05] Mas para quem é mais antigo
[13:05 - 13:06] Não tinha isso daqui
[13:06 - 13:07] Isso aqui é um recurso
[13:07 - 13:09] Teoricamente recente
[13:09 - 13:10] No NHN
[13:10 - 13:11] Se eu venho aqui pessoal
[13:11 - 13:12] E coloco um número
[13:12 - 13:14] O NHN vai fazer a conversão
[13:14 - 13:14] Para mim
[13:14 - 13:15] Então pode ver
[13:15 - 13:16] Ele foi para lá
[13:16 - 13:17] Ele ficou verdinho
[13:17 - 13:18] Que é o que mostra
[13:18 - 13:18] Que ele é um número
[13:18 - 13:19] E não tem mais as aspas
[13:19 - 13:21] Então eu peguei
[13:21 - 13:22] Esse campo número
[13:22 - 13:23] Que está como texto
[13:23 - 13:25] Eu mantive o nome dele
[13:25 - 13:26] Vim aqui
[13:26 - 13:27] Mantive o nome dele
[13:27 - 13:28] E converti ele
[13:28 - 13:29] Para número
[13:29 - 13:30] Isso daqui pessoal
[13:30 - 13:32] Alguém vai ter que fazer
[13:32 - 13:33] Esse trabalho
[13:33 - 13:35] De mover para frente
[13:35 - 13:36] Tudo que você precisa
[13:36 - 13:37] Então pode ver
[13:37 - 13:39] De todos esses campos aqui
[13:39 - 13:40] Eu só quero o ID
[13:40 - 13:42] Eu quero o campo data
[13:42 - 13:44] Olha lá
[13:44 - 13:45] Eu vou arrastar aqui
[13:45 - 13:45] O campo data
[13:45 - 13:47] O campo data pessoal
[13:47 - 13:48] No Javascript
[13:48 - 13:49] Você vai trabalhar
[13:49 - 13:50] Com a data
[13:50 - 13:51] Como um texto mesmo
[13:51 - 13:52] É só quando você
[13:52 - 13:54] For fazer alguma operação
[13:54 - 13:54] Com ela
[13:54 - 13:56] Que você transforma ela
[13:56 - 13:57] Num objeto data
[13:57 - 13:58] Mas no Javascript
[13:58 - 13:59] Você vai sempre trabalhar
[13:59 - 13:59] Com data
[13:59 - 14:00] Como data mesmo
[14:00 - 14:01] Ele é data
[14:01 - 14:02] Como uma string mesmo
[14:02 - 14:04] Eu quero aqui
[14:04 - 14:04] Eu quero aqui
[14:04 - 14:04] Por exemplo
[14:04 - 14:06] O total da venda
[14:06 - 14:07] Opa
[14:07 - 14:09] Total venda
[14:09 - 14:11] Total venda pessoal
[14:11 - 14:11] Olha só
[14:11 - 14:12] Está como texto
[14:12 - 14:13] Vou vir aqui
[14:13 - 14:15] E vou pôr number
[14:15 - 14:16] Olha lá
[14:16 - 14:18] Total da venda
[14:18 - 14:19] É 171
[14:19 - 14:19] Aqui nesse
[14:19 - 14:22] Então assim
[14:22 - 14:23] O total da venda
[14:23 - 14:23] Vai vir assim
[14:23 - 14:25] Então pode ver
[14:25 - 14:26] Eu já fiz aqui
[14:26 - 14:26] Pessoal
[14:26 - 14:27] Eu quero pegar
[14:27 - 14:27] Também aqui
[14:27 - 14:29] O e-mail
[14:29 - 14:30] Então eu quero pegar
[14:30 - 14:31] O e-mail
[14:31 - 14:33] Do cliente
[14:33 - 14:33] Que está aqui
[14:33 - 14:34] No objeto cliente
[14:34 - 14:36] Cadê o e-mail
[14:36 - 14:36] Aqui
[14:36 - 14:38] Olha lá
[14:38 - 14:38] E-mail
[14:38 - 14:39] Eu vou arrastar
[14:39 - 14:40] Para cá
[14:40 - 14:42] O e-mail
[14:42 - 14:43] Vou manter como string
[14:43 - 14:45] O que mais tem aqui
[14:45 - 14:46] De informação interessante
[14:46 - 14:47] O celular
[14:47 - 14:48] O telefone
[14:48 - 14:54] Eu vou arrastar aqui
[14:54 - 14:55] O celular também
[14:55 - 14:56] Pessoal
[14:56 - 14:56] Isso daqui
[14:56 - 14:58] É o básico
[14:58 - 14:59] Do básico
[14:59 - 14:59] Do básico
[14:59 - 15:01] De uma normalização
[15:01 - 15:03] Então eu só extraí
[15:03 - 15:04] As informações ali
[15:04 - 15:05] Que eu quero
[15:05 - 15:07] Eu converti elas
[15:07 - 15:08] Para o tipo adequado
[15:08 - 15:09] Por que pessoal
[15:09 - 15:11] Porque enquanto ele é um número
[15:11 - 15:12] Eu vou poder aplicar
[15:12 - 15:14] Algumas funções nele
[15:14 - 15:14] De número
[15:14 - 15:16] Verificar se ele é par ou é ímpar
[15:16 - 15:17] Eu vou poder fazer
[15:17 - 15:17] Uma
[15:17 - 15:18] Uma
[15:18 - 15:21] Bifurcação ali
[15:21 - 15:22] Se ele é maior ou menor
[15:22 - 15:23] Tá
[15:23 - 15:24] Então assim
[15:24 - 15:24] O texto
[15:24 - 15:26] Eu vou ter outras regras
[15:26 - 15:26] A data
[15:26 - 15:28] Eu vou ter outras regras
[15:28 - 15:29] Que eu posso fazer com ela
[15:29 - 15:30] Objeto
[15:30 - 15:30] Lista
[15:30 - 15:31] A gente vai ver tudo isso aí
[15:31 - 15:33] Nesse curso ainda
[15:33 - 15:35] Então é muito importante
[15:35 - 15:36] Você tipar os dados
[15:36 - 15:38] A primeira coisa que você faz
[15:38 - 15:39] É limpar isso daqui
[15:39 - 15:40] Então eu não preciso
[15:40 - 15:41] De todos esses dados aqui
[15:41 - 15:43] Nesse workflow
[15:43 - 15:44] Eu não preciso desses dados
[15:44 - 15:45] Então ele chegou
[15:45 - 15:46] Para mim
[15:46 - 15:47] Então esse nude aqui
[15:47 - 15:49] Está mais carregadão
[15:49 - 15:49] Vamos dizer assim
[15:49 - 15:51] Esse daqui já não está mais
[15:51 - 15:52] Daqui para frente
[15:52 - 15:53] Pessoal
[15:53 - 15:54] Só vai passar
[15:54 - 15:55] O que eu defini
[15:55 - 15:56] Aqui nesse set
[15:56 - 15:58] 1, 2, 3, 4, 5 campos
[15:58 - 15:59] São esses 5 campos
[15:59 - 15:59] Que eu vou enviar
[15:59 - 16:00] Para o meu Malti
[16:00 - 16:01] Que eu vou enviar
[16:01 - 16:02] Para o meu HubSpot
[16:02 - 16:03] Para o meu CRM
[16:03 - 16:04] Eu vou mandar um e-mail
[16:04 - 16:04] Para o cara
[16:04 - 16:06] Para de boas-vindas
[16:06 - 16:07] Eu vou mandar uma mensagem
[16:07 - 16:07] De whatsapp
[16:07 - 16:08] Para ele
[16:08 - 16:09] Olha o seu pedido
[16:09 - 16:10] Aqui no 301
[16:10 - 16:11] Foi recebido
[16:11 - 16:12] Então pessoal
[16:12 - 16:13] Geralmente você
[16:13 - 16:15] Aqui você já cria uma barreira
[16:15 - 16:15] Para achar
[16:15 - 16:16] Eu só quero
[16:16 - 16:17] Essas informações aqui
[16:17 - 16:19] Então esse aqui
[16:19 - 16:20] É o primeiro nível
[16:20 - 16:22] De normalização
[16:22 - 16:22] Tá pessoal
[16:22 - 16:24] O segundo nível
[16:24 - 16:25] De normalização
[16:25 - 16:26] É o seguinte
[16:26 - 16:27] Infelizmente pessoal
[16:27 - 16:28] Aqui nesse node
[16:28 - 16:30] A gente não tem
[16:30 - 16:31] Uma opção dele
[16:31 - 16:32] De renomear
[16:32 - 16:33] Daqui a pouco
[16:33 - 16:33] A gente vai ver
[16:33 - 16:34] Um node
[16:34 - 16:35] Que faz o rename
[16:35 - 16:37] Mas aqui é o seguinte
[16:37 - 16:37] Pessoal
[16:37 - 16:38] Nesse node aqui
[16:38 - 16:39] Eu vou ter
[16:39 - 16:40] Algumas opções
[16:40 - 16:41] Interessantes
[16:41 - 16:41] Aqui
[16:41 - 16:43] Uma delas pessoal
[16:43 - 16:44] É o dot notation
[16:44 - 16:45] Que ele é
[16:45 - 16:46] Habilitado por padrão
[16:46 - 16:48] No javascript
[16:48 - 16:48] Dot notation
[16:48 - 16:50] É eu poder fazer o seguinte
[16:50 - 16:52] Reparem pessoal
[16:52 - 16:53] Que esses meus
[16:53 - 16:54] Esses dados aqui
[16:54 - 16:55] Eles estão todos
[16:55 - 16:57] Na raiz do objeto
[16:57 - 16:57] Certo
[16:57 - 16:59] Vamos supor
[16:59 - 17:00] Que você fala assim
[17:00 - 17:00] Luiz
[17:00 - 17:01] Mas cara
[17:01 - 17:02] Eu quero fazer o seguinte
[17:02 - 17:04] Eu não quero deixar
[17:04 - 17:05] Desse modo aqui
[17:05 - 17:06] Eu quero criar
[17:06 - 17:07] Um objeto mais trabalhado
[17:07 - 17:08] Então eu quero criar
[17:08 - 17:10] Um objeto chamado pedido
[17:10 - 17:12] Dentro do objeto pedido
[17:12 - 17:13] Eu quero ter
[17:13 - 17:14] Número, data
[17:14 - 17:14] E total de venda
[17:14 - 17:16] E dentro do objeto cliente
[17:16 - 17:18] Eu quero ter e-mail celular
[17:18 - 17:19] Eu não quero
[17:19 - 17:20] Deixar ele assim
[17:20 - 17:20] Pessoal
[17:20 - 17:21] Isso aqui é o seguinte
[17:21 - 17:21] Pessoal
[17:21 - 17:23] Nesse mundo da programação
[17:23 - 17:23] A gente tenta
[17:23 - 17:25] Separar os papéis mesmo
[17:25 - 17:27] Então eu particularmente
[17:27 - 17:28] Gosto de trabalhar
[17:28 - 17:29] Com ele assim
[17:29 - 17:30] A gente chama ele de flat
[17:30 - 17:32] Você vai aplicar um flat
[17:32 - 17:33] Você vai deixar tudo isso
[17:33 - 17:34] Na raiz
[17:34 - 17:34] Eu Luiz
[17:34 - 17:35] Gosto de trabalhar assim
[17:35 - 17:37] Mas eu entendo pessoal
[17:37 - 17:38] Que o padrão do mercado
[17:38 - 17:40] Geralmente não pede isso
[17:40 - 17:41] O padrão do mercado
[17:41 - 17:41] Pede que você
[17:41 - 17:43] Distribua as informações
[17:43 - 17:44] Corretamente
[17:44 - 17:46] Para não gerar dúvida
[17:46 - 17:47] Vamos supor pessoal
[17:47 - 17:49] E sempre tem aquele cara
[17:49 - 17:49] Na equipe
[17:49 - 17:49] Que fala assim
[17:49 - 17:51] Esse número aqui
[17:51 - 17:53] É o número do pedido
[17:53 - 17:54] Ou é o número
[17:54 - 17:55] Da casa do cara
[17:55 - 17:56] Para não gerar
[17:56 - 17:57] Esse tipo de dúvida
[17:57 - 17:58] É um campo
[17:58 - 17:59] Que ele é mais ambíguo
[17:59 - 17:59] Sabe
[17:59 - 18:00] Você fala assim
[18:00 - 18:02] Esse campo aqui
[18:02 - 18:03] Ele é do cliente
[18:03 - 18:04] Ou ele é do pedido
[18:04 - 18:04] Então
[18:04 - 18:06] O padrão do mercado
[18:06 - 18:07] Pessoal
[18:07 - 18:08] Não é você utilizar
[18:08 - 18:09] Tudo na raiz
[18:09 - 18:09] Assim ó
[18:09 - 18:11] Que é para nunca
[18:11 - 18:11] Gerar dúvida
[18:11 - 18:13] Então olha que legal
[18:13 - 18:14] Pessoal
[18:14 - 18:15] O que faz o dot notation
[18:15 - 18:16] Aqui no nome do campo
[18:16 - 18:17] Eu posso vir aqui
[18:17 - 18:18] E escrever
[18:18 - 18:18] Pedido
[18:18 - 18:19] Ponto
[18:19 - 18:20] Número
[18:20 - 18:22] Se eu rodar agora
[18:22 - 18:23] Ele vai criar um objeto
[18:23 - 18:24] Pedido para mim
[18:24 - 18:25] E vai pôr o número
[18:25 - 18:26] Dentro dele
[18:26 - 18:27] Eu posso vir aqui
[18:27 - 18:27] E pôr
[18:27 - 18:28] Pedido
[18:28 - 18:29] Ponto data
[18:29 - 18:31] Pedido
[18:31 - 18:34] Ponto
[18:34 - 18:35] Total venda
[18:35 - 18:36] Então olha que legal
[18:36 - 18:37] Ele criou
[18:37 - 18:38] Eu criei aqui
[18:38 - 18:39] Um objeto pedido
[18:39 - 18:41] As informações do pedido
[18:41 - 18:41] Estão aqui dentro
[18:41 - 18:42] Número
[18:42 - 18:42] Data
[18:42 - 18:43] Então aqui pessoal
[18:43 - 18:46] Não tem mais como ficar ambíguo
[18:46 - 18:48] Então eu tenho aqui
[18:48 - 18:50] O número do pedido
[18:50 - 18:51] A data do pedido
[18:51 - 18:53] E o total de venda do pedido
[18:53 - 18:55] Para ficar bem claro
[18:55 - 18:56] Bem simples
[18:56 - 18:57] Bem fácil de entender
[18:57 - 18:58] Bem legível
[18:58 - 19:00] E aqui eu vou pôr cliente
[19:00 - 19:01] Cliente
[19:01 - 19:02] Ponto
[19:02 - 19:02] E-mail
[19:02 - 19:04] Cliente
[19:04 - 19:05] Ponto
[19:05 - 19:05] Celular
[19:05 - 19:07] Olha lá
[19:07 - 19:08] Então beleza
[19:08 - 19:09] Agora eu tenho aqui
[19:09 - 19:09] O meu objeto
[19:09 - 19:11] O meu item
[19:11 - 19:13] Ele tem dois objetos
[19:13 - 19:14] Dentro dele
[19:14 - 19:15] Que um é o pedido
[19:15 - 19:15] Um é o cliente
[19:15 - 19:17] E cada objeto tem as suas propriedades
[19:17 - 19:18] Os seus campos aqui
[19:18 - 19:19] Então o cliente tem
[19:19 - 19:20] E-mail e celular
[19:20 - 19:21] Eu posso vir aqui
[19:21 - 19:22] Por exemplo
[19:22 - 19:22] E colocar
[19:22 - 19:24] Cliente
[19:24 - 19:26] Ponto nome
[19:26 - 19:27] E eu posso arrastar
[19:27 - 19:28] Aqui o nome do cliente
[19:28 - 19:28] Também
[19:28 - 19:31] João José da Silva
[19:31 - 19:33] Eu vou arrastar aqui
[19:33 - 19:34] O nome do João José da Silva
[19:34 - 19:36] Para dentro do objeto cliente
[19:36 - 19:36] Então
[19:36 - 19:38] Isso aqui pessoal
[19:38 - 19:39] É a segunda camada
[19:39 - 19:40] De normalização
[19:40 - 19:41] A primeira
[19:41 - 19:42] É você eliminar
[19:42 - 19:43] Tudo que tem ali
[19:43 - 19:44] E nessa
[19:44 - 19:45] Você já
[19:45 - 19:46] Fazer uma tipagem
[19:46 - 19:47] Nessa de eliminar
[19:47 - 19:48] Você já elimina
[19:48 - 19:49] E já tipa
[19:49 - 19:50] E a segunda camada
[19:50 - 19:51] É essa
[19:51 - 19:52] É você organizar
[19:52 - 19:53] Luiz
[19:53 - 19:55] Eu sou obrigado a organizar
[19:55 - 19:55] Pessoal
[19:55 - 19:56] Desse processo aqui
[19:56 - 19:59] Eu colocaria como obrigatório
[19:59 - 20:00] Vocês fazerem
[20:00 - 20:01] A tipagem
[20:01 - 20:03] Esse segundo processo aqui
[20:03 - 20:04] Que é de separar a informação
[20:04 - 20:05] Para ficar mais claro
[20:05 - 20:07] Não é obrigatório
[20:07 - 20:08] Mas é altamente recomendado
[20:08 - 20:10] Você consegue viver
[20:10 - 20:11] E ser isso daqui
[20:11 - 20:11] Tá pessoal
[20:11 - 20:13] Mas você vive mais fácil
[20:13 - 20:13] Com isso
[20:13 - 20:14] Tá bom
[20:14 - 20:15] Então assim
[20:15 - 20:15] É uma maneira
[20:15 - 20:16] Que você tem
[20:16 - 20:17] De organizar
[20:17 - 20:17] Um pouco mais
[20:17 - 20:18] Os seus dados
[20:18 - 20:19] Tá
[20:19 - 20:20] E a partir disso
[20:20 - 20:21] Você continua
[20:21 - 20:22] O seu workflow
[20:22 - 20:23] Então esse próximo
[20:23 - 20:24] Esse próximo node
[20:24 - 20:25] Aqui por exemplo
[20:25 - 20:26] Deixa eu pegar o rename
[20:26 - 20:27] Aqui já
[20:27 - 20:28] Rename keys
[20:28 - 20:30] Então olha só
[20:30 - 20:30] Eu vou rodar
[20:30 - 20:31] O meu workflow
[20:31 - 20:32] Ele entrou aqui
[20:32 - 20:33] Com um monte de informação
[20:33 - 20:35] Que virou o input
[20:35 - 20:35] Aqui
[20:35 - 20:36] Saiu só
[20:36 - 20:38] Meia dúzia de campo
[20:38 - 20:39] Que entrou no próximo node
[20:39 - 20:41] Só meia dúzia de campo
[20:41 - 20:42] Você já eliminou
[20:42 - 20:43] Bastante consumo de memória
[20:43 - 20:44] Você eliminou
[20:44 - 20:46] A quantidade de informação
[20:46 - 20:46] Que está sendo salvo
[20:46 - 20:47] No seu banco
[20:47 - 20:48] Repetidamente
[20:48 - 20:49] De novo
[20:49 - 20:51] Cada node aqui
[20:51 - 20:52] É salvo no banco de dados
[20:52 - 20:54] No histórico da execução
[20:54 - 20:55] Isso aí vai ocupando espaço
[20:55 - 20:56] Então imagina
[20:56 - 20:57] Que você só quer usar
[20:57 - 20:57] O e-mail do cara
[20:57 - 20:59] E tem 10 nodes
[20:59 - 21:00] Os 10 nodes
[21:00 - 21:01] Estão com o payload inteiro
[21:01 - 21:02] Você está gastando
[21:02 - 21:02] Muito espaço
[21:02 - 21:03] No seu disco
[21:03 - 21:04] A toa
[21:04 - 21:05] Usando memória
[21:05 - 21:06] Usando CPU
[21:06 - 21:07] E também usando espaço em disco
[21:07 - 21:07] Então
[21:07 - 21:09] Eu acho que é importante
[21:09 - 21:09] Pessoal
[21:09 - 21:10] Fazer isso daqui
[21:10 - 21:10] Tá bom
[21:10 - 21:12] Então primeira etapa
[21:12 - 21:13] Tipagem
[21:13 - 21:14] Que vocês viram que é bem fácil
[21:14 - 21:16] Segunda etapa
[21:16 - 21:17] Organização
[21:17 - 21:19] Que vocês viram que é bem fácil
[21:19 - 21:19] Também
[21:19 - 21:21] Usando esse recurso
[21:21 - 21:22] Aqui do dot notation
[21:22 - 21:23] Eu marquei aqui pessoal
[21:23 - 21:24] Para fim didático
[21:24 - 21:25] Mas ele já é
[21:25 - 21:26] Por padrão
[21:26 - 21:27] Habilitar
[21:27 - 21:28] Não precisa vir aqui sempre
[21:28 - 21:29] E marcar ele
[21:29 - 21:30] Ele está ali já
[21:30 - 21:31] Ele roda normal
[21:31 - 21:31] Para o padrão
[21:31 - 21:32] No NETN
[21:32 - 21:32] Tá pessoal
[21:32 - 21:35] A terceira etapa
[21:35 - 21:36] Pessoal
[21:36 - 21:37] Que vocês vão ter aqui
[21:37 - 21:39] Nessa questão de normalização
[21:39 - 21:40] É você poder renomear
[21:40 - 21:41] As informações
[21:41 - 21:43] Deixa eu pegar um exemplo
[21:43 - 21:43] Aqui
[21:43 - 21:45] Vamos pegar aqui
[21:45 - 21:45] Vamos pegar aqui
[21:45 - 21:46] Então esse campo
[21:46 - 21:47] Número
[21:47 - 21:47] Tá bom
[21:47 - 21:48] Eu vou vir aqui
[21:48 - 21:49] Eu vou associar aqui
[21:49 - 21:50] O campo número
[21:50 - 21:51] Só para fazer um exemplo
[21:51 - 21:51] Didático
[21:51 - 21:52] Para vocês
[21:52 - 21:53] Então vai ficar um número
[21:53 - 21:53] Na raiz
[21:53 - 21:54] Aqui
[21:54 - 21:55] Então na raiz
[21:55 - 21:56] Vai ficar número
[21:56 - 21:56] Olha lá
[21:56 - 21:57] O campo número aqui
[21:57 - 21:58] E esse campo
[21:58 - 22:00] Está dentro do pedido também
[22:00 - 22:01] Só para fim didático
[22:01 - 22:02] Tá pessoal
[22:02 - 22:03] Então olha só
[22:03 - 22:04] São Luís
[22:04 - 22:06] Eu não quero usar o node 7
[22:06 - 22:07] Eu vou até
[22:07 - 22:08] Encostar aqui
[22:08 - 22:09] Esse node 7
[22:09 - 22:11] Eu não quero usar o node 7
[22:11 - 22:13] Para poder fazer
[22:13 - 22:15] Todo esse mapeamento
[22:15 - 22:16] Porque talvez
[22:16 - 22:17] Pessoal
[22:17 - 22:18] Já entrou para você
[22:18 - 22:19] A informação
[22:19 - 22:20] De uma maneira ok
[22:20 - 22:21] São Luís
[22:21 - 22:22] Beleza
[22:22 - 22:23] Até entendo
[22:23 - 22:24] Que precisa
[22:24 - 22:24] Tipar ali
[22:24 - 22:25] Informação
[22:25 - 22:26] Mas eu consigo
[22:26 - 22:26] Trabalhar com ela
[22:26 - 22:28] Sem fazer a tipagem
[22:28 - 22:29] Tá bom pessoal
[22:29 - 22:29] Mas
[22:29 - 22:31] Eu queria renomear
[22:31 - 22:32] O campo número
[22:32 - 22:33] Para id
[22:33 - 22:35] Então nesse caso
[22:35 - 22:35] Aqui pessoal
[22:35 - 22:36] Você vai ter esse node
[22:36 - 22:37] Que é o rename keys
[22:37 - 22:38] Né
[22:38 - 22:39] Esse rename keys
[22:39 - 22:40] Você vai vir aqui
[22:40 - 22:41] Ele vai perguntar
[22:41 - 22:42] Qual que é o nome atual
[22:42 - 22:43] Do campo
[22:43 - 22:44] É número
[22:44 - 22:45] Qual que é o nome
[22:45 - 22:46] Que você quer
[22:46 - 22:47] Eu quero id
[22:47 - 22:48] Então ele vai
[22:48 - 22:49] Pode vir
[22:49 - 22:50] Que ele vai remover
[22:50 - 22:50] Daqui
[22:50 - 22:50] Né
[22:50 - 22:51] Esse campo número
[22:51 - 22:53] E vai pular no finalzinho
[22:53 - 22:54] O campo id
[22:54 - 22:54] Para você
[22:54 - 22:56] Então você consegue
[22:56 - 22:57] Fazer esse
[22:57 - 22:58] Esse rename
[22:58 - 23:00] Então o set
[23:00 - 23:00] Pessoal
[23:00 - 23:01] Esse edit fields
[23:01 - 23:01] Aqui
[23:01 - 23:03] Eu consigo fazer
[23:03 - 23:04] Esse mesmo procedimento
[23:04 - 23:05] De criar ali
[23:05 - 23:06] Esse campo número
[23:06 - 23:07] Tá mas
[23:07 - 23:08] Eu já consigo fazer
[23:08 - 23:10] O renomear
[23:10 - 23:10] Já consigo fazer
[23:10 - 23:12] A mudança de tipagem
[23:12 - 23:13] E já organizo
[23:13 - 23:15] O set permite fazer isso
[23:15 - 23:16] E o rename keys
[23:16 - 23:17] Só permite que você
[23:17 - 23:18] Renomeie
[23:18 - 23:19] Luiz
[23:19 - 23:20] Quando que eu uso um
[23:20 - 23:22] Quando que eu uso outro
[23:22 - 23:22] Pessoal
[23:22 - 23:24] Geralmente você vai usar os dois
[23:24 - 23:24] Tá
[23:24 - 23:25] Então assim
[23:25 - 23:27] Eu uso bastante o rename keys
[23:27 - 23:28] Quando o payload
[23:28 - 23:30] Já chega tipado
[23:30 - 23:30] Para mim
[23:30 - 23:32] Então se já chegou tipado
[23:32 - 23:32] Para mim
[23:32 - 23:33] Os números
[23:33 - 23:34] São números
[23:34 - 23:34] Os textos
[23:34 - 23:35] São textos
[23:35 - 23:35] Arrays
[23:35 - 23:36] São array
[23:36 - 23:37] Quando já chega
[23:37 - 23:38] Informação bonitinha
[23:38 - 23:38] Para mim
[23:38 - 23:40] Eu só uso o rename keys
[23:40 - 23:42] Mas geralmente
[23:42 - 23:42] Pessoal
[23:42 - 23:43] Vai chegar bagunçado
[23:43 - 23:44] Aí eu preciso
[23:44 - 23:45] Usar o node set
[23:45 - 23:46] Então Luiz
[23:46 - 23:48] Só preciso renomear
[23:48 - 23:49] O rename keys
[23:49 - 23:50] Luiz
[23:50 - 23:51] Eu preciso modificar
[23:51 - 23:53] Aí nessa você já renomeia
[23:53 - 23:55] Você já cria um novo payload
[23:55 - 23:56] Pode ver pessoal
[23:56 - 23:57] Que o que a gente colocou
[23:57 - 23:58] Aqui nesse campo set
[23:58 - 23:59] É bem diferente
[23:59 - 24:00] Do que chegou
[24:00 - 24:01] Então esse aqui
[24:01 - 24:02] Ele tá bem diferente
[24:02 - 24:04] Aqui chegou
[24:04 - 24:04] De uma maneira
[24:04 - 24:05] Para mim
[24:05 - 24:05] E aqui
[24:05 - 24:06] Joguei de uma maneira
[24:06 - 24:07] Totalmente diferente
[24:07 - 24:08] Então o set
[24:08 - 24:10] É para esse uso
[24:10 - 24:11] Mais avançado
[24:11 - 24:12] Esse uso mais aprofundado
[24:12 - 24:13] O rename
[24:13 - 24:13] Literalmente
[24:13 - 24:13] O que acontece
[24:13 - 24:14] Você precisa trocar
[24:14 - 24:16] Um nome ou outro ali
[24:16 - 24:16] Tá bom
[24:16 - 24:18] Ainda aqui pessoal
[24:18 - 24:19] Em cima do edit fields
[24:19 - 24:20] Tem um último truque
[24:20 - 24:20] Que eu tenho que falar
[24:20 - 24:21] Para vocês sobre ele
[24:21 - 24:23] Que é bem legal também
[24:23 - 24:23] Tá
[24:23 - 24:24] Que é o seguinte
[24:24 - 24:26] Às vezes pessoal
[24:26 - 24:28] Você não quer fazer
[24:28 - 24:29] Essa normalização aqui
[24:29 - 24:32] De mudar tudo
[24:32 - 24:33] É muito drástico
[24:33 - 24:34] Você mudar tudo
[24:34 - 24:35] Tá
[24:35 - 24:35] Você fala
[24:35 - 24:36] Luiz
[24:36 - 24:36] Eu só queria
[24:36 - 24:38] Fazer um campinho
[24:38 - 24:38] Ou outro diferente
[24:38 - 24:39] Eu só queria
[24:39 - 24:41] Mexer uma coisa ou outra
[24:41 - 24:43] Então o que você pode fazer
[24:43 - 24:43] Pessoal
[24:43 - 24:45] Vamos pegar esse exemplo
[24:45 - 24:48] Desse campo número
[24:48 - 24:49] Que ele vai virar ID
[24:49 - 24:49] Tá
[24:49 - 24:51] Então o que você pode fazer
[24:51 - 24:52] Você pode chegar aqui
[24:52 - 24:54] Você pode usar o rename keys
[24:54 - 24:55] Então o rename keys
[24:55 - 24:56] Ele vai vir aqui
[24:56 - 24:57] E vai converter
[24:57 - 24:59] Aquele campo número
[24:59 - 25:00] Para ID
[25:00 - 25:01] Então você
[25:01 - 25:02] Através do rename keys
[25:02 - 25:05] Você fez essa conversão de nome
[25:05 - 25:07] E através do edit fields
[25:07 - 25:07] Aqui
[25:07 - 25:09] Você pode vir aqui
[25:09 - 25:10] E simplesmente
[25:10 - 25:12] Mudar o tipo dele
[25:12 - 25:13] Então você vai vir aqui
[25:13 - 25:14] Vai arrastar o ID
[25:14 - 25:15] Para cá
[25:15 - 25:17] Vai arrastar aqui
[25:17 - 25:17] De novo
[25:17 - 25:18] O valor dele
[25:18 - 25:20] E vai converter ele
[25:20 - 25:20] Para número
[25:20 - 25:22] Só que você fala
[25:22 - 25:22] Luiz
[25:22 - 25:23] Beleza
[25:23 - 25:24] Nesse processo aí
[25:24 - 25:25] Eu renomeei os campos
[25:25 - 25:26] Que eu queria renomear
[25:26 - 25:27] Apliquei
[25:27 - 25:29] Mas eu vou ter que mapear todos
[25:29 - 25:30] Não pessoal
[25:30 - 25:31] Tem essa opção aqui
[25:31 - 25:33] Include other fields
[25:33 - 25:34] Other input fields
[25:34 - 25:36] Você clica nele
[25:36 - 25:37] Ele pergunta
[25:37 - 25:38] Você quer incluir o que?
[25:39 - 25:40] O padrão dele é all
[25:40 - 25:41] Significa o que?
[25:41 - 25:41] Ele vai pegar
[25:41 - 25:43] Tudo que entrou ali
[25:43 - 25:45] E vai jogar para cá
[25:45 - 25:46] Só que ele vai respeitar
[25:46 - 25:48] O que você especificou aqui
[25:48 - 25:49] A minha especificação foi
[25:49 - 25:50] Então pega o ID
[25:50 - 25:50] Que é texto
[25:50 - 25:52] E converte o ID
[25:52 - 25:52] Para número
[25:52 - 25:53] Tá bom?
[25:53 - 25:54] Então ele pegou todo o restante
[25:54 - 25:56] Fez igualzinho para cá
[25:56 - 25:57] Só ele só respeitou o ID
[25:57 - 25:58] Então o ID aqui
[25:58 - 25:59] É número
[25:59 - 26:00] No meu aqui
[26:00 - 26:01] O meu ID
[26:01 - 26:03] O meu ID aqui é texto
[26:03 - 26:04] Aqui ele é um ID número
[26:04 - 26:05] Então esse all
[26:05 - 26:06] Ele permite que você
[26:06 - 26:07] Já copie automaticamente
[26:07 - 26:08] Todos os campos
[26:08 - 26:09] E o que você definir
[26:09 - 26:10] Aqui nesse meio
[26:10 - 26:12] Ele transforma para você
[26:12 - 26:13] Uma outra opção interessante
[26:13 - 26:14] É você falar assim
[26:14 - 26:16] Eu quero todos
[26:16 - 26:17] Exceto
[26:17 - 26:18] Por exemplo
[26:18 - 26:19] Aqui
[26:19 - 26:20] O campo
[26:20 - 26:21] Por exemplo
[26:21 - 26:23] Transporte
[26:23 - 26:23] É
[26:23 - 26:25] Transporte
[26:25 - 26:26] Às vezes você fala
[26:26 - 26:27] Luiz
[26:27 - 26:27] Eu vou usar tudo
[26:27 - 26:28] Eu só não vou usar
[26:28 - 26:29] Esse transporte
[26:29 - 26:30] Então ao invés
[26:30 - 26:31] De eu ter que mapear tudo
[26:31 - 26:32] Só para não mapear
[26:32 - 26:33] O transporte
[26:33 - 26:34] Eu posso pegar tudo
[26:34 - 26:35] E falar assim
[26:35 - 26:35] Pega tudo
[26:35 - 26:37] Exceto o transporte
[26:37 - 26:38] Então vai vir tudo
[26:38 - 26:38] Para mim
[26:38 - 26:40] Menos o campo transporte
[26:40 - 26:41] Cadê aqui
[26:41 - 26:42] O transporte
[26:42 - 26:47] Ele não trouxe o transporte
[26:47 - 26:48] Para mim mais
[26:48 - 26:49] Então é legal também pessoal
[26:49 - 26:50] Porque às vezes
[26:50 - 26:51] Elimina um tempão
[26:51 - 26:53] Se eu ter que ficar mapeando tudo
[26:53 - 26:54] Então você fala
[26:54 - 26:54] Luiz
[26:54 - 26:56] Eu só não quero esses campos
[26:56 - 26:56] É uma maneira que você tem
[26:56 - 26:58] De remover campos
[26:58 - 26:59] Aqui
[26:59 - 27:01] Na sua normalização
[27:01 - 27:02] Então você já vai
[27:02 - 27:03] Eliminando
[27:03 - 27:04] O que você não precisa
[27:04 - 27:05] Aqui em cima pessoal
[27:05 - 27:06] Eu fiz
[27:06 - 27:07] Eu fiz diferente
[27:07 - 27:09] Aqui eu ignorei tudo
[27:09 - 27:11] E eu montei um novo
[27:11 - 27:12] Aqui não
[27:12 - 27:13] Aqui eu estou
[27:13 - 27:15] Considerando quase tudo
[27:15 - 27:16] E estou eliminando alguns
[27:16 - 27:18] Então são duas ações
[27:18 - 27:18] Diferentes
[27:18 - 27:19] Estou fazendo aqui
[27:19 - 27:21] Ainda aqui pessoal
[27:21 - 27:21] Nesse caso
[27:21 - 27:22] Você vai ter a opção
[27:22 - 27:23] Que é essa daqui
[27:23 - 27:25] Que é o selected
[27:25 - 27:27] É quando você fala
[27:27 - 27:27] Luiz
[27:27 - 27:29] Ao invés de eu ficar mapeando tudo
[27:29 - 27:32] Porque o legal de mapear
[27:32 - 27:32] Pessoal
[27:32 - 27:33] É você poder mapear
[27:33 - 27:34] E tipar ele
[27:34 - 27:35] Mapear e converter
[27:35 - 27:37] Você fala assim
[27:37 - 27:37] Luiz
[27:37 - 27:39] Eu quero mapear vários aqui
[27:39 - 27:41] Mas é chato
[27:41 - 27:41] Cara
[27:41 - 27:42] Eu tenho que pegar
[27:42 - 27:43] Sem campo
[27:43 - 27:44] Ficar mapeando sem campo
[27:44 - 27:44] Você pode vir aqui
[27:44 - 27:46] Já fazer uma listinha deles
[27:46 - 27:47] Então você quer
[27:47 - 27:47] Por exemplo
[27:47 - 27:49] Aqui o cliente
[27:49 - 27:50] Olha lá
[27:50 - 27:51] Ele vai vir para mim
[27:51 - 27:52] O ID
[27:52 - 27:53] E o cliente
[27:53 - 27:53] Está vendo
[27:53 - 27:54] Não precisa ficar mapeando
[27:54 - 27:54] Todos aqui
[27:54 - 27:56] Eu posso vir aqui
[27:56 - 27:57] E separar por vírgula
[27:57 - 27:58] Então as vezes pessoal
[27:58 - 27:59] Você vai ter uma infinidade
[27:59 - 28:00] Ali de campos
[28:00 - 28:01] Pessoal
[28:01 - 28:01] Eu quero esse
[28:01 - 28:02] Esse
[28:02 - 28:02] Esse
[28:02 - 28:04] Talvez para o seu dia
[28:04 - 28:05] Para a sua produtividade
[28:05 - 28:06] É mais interessante
[28:06 - 28:07] Você vir aqui
[28:07 - 28:08] Escrever o nome deles
[28:08 - 28:09] Um a um
[28:09 - 28:11] Eu posso pôr cliente
[28:11 - 28:12] E itens
[28:12 - 28:13] Do que você realmente
[28:13 - 28:14] Ficar ali
[28:14 - 28:16] Mapeando um por um
[28:16 - 28:18] Então eu sou do time
[28:18 - 28:20] De mapear
[28:20 - 28:22] Por mais que dê um pouco
[28:22 - 28:22] Trabalho
[28:22 - 28:23] Eu prefiro
[28:23 - 28:24] Eu acho que fica
[28:24 - 28:25] Mais organizado
[28:25 - 28:26] Mas fica a seu critério
[28:26 - 28:28] E você pode vir aqui
[28:28 - 28:29] E escrever
[28:29 - 28:29] Esse select
[28:29 - 28:31] Então é muito comum
[28:31 - 28:32] Utilizar isso daqui
[28:32 - 28:34] Você pega todo o payload
[28:34 - 28:35] Passa para frente
[28:35 - 28:36] E você faz a tipagem aqui
[28:36 - 28:37] E também é muito comum
[28:37 - 28:38] Esse modelo
[28:38 - 28:39] Também aqui
[28:39 - 28:41] De você não pegar tudo
[28:41 - 28:41] Você vai pegar
[28:41 - 28:43] Você vai montar
[28:43 - 28:43] O seu payload
[28:43 - 28:44] De novo
[28:44 - 28:44] E você fala
[28:44 - 28:44] Luiz
[28:44 - 28:45] Esse aqui
[28:45 - 28:46] É o meu dataset
[28:46 - 28:48] É com esse cara
[28:48 - 28:49] Com esses dados
[28:49 - 28:50] Que eu vou trabalhar
[28:50 - 28:51] No meu workflow
[28:51 - 28:52] Tá gente
[28:52 - 28:53] Muito comum fazer isso daí
[28:53 - 28:54] E sempre lembrar
[28:54 - 28:55] Pessoal
[28:55 - 28:56] De nomear
[28:56 - 28:57] Então aqui por exemplo
[28:57 - 28:59] Eu posso chamar de pedido
[28:59 - 29:03] Então faz todo sentido
[29:03 - 29:05] Ele ser os dados do pedido
[29:05 - 29:05] Aqui
[29:05 - 29:07] Aqui eu posso
[29:07 - 29:09] Os renomear
[29:09 - 29:09] Eu não mudo não
[29:09 - 29:10] Eu só mudo esses
[29:10 - 29:11] Eu só nomeio
[29:11 - 29:13] Os nodes de integração
[29:13 - 29:15] E eu nomeio os nodes
[29:15 - 29:16] De
[29:16 - 29:17] Esses set
[29:17 - 29:18] Esses de modelo
[29:18 - 29:18] Aqui
[29:18 - 29:20] E aqui ele pode ser
[29:20 - 29:22] Por exemplo
[29:22 - 29:22] Só o
[29:22 - 29:27] Identificador
[29:27 - 29:30] Então
[29:30 - 29:31] Sempre nomear
[29:31 - 29:32] Os seus nodes
[29:32 - 29:33] Tá pessoal
[29:33 - 29:33] Sempre fazer
[29:33 - 29:34] Esse processo aí
[29:34 - 29:35] E aqui
[29:35 - 29:36] A gente tem
[29:36 - 29:36] Então
[29:36 - 29:36] Eu tenho aqui
[29:36 - 29:37] Eu extraí
[29:37 - 29:38] Só o ID
[29:38 - 29:41] De todas essas informações
[29:41 - 29:41] Que eu extraí
[29:41 - 29:42] Só o ID
[29:42 - 29:43] Talvez seja só o ID
[29:43 - 29:44] Que você precisa
[29:44 - 29:45] E nesse cara
[29:45 - 29:45] Aqui eu montei
[29:45 - 29:46] Um payload
[29:46 - 29:47] Totalmente novo
[29:47 - 29:48] De novo
[29:48 - 29:48] Pessoal
[29:48 - 29:49] Esse meu exemplo
[29:49 - 29:50] Aqui
[29:50 - 29:50] Ele já é um exemplo
[29:50 - 29:51] Grandinho
[29:51 - 29:52] Mas com certeza
[29:52 - 29:53] Vocês vão receber
[29:53 - 29:54] Payloads gigantes aí
[29:54 - 29:55] Então esse processo aqui
[29:55 - 29:56] Ele se faz
[29:56 - 29:57] Muito necessário
[29:57 - 29:58] Luiz
[29:58 - 29:59] Só para caso
[29:59 - 30:00] De payload grande
[30:00 - 30:00] Não
[30:00 - 30:01] Para quando o seu payload
[30:01 - 30:02] Vem bagunçado
[30:02 - 30:03] Que nem esse daqui
[30:03 - 30:04] Para caso
[30:04 - 30:06] Você queira reorganizar ele
[30:06 - 30:08] Aplicar o seu padrão
[30:08 - 30:09] Isso aqui pessoal
[30:09 - 30:10] Ele agrega valor
[30:10 - 30:11] Na sua entrega
[30:11 - 30:12] Ele agrega valor
[30:12 - 30:13] Porque o cliente
[30:13 - 30:13] Está vendo
[30:13 - 30:14] Que você é um cara
[30:14 - 30:14] Organizado
[30:14 - 30:15] E para você
[30:15 - 30:16] No dia a dia
[30:16 - 30:17] E para você
[30:17 - 30:18] No futuro
[30:18 - 30:19] Isso que também
[30:19 - 30:19] Vai ser bom
[30:19 - 30:21] Porque essa organização
[30:21 - 30:22] Que ela sempre
[30:22 - 30:22] Vale a pena
[30:22 - 30:23] Tá pessoal
[30:23 - 30:23] Então
[30:23 - 30:24] A normalização
[30:24 - 30:25] Eu acho que é um ponto
[30:25 - 30:26] Crucial aí
[30:26 - 30:27] Para que vocês
[30:27 - 30:28] Comecem a sua caminhada
[30:28 - 30:30] No NHN
[30:30 - 30:32] Obrigado.

---

## 📄 Transcrição Integral Contínua

Pessoal, então aqui falando sobre normalização, esse é o primeiro processo, geralmente a primeira coisa que você faz no workflow é você normalizar os dados, não é uma obrigatoriedade, mas eu falei para vocês, eu particularmente gosto de fazer isso no começo, porque de novo, eu vou sempre obedecer o meu padrão, vai ficar mais fácil para você poder trabalhar.
Pessoal, aqui no N8N, nessas ferramentas no code, é importante entender que ele tem uma questão que é a seguinte, geralmente é você que vai trabalhar com ele, o N8N por exemplo, ele tem a função de colaboração na versão enterprise dele, mas geralmente um workflow é de uma pessoa só, uma pessoa só que vai mexer, é você que vai mexer no workflow, é muito complicado pegar um workflow de um terceiro e trabalhar nele, eu prefiro copiar, fazer o meu aqui,
mas vocês vão ver com o tempo que assim, vocês vão sempre trazer o workflow para o seu modo de trabalhar, o que não acontece na programação, na programação a gente obedece um padrão ali, até para nomear as coisas tem padrão, então na programação a gente acaba indo mais por esse caminho, aqui não, aqui pessoal, quanto mais amigável for para você, melhor.
Para mostrar para vocês, qual que é o problema que eu tenho hoje? Lá atrás eu montava de um jeito, tem alguns workflows que eu não nomeava os nodes, eu não documentava os nodes, a gente vai ver mais para frente também isso daí, então fica difícil, sabe gente, fica difícil assim de você trabalhar bagunçado,
talvez hoje, talvez hoje, estou na correria, estou na pressa aqui, não vou ficar nomeando o node, colocando comentário na tela, não vou fazer assim, mas lá no futuro pessoal, faz toda a diferença, tá bom?
Então esse processo de normalização que eu vou mostrar para vocês aqui, ele tem muito a ver com isso, tá?
O que eu vou fazer aqui, tá pessoal? Eu vou pegar esse dado aqui, eu vou deixar para vocês, tá?
Eu vou deixar esse link aqui, para que vocês possam baixar esse JSON, quem quiser utilizar, tá?
Eu vou deixar o workflow também depois, para vocês poderem baixar na aula aí e poder ganhar tempo, mas assim, eu vou fazer o que?
Eu vou colocar informação aqui, né? Já mostrei para vocês, a gente viu na aula do curso anterior, que vocês podem vir aqui e pinar uma informação, né?
Vocês vão deixar uma informação salva aqui já, então esse meu node aqui, olha, ele não está mais zerado, esse meu node aqui, ele já está com uma informação nele,
Então se eu rodar aqui, ele já tem informação nele, né?
E aqui pessoal, observando esse JSON, eu vou olhar aqui que eu acho que fica melhor para vocês verem
Observando aqui esse JSON, o que está mais claro aqui para vocês é o seguinte
A gente viu na aula de ontem que o JSON, ele é tipado
Ou seja, eu vou ter string, eu vou ter texto, eu vou ter número, eu vou ter boleano, eu vou ter objetos, né?
Que são, no caso aqui, esse do cliente aqui, por exemplo, né?
Eu vou ter arrays, né? Que é o caso do itens aqui, por exemplo, ó
Então o JSON, ele é uma estrutura bem organizadinha, tá?
Lá na aula de ontem, eu deixei para vocês o link na aula, lá para vocês poderem acompanhar uma página bem legal ali
Que explica o JSON, eu expliquei bastante na aula também
Mas o que acontece? Não é uma... o JSON, pessoal, ele não é um padrão, tá bom?
Então não existe uma norma que informe como que a tray tem que mandar o JSON para mim
Não existe essa regra, tá?
Então aqui, por exemplo, pessoal, se você olhar aqui na tray, ele manda tudo como string
Tudo como texto, ó
Então os números estão como texto, tá vendo?
Se tivesse um boleano aqui, ia estar como texto também
Então assim, a tray trabalha assim
O hotmart, não
O hotmart já manda um número como número mesmo
Então, pessoal, cada sistema que vocês forem trabalhar
Se comporta de um jeito
Não existe uma norma para isso
Infelizmente, não existe uma norma para isso
O W3C, né?
Que é o consórcio da web
Ele trabalha muito em criar regra
E engessar muita coisa
Mas no que é prático para a gente, eles não fazem, né?
Então assim, como não tem essa obrigatoriedade
Olha, você tem que seguir esse padrão aqui
Isso é difícil, tá gente?
Porque assim, ó
Eu tenho duas situações
A gente vai ver no curso
Dois cursos independentes sobre isso
Eu tenho informação que eu vou buscar
Então eu vou acessar uma API
Existe norma para API
Chama JSON API
Existe uma norma
Então, se eu fosse acessar os dados da TREI pela API
Em teoria, tá gente?
Eles não são obrigados
Mas eu tenho certeza que tem algum gerente de TI lá
Tem um programador
Tem algum cara lá que vai falar assim
Ô, vamos seguir a norma aí, tá?
Aí talvez esses números viessem como números mesmo para mim
Porque na especificação do JSON API
Fica bem claro isso
Como isso daqui veio para o webhook para mim
Aí esse webhook não tem especificação
Aí acontece a bagunça
Então olha que loucura que é, né?
Que coisa interessante que é
Eu vou buscar a mesma informação
Se eu fosse buscar por API
Com certeza ela viria certinho para mim
Como ela veio por webhook para mim
Ele chega bagunçado
Então assim, vai muito da equipe, pessoal
Vai muito do programador ali
Vai muito da galera que está desenvolvendo o sistema
Se atentar a isso, tá gente?
Então a gente percebe que
Nem toda empresa segue, tá gente?
Existe padrão para API
Não existe padrão para webhook
As empresas que são um pouco mais
Focadas em equipe técnica
Que já tem lá um líder técnico
Já tem um cara que é mais
O nerdzinho lá da turma
Esse cara na reunião ali
No sprint
Falou assim
Ô, vamos fazer igual
Então vamos pegar a mesma chamadinha
Aqui da API
Vamos colocar do mesmo jeitinho
No webhook
Para o cara poder receber igual lá
Esse cara aí, pessoal
Se você vê ele na rua
Dá um abraço nele
Final de ano
Com o panetone para ele
Você falou
Obrigado aí, cara
Toda vez que você vê ele na rua
Valeu lá, tá cara
Você me quebrou
Você me eliminou
Um monte de etapa
Aqui no NETN
Para poder trabalhar com seus dados, tá bom?
Mas não são todas as empresas
Que são assim, pessoal
Infelizmente, tá?
O Maltico obedece isso
Vários sistemas obedecem isso, tá?
Mas nem todos, tá bom?
Esse caso aqui, pessoal
Eu peguei esse caso aqui
Porque ele é um caso interessante
Porque de todas as APIs
Que eu trabalhei até hoje
O da Trey
É a primeira que vem em português
Para mim
É muito, muito, muito comum, pessoal
Você trabalhar com APIs
Ou com webhooks
Que enviem para vocês
Informações em inglês
Tá?
Então aqui
Os nomes dos campos
Estão em português
A Trey até hoje
Foi a única que eu trabalhei
Que é assim
É claro que com certeza
É uma opção de negócio deles
Porque é uma loja
Voltada para o Brasil
Então faz sentido
A camada dele
De ser em português
Para e pensa, pessoal
O programador
Ele escreve o código
E em inglês
Então o programador
Escreve um if
É uma palavra em inglês
Então para o programador
Trabalhar com nomes em inglês
Tá ok
Mas vamos pensar no cara no code
Vamos pensar, pessoal
Nessa geração aí
Que está chegando agora
Vocês aí que estão fazendo esse curso
Que não são programadores
Mas estão lidando com uma API
Para o programador
É muito legal ver isso daí
Porque até então
Era um item restrito
A programador
A API
A coisa do programador
Hoje não
Hoje o não programador
Consegue manipular uma API
Então pensa, pessoal
Um cara que nunca trabalhou muito com isso
Ele talvez está começando
Está iniciante
Ele poder pegar as informações
Em português
É maravilhoso para ele
Porque ele já está no idioma dele
Está mais fácil de entender aqui
Então eu achei legal
Essa abordagem
Da trade
Ter essa
API em português
Mas
É um caso muito fora da curva
Tá gente
Vocês
99% que vocês vão lidar aí
Vai estar em inglês
Tá
Então eu coloquei aqui
Pessoal
Coloquei aqui os meus
Os dados de exemplo
Tá
De novo
Tá gente
Isso aqui
É uma coisa que vocês
Vão ter que aprender a trabalhar
Tá
Não existe, pessoal
Assim
Eu não gosto
Eu não recomendo
Eu não ensino assim
Tá
Luiz
Quer dizer então
Que toda vez que eu for testar
Esse workflow
Eu vou ter que ir na trade
Criar um pedido
Ah não, cara
O Anetine já resolveu
Para vocês com esse lapizinho aqui
De vocês poderem pegar
O payload que vai vir
E colocar aqui
Eu não preciso ficar mais
Criando pedido na trade
Para poder testar o meu workflow
Não faça isso, tá pessoal
Fica ruim pro caramba
Trabalhar assim
Suja o banco de dados
Tem cliente
Que tem banco em produção
Que vocês não vão poder
Ficar mexendo assim
Então já cria esse hábito
Aqui no começo do curso
De
Vai montar um workflow
Pega a informação
Que é a informação inicial dele
Que pode ser um webhook
Pode ser algum outro tipo de node
Que vai receber informação
Já vem aqui
E já cola um exemplo
Já cola como é que vai vir
Essa informação
Pega lá um pedido do Hotmart
Vem aqui
Coloca aqui
Não precisa ficar
Tudo da hora criando, tá gente?
Porque vai mais atrapalhar vocês
Do que ajudar, tá bom?
Então já tem aqui
Então já tem aqui minha informação
E eu vou usar aqui pessoal
Um node
Que eu gosto de utilizar
Esse node
Que é o node 7
Pode ver pessoal
Que esse node 7
O 7 é o antigo nome dele
Era só 7
Hoje ele ficou
Editar campos
Edit fields
Esse daqui pessoal
É o nosso normalizador
Do NHN
Então esse node aqui
Que é esse lapisinho
Ele é o cara
Que eu vou utilizar
Para aplicar
As minhas regras
De normalização
Através dele pessoal
Eu vou pegar
Todo esse input
Aqui
E eu vou montar
O output
Do meu modo
Isso que é importante
Que vocês entendam
Então ele vai ser
Essa conversão
Luiz
Aqui na empresa
Nós temos um padrão
Aqui de desenvolvimento
E o meu líder técnico
Aqui
Ele cobra muito
Que tudo
Tudo tem que ser em inglês
Então você vai utilizar
O node code
E boa sorte
Aí
Para poder renomear
Todos os campos
Aqui para inglês
Então assim
Alguém vai ter que fazer
Serviço pessoal
Alguém vai ter que fazer
Isso daí
Geralmente
Vai pegar um estagiário
Vai pegar alguém
Para poder fazer isso daí
Mas dando só um exemplo
De absurdo
Mas é essa a ideia
Então aqui pessoal
Como é que funciona
Vocês vão vir aqui
Ele tem dois modos
De trabalhar
O modo manual
E o modo JSON
Está vendo aqui
No modo JSON
Pessoal
Eu não gosto muito de utilizar
Porque eu acho que ele é muito contra mão
A ideia de eu ter um editor visual
É para que eu não tenha que rodar
Esse JSON aqui
Mas caso você queira
Beleza
Você é livre
Para poder fazer isso
Está bom
Mas vamos dizer assim
A produtividade
Que você vai ter aqui
É bem maior
Do que o que você vai ter aqui
A não ser que você realmente
Queira montar algo
Muito cabeludo
Aí beleza
Mas no dia a dia
Para quem está começando
Para quem está dando seus primeiros passos
Eu não acho que seria legal
Você gastar o seu tempo
Sua energia com isso daqui não
Isso aqui mais para frente
Você vai pegar
E você vai ver
Até que está aqui
Para situações muito
Muito específicas
Porque é muito trabalhoso
Fazer assim
Vem aqui
E faz desse modo
Que vai ser mais prático
Então como é que funciona
Pessoal
Se eu rodar aqui ele
Só apertar aqui o teste
Olha que interessante
Que é esse node aqui
Pessoal
Entrou
Vários campos aqui
E não saiu nenhum
Por que?
Porque eu não mapeei nada
O comportamento padrão dele
Pessoal
É só passar para o output
O que eu defini aqui
Nesse meinho aqui
Então se eu vier agora
Que não é de field
Por exemplo pessoal
Nesse payload aqui
Da
Da Trey
O número do pedido
É o campo número
Então beleza
Em português pessoal
Faz muito sentido
Qualquer outro sistema
Que você for utilizar
Pessoal
Vai se chamar
ID
ID
É o padrão da maioria
O Commerce te manda um ID
O Hotmart te manda
Um outro código lá
Então
Luiz
Eu queria pegar esse número aqui
Cara
E eu queria
Arrastar ele aqui
E converter ele
Para ID
Então ele vai chamar ID
Pessoal
O que acontece aqui?
O que vai acontecer aqui?
O NHN
Ele não vai fazer a conversão
Para mim
Pode ver que tem
Esse A
Também nesse A
Que tem aqui
Nesse número
No meu número
Eu vou deixar ele como
Número mesmo
Para ficar mais fácil
Para vocês entenderem
Que esse processo
Então eu vou pôr
Como número mesmo aqui
Então
Olha só
Esse número
Ele é um número
Pessoal
Ele não é um texto
E a Trame
Mandou ele como texto
Se eu venho aqui
Nesse node
Então eu arrastei
Esse campo para cá
Eu coloquei o valor aqui
Ele saiu no meu output
Como texto
Como texto ainda
Você pode vir aqui
Tem esse A
Aqui
No NHN pessoal
O A
Esse símbolo
Desse A
É um texto
A cerquilha
Que é a hashtag
É um número
Esse checkbox
É um boleano
Essa listinha
É um array
E essa caixinha
É um objeto
Então se vocês
Vem aqui no esquema
Olha só o esquema
Está tudo A
Aqui
Tudo A
Pode ver
Encontrou um objeto
É o quadradinho
Ali
Então você pode vir aqui
Que tem quadradinho
Do objeto
Aqui
Encontrou uma lista
Que é o itens
Olha lá
É o símbolozinho
Da lista
Então é um padrão visual
Que eles estão começando
A adotar
Tá bom pessoal
Quem está chegando novo
Aqui no NHN
Já vai se acostumar com isso
Mas para quem é mais antigo
Não tinha isso daqui
Isso aqui é um recurso
Teoricamente recente
No NHN
Se eu venho aqui pessoal
E coloco um número
O NHN vai fazer a conversão
Para mim
Então pode ver
Ele foi para lá
Ele ficou verdinho
Que é o que mostra
Que ele é um número
E não tem mais as aspas
Então eu peguei
Esse campo número
Que está como texto
Eu mantive o nome dele
Vim aqui
Mantive o nome dele
E converti ele
Para número
Isso daqui pessoal
Alguém vai ter que fazer
Esse trabalho
De mover para frente
Tudo que você precisa
Então pode ver
De todos esses campos aqui
Eu só quero o ID
Eu quero o campo data
Olha lá
Eu vou arrastar aqui
O campo data
O campo data pessoal
No Javascript
Você vai trabalhar
Com a data
Como um texto mesmo
É só quando você
For fazer alguma operação
Com ela
Que você transforma ela
Num objeto data
Mas no Javascript
Você vai sempre trabalhar
Com data
Como data mesmo
Ele é data
Como uma string mesmo
Eu quero aqui
Eu quero aqui
Por exemplo
O total da venda
Opa
Total venda
Total venda pessoal
Olha só
Está como texto
Vou vir aqui
E vou pôr number
Olha lá
Total da venda
É 171
Aqui nesse
Então assim
O total da venda
Vai vir assim
Então pode ver
Eu já fiz aqui
Pessoal
Eu quero pegar
Também aqui
O e-mail
Então eu quero pegar
O e-mail
Do cliente
Que está aqui
No objeto cliente
Cadê o e-mail
Aqui
Olha lá
E-mail
Eu vou arrastar
Para cá
O e-mail
Vou manter como string
O que mais tem aqui
De informação interessante
O celular
O telefone
Eu vou arrastar aqui
O celular também
Pessoal
Isso daqui
É o básico
Do básico
Do básico
De uma normalização
Então eu só extraí
As informações ali
Que eu quero
Eu converti elas
Para o tipo adequado
Por que pessoal
Porque enquanto ele é um número
Eu vou poder aplicar
Algumas funções nele
De número
Verificar se ele é par ou é ímpar
Eu vou poder fazer
Uma
Uma
Bifurcação ali
Se ele é maior ou menor
Tá
Então assim
O texto
Eu vou ter outras regras
A data
Eu vou ter outras regras
Que eu posso fazer com ela
Objeto
Lista
A gente vai ver tudo isso aí
Nesse curso ainda
Então é muito importante
Você tipar os dados
A primeira coisa que você faz
É limpar isso daqui
Então eu não preciso
De todos esses dados aqui
Nesse workflow
Eu não preciso desses dados
Então ele chegou
Para mim
Então esse nude aqui
Está mais carregadão
Vamos dizer assim
Esse daqui já não está mais
Daqui para frente
Pessoal
Só vai passar
O que eu defini
Aqui nesse set
1, 2, 3, 4, 5 campos
São esses 5 campos
Que eu vou enviar
Para o meu Malti
Que eu vou enviar
Para o meu HubSpot
Para o meu CRM
Eu vou mandar um e-mail
Para o cara
Para de boas-vindas
Eu vou mandar uma mensagem
De whatsapp
Para ele
Olha o seu pedido
Aqui no 301
Foi recebido
Então pessoal
Geralmente você
Aqui você já cria uma barreira
Para achar
Eu só quero
Essas informações aqui
Então esse aqui
É o primeiro nível
De normalização
Tá pessoal
O segundo nível
De normalização
É o seguinte
Infelizmente pessoal
Aqui nesse node
A gente não tem
Uma opção dele
De renomear
Daqui a pouco
A gente vai ver
Um node
Que faz o rename
Mas aqui é o seguinte
Pessoal
Nesse node aqui
Eu vou ter
Algumas opções
Interessantes
Aqui
Uma delas pessoal
É o dot notation
Que ele é
Habilitado por padrão
No javascript
Dot notation
É eu poder fazer o seguinte
Reparem pessoal
Que esses meus
Esses dados aqui
Eles estão todos
Na raiz do objeto
Certo
Vamos supor
Que você fala assim
Luiz
Mas cara
Eu quero fazer o seguinte
Eu não quero deixar
Desse modo aqui
Eu quero criar
Um objeto mais trabalhado
Então eu quero criar
Um objeto chamado pedido
Dentro do objeto pedido
Eu quero ter
Número, data
E total de venda
E dentro do objeto cliente
Eu quero ter e-mail celular
Eu não quero
Deixar ele assim
Pessoal
Isso aqui é o seguinte
Pessoal
Nesse mundo da programação
A gente tenta
Separar os papéis mesmo
Então eu particularmente
Gosto de trabalhar
Com ele assim
A gente chama ele de flat
Você vai aplicar um flat
Você vai deixar tudo isso
Na raiz
Eu Luiz
Gosto de trabalhar assim
Mas eu entendo pessoal
Que o padrão do mercado
Geralmente não pede isso
O padrão do mercado
Pede que você
Distribua as informações
Corretamente
Para não gerar dúvida
Vamos supor pessoal
E sempre tem aquele cara
Na equipe
Que fala assim
Esse número aqui
É o número do pedido
Ou é o número
Da casa do cara
Para não gerar
Esse tipo de dúvida
É um campo
Que ele é mais ambíguo
Sabe
Você fala assim
Esse campo aqui
Ele é do cliente
Ou ele é do pedido
Então
O padrão do mercado
Pessoal
Não é você utilizar
Tudo na raiz
Assim ó
Que é para nunca
Gerar dúvida
Então olha que legal
Pessoal
O que faz o dot notation
Aqui no nome do campo
Eu posso vir aqui
E escrever
Pedido
Ponto
Número
Se eu rodar agora
Ele vai criar um objeto
Pedido para mim
E vai pôr o número
Dentro dele
Eu posso vir aqui
E pôr
Pedido
Ponto data
Pedido
Ponto
Total venda
Então olha que legal
Ele criou
Eu criei aqui
Um objeto pedido
As informações do pedido
Estão aqui dentro
Número
Data
Então aqui pessoal
Não tem mais como ficar ambíguo
Então eu tenho aqui
O número do pedido
A data do pedido
E o total de venda do pedido
Para ficar bem claro
Bem simples
Bem fácil de entender
Bem legível
E aqui eu vou pôr cliente
Cliente
Ponto
E-mail
Cliente
Ponto
Celular
Olha lá
Então beleza
Agora eu tenho aqui
O meu objeto
O meu item
Ele tem dois objetos
Dentro dele
Que um é o pedido
Um é o cliente
E cada objeto tem as suas propriedades
Os seus campos aqui
Então o cliente tem
E-mail e celular
Eu posso vir aqui
Por exemplo
E colocar
Cliente
Ponto nome
E eu posso arrastar
Aqui o nome do cliente
Também
João José da Silva
Eu vou arrastar aqui
O nome do João José da Silva
Para dentro do objeto cliente
Então
Isso aqui pessoal
É a segunda camada
De normalização
A primeira
É você eliminar
Tudo que tem ali
E nessa
Você já
Fazer uma tipagem
Nessa de eliminar
Você já elimina
E já tipa
E a segunda camada
É essa
É você organizar
Luiz
Eu sou obrigado a organizar
Pessoal
Desse processo aqui
Eu colocaria como obrigatório
Vocês fazerem
A tipagem
Esse segundo processo aqui
Que é de separar a informação
Para ficar mais claro
Não é obrigatório
Mas é altamente recomendado
Você consegue viver
E ser isso daqui
Tá pessoal
Mas você vive mais fácil
Com isso
Tá bom
Então assim
É uma maneira
Que você tem
De organizar
Um pouco mais
Os seus dados
Tá
E a partir disso
Você continua
O seu workflow
Então esse próximo
Esse próximo node
Aqui por exemplo
Deixa eu pegar o rename
Aqui já
Rename keys
Então olha só
Eu vou rodar
O meu workflow
Ele entrou aqui
Com um monte de informação
Que virou o input
Aqui
Saiu só
Meia dúzia de campo
Que entrou no próximo node
Só meia dúzia de campo
Você já eliminou
Bastante consumo de memória
Você eliminou
A quantidade de informação
Que está sendo salvo
No seu banco
Repetidamente
De novo
Cada node aqui
É salvo no banco de dados
No histórico da execução
Isso aí vai ocupando espaço
Então imagina
Que você só quer usar
O e-mail do cara
E tem 10 nodes
Os 10 nodes
Estão com o payload inteiro
Você está gastando
Muito espaço
No seu disco
A toa
Usando memória
Usando CPU
E também usando espaço em disco
Então
Eu acho que é importante
Pessoal
Fazer isso daqui
Tá bom
Então primeira etapa
Tipagem
Que vocês viram que é bem fácil
Segunda etapa
Organização
Que vocês viram que é bem fácil
Também
Usando esse recurso
Aqui do dot notation
Eu marquei aqui pessoal
Para fim didático
Mas ele já é
Por padrão
Habilitar
Não precisa vir aqui sempre
E marcar ele
Ele está ali já
Ele roda normal
Para o padrão
No NETN
Tá pessoal
A terceira etapa
Pessoal
Que vocês vão ter aqui
Nessa questão de normalização
É você poder renomear
As informações
Deixa eu pegar um exemplo
Aqui
Vamos pegar aqui
Vamos pegar aqui
Então esse campo
Número
Tá bom
Eu vou vir aqui
Eu vou associar aqui
O campo número
Só para fazer um exemplo
Didático
Para vocês
Então vai ficar um número
Na raiz
Aqui
Então na raiz
Vai ficar número
Olha lá
O campo número aqui
E esse campo
Está dentro do pedido também
Só para fim didático
Tá pessoal
Então olha só
São Luís
Eu não quero usar o node 7
Eu vou até
Encostar aqui
Esse node 7
Eu não quero usar o node 7
Para poder fazer
Todo esse mapeamento
Porque talvez
Pessoal
Já entrou para você
A informação
De uma maneira ok
São Luís
Beleza
Até entendo
Que precisa
Tipar ali
Informação
Mas eu consigo
Trabalhar com ela
Sem fazer a tipagem
Tá bom pessoal
Mas
Eu queria renomear
O campo número
Para id
Então nesse caso
Aqui pessoal
Você vai ter esse node
Que é o rename keys
Né
Esse rename keys
Você vai vir aqui
Ele vai perguntar
Qual que é o nome atual
Do campo
É número
Qual que é o nome
Que você quer
Eu quero id
Então ele vai
Pode vir
Que ele vai remover
Daqui
Né
Esse campo número
E vai pular no finalzinho
O campo id
Para você
Então você consegue
Fazer esse
Esse rename
Então o set
Pessoal
Esse edit fields
Aqui
Eu consigo fazer
Esse mesmo procedimento
De criar ali
Esse campo número
Tá mas
Eu já consigo fazer
O renomear
Já consigo fazer
A mudança de tipagem
E já organizo
O set permite fazer isso
E o rename keys
Só permite que você
Renomeie
Luiz
Quando que eu uso um
Quando que eu uso outro
Pessoal
Geralmente você vai usar os dois
Tá
Então assim
Eu uso bastante o rename keys
Quando o payload
Já chega tipado
Para mim
Então se já chegou tipado
Para mim
Os números
São números
Os textos
São textos
Arrays
São array
Quando já chega
Informação bonitinha
Para mim
Eu só uso o rename keys
Mas geralmente
Pessoal
Vai chegar bagunçado
Aí eu preciso
Usar o node set
Então Luiz
Só preciso renomear
O rename keys
Luiz
Eu preciso modificar
Aí nessa você já renomeia
Você já cria um novo payload
Pode ver pessoal
Que o que a gente colocou
Aqui nesse campo set
É bem diferente
Do que chegou
Então esse aqui
Ele tá bem diferente
Aqui chegou
De uma maneira
Para mim
E aqui
Joguei de uma maneira
Totalmente diferente
Então o set
É para esse uso
Mais avançado
Esse uso mais aprofundado
O rename
Literalmente
O que acontece
Você precisa trocar
Um nome ou outro ali
Tá bom
Ainda aqui pessoal
Em cima do edit fields
Tem um último truque
Que eu tenho que falar
Para vocês sobre ele
Que é bem legal também
Tá
Que é o seguinte
Às vezes pessoal
Você não quer fazer
Essa normalização aqui
De mudar tudo
É muito drástico
Você mudar tudo
Tá
Você fala
Luiz
Eu só queria
Fazer um campinho
Ou outro diferente
Eu só queria
Mexer uma coisa ou outra
Então o que você pode fazer
Pessoal
Vamos pegar esse exemplo
Desse campo número
Que ele vai virar ID
Tá
Então o que você pode fazer
Você pode chegar aqui
Você pode usar o rename keys
Então o rename keys
Ele vai vir aqui
E vai converter
Aquele campo número
Para ID
Então você
Através do rename keys
Você fez essa conversão de nome
E através do edit fields
Aqui
Você pode vir aqui
E simplesmente
Mudar o tipo dele
Então você vai vir aqui
Vai arrastar o ID
Para cá
Vai arrastar aqui
De novo
O valor dele
E vai converter ele
Para número
Só que você fala
Luiz
Beleza
Nesse processo aí
Eu renomeei os campos
Que eu queria renomear
Apliquei
Mas eu vou ter que mapear todos
Não pessoal
Tem essa opção aqui
Include other fields
Other input fields
Você clica nele
Ele pergunta
Você quer incluir o que?
O padrão dele é all
Significa o que?
Ele vai pegar
Tudo que entrou ali
E vai jogar para cá
Só que ele vai respeitar
O que você especificou aqui
A minha especificação foi
Então pega o ID
Que é texto
E converte o ID
Para número
Tá bom?
Então ele pegou todo o restante
Fez igualzinho para cá
Só ele só respeitou o ID
Então o ID aqui
É número
No meu aqui
O meu ID
O meu ID aqui é texto
Aqui ele é um ID número
Então esse all
Ele permite que você
Já copie automaticamente
Todos os campos
E o que você definir
Aqui nesse meio
Ele transforma para você
Uma outra opção interessante
É você falar assim
Eu quero todos
Exceto
Por exemplo
Aqui
O campo
Por exemplo
Transporte
É
Transporte
Às vezes você fala
Luiz
Eu vou usar tudo
Eu só não vou usar
Esse transporte
Então ao invés
De eu ter que mapear tudo
Só para não mapear
O transporte
Eu posso pegar tudo
E falar assim
Pega tudo
Exceto o transporte
Então vai vir tudo
Para mim
Menos o campo transporte
Cadê aqui
O transporte
Ele não trouxe o transporte
Para mim mais
Então é legal também pessoal
Porque às vezes
Elimina um tempão
Se eu ter que ficar mapeando tudo
Então você fala
Luiz
Eu só não quero esses campos
É uma maneira que você tem
De remover campos
Aqui
Na sua normalização
Então você já vai
Eliminando
O que você não precisa
Aqui em cima pessoal
Eu fiz
Eu fiz diferente
Aqui eu ignorei tudo
E eu montei um novo
Aqui não
Aqui eu estou
Considerando quase tudo
E estou eliminando alguns
Então são duas ações
Diferentes
Estou fazendo aqui
Ainda aqui pessoal
Nesse caso
Você vai ter a opção
Que é essa daqui
Que é o selected
É quando você fala
Luiz
Ao invés de eu ficar mapeando tudo
Porque o legal de mapear
Pessoal
É você poder mapear
E tipar ele
Mapear e converter
Você fala assim
Luiz
Eu quero mapear vários aqui
Mas é chato
Cara
Eu tenho que pegar
Sem campo
Ficar mapeando sem campo
Você pode vir aqui
Já fazer uma listinha deles
Então você quer
Por exemplo
Aqui o cliente
Olha lá
Ele vai vir para mim
O ID
E o cliente
Está vendo
Não precisa ficar mapeando
Todos aqui
Eu posso vir aqui
E separar por vírgula
Então as vezes pessoal
Você vai ter uma infinidade
Ali de campos
Pessoal
Eu quero esse
Esse
Esse
Talvez para o seu dia
Para a sua produtividade
É mais interessante
Você vir aqui
Escrever o nome deles
Um a um
Eu posso pôr cliente
E itens
Do que você realmente
Ficar ali
Mapeando um por um
Então eu sou do time
De mapear
Por mais que dê um pouco
Trabalho
Eu prefiro
Eu acho que fica
Mais organizado
Mas fica a seu critério
E você pode vir aqui
E escrever
Esse select
Então é muito comum
Utilizar isso daqui
Você pega todo o payload
Passa para frente
E você faz a tipagem aqui
E também é muito comum
Esse modelo
Também aqui
De você não pegar tudo
Você vai pegar
Você vai montar
O seu payload
De novo
E você fala
Luiz
Esse aqui
É o meu dataset
É com esse cara
Com esses dados
Que eu vou trabalhar
No meu workflow
Tá gente
Muito comum fazer isso daí
E sempre lembrar
Pessoal
De nomear
Então aqui por exemplo
Eu posso chamar de pedido
Então faz todo sentido
Ele ser os dados do pedido
Aqui
Aqui eu posso
Os renomear
Eu não mudo não
Eu só mudo esses
Eu só nomeio
Os nodes de integração
E eu nomeio os nodes
De
Esses set
Esses de modelo
Aqui
E aqui ele pode ser
Por exemplo
Só o
Identificador
Então
Sempre nomear
Os seus nodes
Tá pessoal
Sempre fazer
Esse processo aí
E aqui
A gente tem
Então
Eu tenho aqui
Eu extraí
Só o ID
De todas essas informações
Que eu extraí
Só o ID
Talvez seja só o ID
Que você precisa
E nesse cara
Aqui eu montei
Um payload
Totalmente novo
De novo
Pessoal
Esse meu exemplo
Aqui
Ele já é um exemplo
Grandinho
Mas com certeza
Vocês vão receber
Payloads gigantes aí
Então esse processo aqui
Ele se faz
Muito necessário
Luiz
Só para caso
De payload grande
Não
Para quando o seu payload
Vem bagunçado
Que nem esse daqui
Para caso
Você queira reorganizar ele
Aplicar o seu padrão
Isso aqui pessoal
Ele agrega valor
Na sua entrega
Ele agrega valor
Porque o cliente
Está vendo
Que você é um cara
Organizado
E para você
No dia a dia
E para você
No futuro
Isso que também
Vai ser bom
Porque essa organização
Que ela sempre
Vale a pena
Tá pessoal
Então
A normalização
Eu acho que é um ponto
Crucial aí
Para que vocês
Comecem a sua caminhada
No NHN
Obrigado.
