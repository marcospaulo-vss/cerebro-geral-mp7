---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "16 Upgrade e Manutenção do N8N  (Devops)"
tag: "#F345"
message_id: 347
tamanho_mb: 61.16
atualizado: 2026-10-19
---

# #F345 213. Evitando Problemas com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `16 Upgrade e Manutenção do N8N  (Devops)`
- **Tamanho do Arquivo Original:** `61.16 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:22] E aqui pessoal, também é importante que vocês tenham em mente que o N8N ele dá umas dicas pra gente aqui de como que você pode resolver alguns problemas de instabilidade, problemas aqui com a ferramenta, tá?
[00:22 - 00:32] Então eu vou deixar pra vocês esse link também aqui, essa aqui é uma página relativamente nova na documentação deles e tem uma informação bem interessante aqui, tá?
[00:33 - 00:39] Então pessoal, o problema mais comum que vocês vão enfrentar no N8N é o problema de falta de memória
[00:39 - 00:44] Você pode ir lá e dar mais memória pro container, tá?
[00:44 - 00:48] Então é um problema mais fácil de contornar, tá bom?
[00:49 - 00:52] Mas aqui pessoal, é importante entender o seguinte
[00:52 - 00:55] Ele até coloca aqui pra vocês, ó, causas típicas
[00:55 - 01:02] Há uns dois anos atrás, eu faço parte do Slack do N8N
[01:02 - 01:04] E lá tem um canal que é privado pra algumas pessoas
[01:04 - 01:11] E lá, há muito tempo atrás, surgiu o assunto do Node Function, o seu comedor de memória do N8N
[01:11 - 01:16] Nesse mesmo Slack, logo depois, quando surgiu o Node Code
[01:16 - 01:21] Também veio a informação lá, falou, ó pessoal, fica atento com o Node Code porque ele consome muita memória
[01:21 - 01:24] E eu sempre falei isso pra galera nos vídeos, nos cursos
[01:24 - 01:29] O meu primeiro curso, em 2021, eu já falei, ó gente, fica esperto com o Function Item aí
[01:29 - 01:30] Porque ele consome memória
[01:30 - 01:33] E a galera meio que fala assim, ah, sai da cabeça do Luiz
[01:33 - 01:37] Né? Então assim, agora é bom que tá na documentação, pessoal, ó
[01:37 - 01:40] Alguns nós consomem muita memória
[01:40 - 01:46] O Node Code e o Node Function, mais antigo, pode aumentar significativamente o consumo de memória
[01:46 - 01:49] Então agora é bom porque deixou de ser da cabeça do Luiz
[01:49 - 01:52] Né? Porque eu não posso tirar print de lá, né?
[01:52 - 01:55] Mas tudo que acontece lá eu passo pra vocês aqui
[01:55 - 02:00] E aqui, pessoal, são as causas típicas dos maiores problemas do N8N
[02:00 - 02:03] A primeira aqui, pessoal, é a quantidade do JSON
[02:03 - 02:06] Ou seja, o tamanho do JSON
[02:06 - 02:10] Já mostrei pra vocês que vocês têm essa opção aqui, ó
[02:10 - 02:13] N8N Payload Size Max
[02:13 - 02:14] 16 megas
[02:14 - 02:17] Pessoal, 16 megas de JSON
[02:17 - 02:20] É muita, muita, muita informação
[02:20 - 02:22] É muita coisa, pessoal, muito
[02:22 - 02:24] Mas imagina uma coisa grande
[02:24 - 02:25] É maior que isso daí
[02:25 - 02:29] Tá? Então assim, 16 megas já é um absurdo
[02:29 - 02:32] E você pode ir lá e colocar 128, 256
[02:32 - 02:35] Só que vai ter que ter uma máquina grande
[02:35 - 02:39] E o ideal, pessoal, é que você trabalhe com pouca informação
[02:39 - 02:41] Já correu no Discord também
[02:41 - 02:43] Que o editor do N8N, pessoal
[02:43 - 02:44] Quando você tá rodando esse cara aqui, ó
[02:44 - 02:46] Esse cara
[02:46 - 02:48] Boa parte dele roda no seu browser
[02:48 - 02:50] Porque ele é feito em Node, ele é feito em JavaScript
[02:50 - 02:53] Então muito do que acontece aqui acontece no seu browser
[02:53 - 02:54] Não acontece em produção
[02:54 - 02:58] Tanto é que às vezes ele não funciona legal pra você aqui
[02:58 - 03:01] No editor, mas roda legal pra você em produção
[03:01 - 03:03] Porque alguma parte dele roda no seu navegador
[03:03 - 03:07] E uma das causas do problema, pessoal, é o JSON
[03:07 - 03:08] Tanto é que o N8N hoje
[03:08 - 03:10] Se você for buscar um JSON muito grande
[03:10 - 03:12] Ele vai exibir um alerta pra você
[03:12 - 03:13] Que vai falar assim, ó
[03:13 - 03:14] Esse JSON é muito grande
[03:14 - 03:16] Você quer exibir de qualquer maneira
[03:16 - 03:18] Pessoal, no meu Mac M1 ali, ó
[03:18 - 03:20] Que é um processador bom
[03:20 - 03:22] Ele frita às vezes pra poder exibir
[03:22 - 03:22] Ele exibe tudo
[03:22 - 03:24] Nunca tive um problema de não exibir
[03:24 - 03:26] Mas ele liga até a ventoinha
[03:26 - 03:27] Olha que é difícil ligar a ventoinha do Mac
[03:27 - 03:28] Mas ele liga a ventoinha
[03:28 - 03:29] Eu edito o vídeo
[03:29 - 03:31] 4K no da 20 e resolvo
[03:31 - 03:32] Ele não liga a ventoinha
[03:32 - 03:33] Mas o workflow do N8N
[03:33 - 03:35] Ele vai ligar a ventoinha
[03:35 - 03:37] Então, pessoal, fica muito atento, tá?
[03:37 - 03:40] O grande problema hoje aí do N8N
[03:40 - 03:42] Vai ser você ter um JSON muito grande
[03:42 - 03:45] Se não tem como dividir o JSON
[03:45 - 03:46] Vem aqui, ó
[03:46 - 03:48] E aumenta o tamanho do payload, tá?
[03:49 - 03:50] O segundo, né, pessoal
[03:50 - 03:51] É que não tem a ver com JSON
[03:51 - 03:53] Mas é a mesma regra
[03:53 - 03:54] Dados binários
[03:54 - 03:55] Um arquivo muito grande
[03:55 - 03:57] Eu já vi gente trabalhando com vídeo no N8N
[03:57 - 03:59] Então, assim, vai ficar gigante
[03:59 - 04:01] Vai ficar um negócio absurdo ali
[04:01 - 04:02] Pra você poder trabalhar
[04:02 - 04:04] Então, fica atento, assim
[04:04 - 04:08] Caso você trabalhe com arquivos binários
[04:08 - 04:09] Também é importante vir aqui
[04:09 - 04:11] E aumentar o tamanho do payload, tá bom?
[04:12 - 04:14] Pessoal, a quantidade de nodes
[04:14 - 04:16] Que você põe num fluxo
[04:16 - 04:17] Eu fico impressionado às vezes
[04:17 - 04:18] Com os vídeos que eu vejo da galera ali
[04:18 - 04:19] Uns prints
[04:19 - 04:22] Tem 50 nodes no workflow do cara
[04:22 - 04:23] Evitar trabalhar assim
[04:23 - 04:25] Regrinha básica da vida
[04:25 - 04:26] Dividir para conquistar
[04:26 - 04:29] Tá? Então, vamos fazer workflows menores
[04:29 - 04:31] A gente vai ver que no curso
[04:31 - 04:32] Depois vai ter uma parte do curso
[04:32 - 04:34] De modularização
[04:34 - 04:36] Que é pra usar lá
[04:36 - 04:38] Um sub-workflows
[04:38 - 04:38] Que vai ficar mais fácil
[04:38 - 04:39] Pra vocês trabalharem, tá bom?
[04:40 - 04:41] Então, é bom ficar atento
[04:41 - 04:41] Isso daqui
[04:41 - 04:42] E evitar de fazer
[04:42 - 04:44] Workflows muito grandes, tá?
[04:44 - 04:45] Funciona, pessoal
[04:45 - 04:45] Funciona
[04:45 - 04:46] Mas pode
[04:46 - 04:48] Mas são causas típicas
[04:48 - 04:49] De problemas, tá bom?
[04:50 - 04:50] O node code
[04:50 - 04:51] Que eu já falei pra vocês
[04:51 - 04:52] E aqui, pessoal
[04:52 - 04:54] É...
[04:54 - 04:56] Aqui que eu falei pra vocês
[04:56 - 04:57] Quando você roda
[04:57 - 04:58] Um workflow
[04:58 - 04:59] Ele fala aqui
[04:59 - 05:01] Execuções manuais
[05:01 - 05:02] Ou automáticas
[05:02 - 05:03] De fluxo de trabalho
[05:03 - 05:05] As execuções manuais
[05:05 - 05:08] Aumentam o consumo de memória
[05:08 - 05:10] Pois o NHN faz uma cópia
[05:10 - 05:11] Dos dados
[05:11 - 05:12] Para o front-end
[05:12 - 05:14] Então, quando você põe
[05:14 - 05:15] Um workflow em produção
[05:15 - 05:16] Ele é mais leve
[05:16 - 05:17] Do que quando você desenvolve ele
[05:17 - 05:19] Por isso que às vezes
[05:19 - 05:20] No desenvolvimento
[05:20 - 05:21] Algo para de funcionar
[05:21 - 05:22] Mas quando põe em produção
[05:22 - 05:23] Funciona
[05:23 - 05:24] Porque ele usa menos recursos
[05:24 - 05:25] Tá bom?
[05:25 - 05:26] Então, fica atento também
[05:26 - 05:27] Com isso daí, tá gente?
[05:28 - 05:28] É...
[05:28 - 05:29] E aqui, pessoal
[05:29 - 05:32] É a questão da concorrência
[05:32 - 05:33] Fluxo de trabalhos
[05:33 - 05:35] Rodando ao mesmo tempo
[05:35 - 05:35] Tá?
[05:35 - 05:37] Então, trabalhar bem
[05:37 - 05:38] A concorrência
[05:38 - 05:39] Lá dos seus workers
[05:39 - 05:40] Para que eles tenham
[05:40 - 05:42] CPU e memória
[05:42 - 05:43] Para poder trabalhar
[05:43 - 05:44] Tá bom?
[05:44 - 05:45] E fazer o upgrade da máquina
[05:45 - 05:47] Quando necessário
[05:47 - 05:47] Tá bom?
[05:48 - 05:48] Então, assim
[05:48 - 05:50] É importante, pessoal
[05:50 - 05:50] Que vocês
[05:50 - 05:53] Pensem nisso, tá?
[05:53 - 05:54] Pessoal
[05:54 - 05:55] Um ponto importante
[05:55 - 05:55] Também aqui
[05:55 - 05:57] Sobre a manutenção dele
[05:57 - 05:59] É você poder aumentar
[05:59 - 05:59] A memória
[05:59 - 06:01] Disponível para o NATN
[06:01 - 06:01] Tá?
[06:01 - 06:02] Então, ele até fala
[06:02 - 06:04] Que quem tem o self-host
[06:04 - 06:05] Tem a grande vantagem
[06:05 - 06:06] De poder trabalhar melhor
[06:06 - 06:06] A memória
[06:06 - 06:08] Então, no curso
[06:08 - 06:09] Eu coloco, tá pessoal
[06:09 - 06:10] Um giga aqui, tá?
[06:10 - 06:11] Mas eu cansei
[06:11 - 06:12] De falar para vocês, tá gente?
[06:12 - 06:12] Eu vou ser repetitivo
[06:12 - 06:13] Porque é meu papel
[06:13 - 06:16] Um giga para começar
[06:16 - 06:17] Para começar
[06:17 - 06:18] Para você poder rodar hoje
[06:18 - 06:19] Tá?
[06:19 - 06:20] Mas amanhã
[06:20 - 06:21] Você pode vir aqui
[06:21 - 06:21] E aumentar
[06:21 - 06:23] Conforme é necessário
[06:23 - 06:24] Conforme você vê
[06:24 - 06:24] Que os seus workflows
[06:24 - 06:26] Se estão respondendo
[06:26 - 06:27] Estão dando erro
[06:27 - 06:28] Você vai aumentando
[06:28 - 06:28] A memória
[06:28 - 06:30] Com o passar do tempo
[06:30 - 06:30] Tá?
[06:32 - 06:32] Reduza
[06:32 - 06:34] O consumo de memória
[06:34 - 06:34] Pessoal
[06:34 - 06:36] Essa abordagem
[06:36 - 06:37] É mais complexa
[06:37 - 06:37] E significa
[06:37 - 06:39] Reconstruir os seus workflows
[06:39 - 06:41] Que estão causando problema
[06:41 - 06:42] Essa sessão
[06:42 - 06:43] Fornece algumas diretrizes
[06:43 - 06:45] Sobre como reduzir o uso de memória
[06:45 - 06:46] Divida os dados
[06:46 - 06:47] Processados
[06:47 - 06:48] Em pedaços menores
[06:48 - 06:49] Por exemplo
[06:49 - 06:51] Em vez de buscar
[06:51 - 06:52] 10 mil linhas
[06:52 - 06:53] Em execução
[06:53 - 06:55] Processa 200 cada vez
[06:55 - 06:56] Usa a fila
[06:56 - 06:57] Usa o splitting batch
[06:57 - 06:58] Faz duas
[06:58 - 06:59] Três chamadas
[06:59 - 07:00] Na API
[07:00 - 07:01] Usa uma paginação
[07:01 - 07:02] Usa lá um limite
[07:02 - 07:03] No banco de dados
[07:03 - 07:05] Só não puxa pessoal
[07:05 - 07:06] Dez mil de uma vez
[07:06 - 07:07] Porque vai ter uma carga
[07:07 - 07:08] Muito grande pra ele
[07:08 - 07:08] Tá?
[07:09 - 07:10] Evitar usar o
[07:10 - 07:11] Node code
[07:11 - 07:12] Sempre que possível
[07:12 - 07:13] Né?
[07:13 - 07:13] Então
[07:13 - 07:15] Ele é pesadão
[07:15 - 07:16] Ele carrega muita coisa
[07:16 - 07:17] Muita biblioteca ali
[07:17 - 07:17] Tá?
[07:17 - 07:18] Então
[07:18 - 07:19] Se der pra resolver
[07:19 - 07:20] Com o set
[07:20 - 07:21] Resolve com o set
[07:21 - 07:23] Resolve com o rename keys
[07:23 - 07:25] Resolve com o filter
[07:25 - 07:27] Só usa o Node code
[07:27 - 07:28] Quando for necessário mesmo
[07:28 - 07:29] Tá gente?
[07:31 - 07:32] Evite execuções manuais
[07:32 - 07:33] A processar grandes
[07:33 - 07:34] Quantidades de dados
[07:34 - 07:36] Divida o fluxo
[07:36 - 07:37] Em subfluxo de trabalho
[07:37 - 07:38] E garanta que cada subfluxo
[07:38 - 07:39] Retorne uma quantidade
[07:39 - 07:40] Limitada de dados
[07:40 - 07:41] Ao fluxo pai
[07:41 - 07:43] Então a gente vai ver depois
[07:43 - 07:44] Na hora de modularização
[07:44 - 07:46] Como que você pode usar
[07:46 - 07:46] Esse cara aqui
[07:46 - 07:48] Que é o execute workflow
[07:48 - 07:49] Então esse cara aqui
[07:49 - 07:51] Ele ajuda muito
[07:51 - 07:52] Ele é muito flexível
[07:52 - 07:54] Pra que vocês possam trabalhar
[07:54 - 07:56] Com subworkflows
[07:56 - 07:57] E aí você melhora bem
[07:57 - 07:59] O desempenho do NETN
[07:59 - 08:00] Ele vai rodar uma thread
[08:00 - 08:01] Com o pai
[08:01 - 08:02] Vai abrir uma outra thread
[08:02 - 08:03] Pro filho
[08:03 - 08:04] Então você vai dividir
[08:04 - 08:05] Muito mais o fluxo ali
[08:05 - 08:07] A chance de dar trabalho
[08:07 - 08:08] Também é bem menor
[08:08 - 08:08] Tá?
[08:09 - 08:09] Então pessoal
[08:09 - 08:10] Fica só atento
[08:10 - 08:12] Em relação a isso daí
[08:12 - 08:12] Tá bom?
[08:12 - 08:14] São dicas do próprio NETN
[08:14 - 08:15] Eu vou deixar pra vocês
[08:15 - 08:16] Aqui essa página
[08:16 - 08:18] Como que vocês podem
[08:18 - 08:21] Otimizar aí o seu NETN
[08:21 - 08:22] Como que vocês podem
[08:22 - 08:23] Montar melhor
[08:23 - 08:24] Os seus workflows
[08:24 - 08:25] E vamos ter bastante aulas
[08:25 - 08:26] Sobre isso também
[08:26 - 08:27] Ao longo do curso

---

## 📄 Transcrição Integral Contínua

E aqui pessoal, também é importante que vocês tenham em mente que o N8N ele dá umas dicas pra gente aqui de como que você pode resolver alguns problemas de instabilidade, problemas aqui com a ferramenta, tá?
Então eu vou deixar pra vocês esse link também aqui, essa aqui é uma página relativamente nova na documentação deles e tem uma informação bem interessante aqui, tá?
Então pessoal, o problema mais comum que vocês vão enfrentar no N8N é o problema de falta de memória
Você pode ir lá e dar mais memória pro container, tá?
Então é um problema mais fácil de contornar, tá bom?
Mas aqui pessoal, é importante entender o seguinte
Ele até coloca aqui pra vocês, ó, causas típicas
Há uns dois anos atrás, eu faço parte do Slack do N8N
E lá tem um canal que é privado pra algumas pessoas
E lá, há muito tempo atrás, surgiu o assunto do Node Function, o seu comedor de memória do N8N
Nesse mesmo Slack, logo depois, quando surgiu o Node Code
Também veio a informação lá, falou, ó pessoal, fica atento com o Node Code porque ele consome muita memória
E eu sempre falei isso pra galera nos vídeos, nos cursos
O meu primeiro curso, em 2021, eu já falei, ó gente, fica esperto com o Function Item aí
Porque ele consome memória
E a galera meio que fala assim, ah, sai da cabeça do Luiz
Né? Então assim, agora é bom que tá na documentação, pessoal, ó
Alguns nós consomem muita memória
O Node Code e o Node Function, mais antigo, pode aumentar significativamente o consumo de memória
Então agora é bom porque deixou de ser da cabeça do Luiz
Né? Porque eu não posso tirar print de lá, né?
Mas tudo que acontece lá eu passo pra vocês aqui
E aqui, pessoal, são as causas típicas dos maiores problemas do N8N
A primeira aqui, pessoal, é a quantidade do JSON
Ou seja, o tamanho do JSON
Já mostrei pra vocês que vocês têm essa opção aqui, ó
N8N Payload Size Max
16 megas
Pessoal, 16 megas de JSON
É muita, muita, muita informação
É muita coisa, pessoal, muito
Mas imagina uma coisa grande
É maior que isso daí
Tá? Então assim, 16 megas já é um absurdo
E você pode ir lá e colocar 128, 256
Só que vai ter que ter uma máquina grande
E o ideal, pessoal, é que você trabalhe com pouca informação
Já correu no Discord também
Que o editor do N8N, pessoal
Quando você tá rodando esse cara aqui, ó
Esse cara
Boa parte dele roda no seu browser
Porque ele é feito em Node, ele é feito em JavaScript
Então muito do que acontece aqui acontece no seu browser
Não acontece em produção
Tanto é que às vezes ele não funciona legal pra você aqui
No editor, mas roda legal pra você em produção
Porque alguma parte dele roda no seu navegador
E uma das causas do problema, pessoal, é o JSON
Tanto é que o N8N hoje
Se você for buscar um JSON muito grande
Ele vai exibir um alerta pra você
Que vai falar assim, ó
Esse JSON é muito grande
Você quer exibir de qualquer maneira
Pessoal, no meu Mac M1 ali, ó
Que é um processador bom
Ele frita às vezes pra poder exibir
Ele exibe tudo
Nunca tive um problema de não exibir
Mas ele liga até a ventoinha
Olha que é difícil ligar a ventoinha do Mac
Mas ele liga a ventoinha
Eu edito o vídeo
4K no da 20 e resolvo
Ele não liga a ventoinha
Mas o workflow do N8N
Ele vai ligar a ventoinha
Então, pessoal, fica muito atento, tá?
O grande problema hoje aí do N8N
Vai ser você ter um JSON muito grande
Se não tem como dividir o JSON
Vem aqui, ó
E aumenta o tamanho do payload, tá?
O segundo, né, pessoal
É que não tem a ver com JSON
Mas é a mesma regra
Dados binários
Um arquivo muito grande
Eu já vi gente trabalhando com vídeo no N8N
Então, assim, vai ficar gigante
Vai ficar um negócio absurdo ali
Pra você poder trabalhar
Então, fica atento, assim
Caso você trabalhe com arquivos binários
Também é importante vir aqui
E aumentar o tamanho do payload, tá bom?
Pessoal, a quantidade de nodes
Que você põe num fluxo
Eu fico impressionado às vezes
Com os vídeos que eu vejo da galera ali
Uns prints
Tem 50 nodes no workflow do cara
Evitar trabalhar assim
Regrinha básica da vida
Dividir para conquistar
Tá? Então, vamos fazer workflows menores
A gente vai ver que no curso
Depois vai ter uma parte do curso
De modularização
Que é pra usar lá
Um sub-workflows
Que vai ficar mais fácil
Pra vocês trabalharem, tá bom?
Então, é bom ficar atento
Isso daqui
E evitar de fazer
Workflows muito grandes, tá?
Funciona, pessoal
Funciona
Mas pode
Mas são causas típicas
De problemas, tá bom?
O node code
Que eu já falei pra vocês
E aqui, pessoal
É...
Aqui que eu falei pra vocês
Quando você roda
Um workflow
Ele fala aqui
Execuções manuais
Ou automáticas
De fluxo de trabalho
As execuções manuais
Aumentam o consumo de memória
Pois o NHN faz uma cópia
Dos dados
Para o front-end
Então, quando você põe
Um workflow em produção
Ele é mais leve
Do que quando você desenvolve ele
Por isso que às vezes
No desenvolvimento
Algo para de funcionar
Mas quando põe em produção
Funciona
Porque ele usa menos recursos
Tá bom?
Então, fica atento também
Com isso daí, tá gente?
É...
E aqui, pessoal
É a questão da concorrência
Fluxo de trabalhos
Rodando ao mesmo tempo
Tá?
Então, trabalhar bem
A concorrência
Lá dos seus workers
Para que eles tenham
CPU e memória
Para poder trabalhar
Tá bom?
E fazer o upgrade da máquina
Quando necessário
Tá bom?
Então, assim
É importante, pessoal
Que vocês
Pensem nisso, tá?
Pessoal
Um ponto importante
Também aqui
Sobre a manutenção dele
É você poder aumentar
A memória
Disponível para o NATN
Tá?
Então, ele até fala
Que quem tem o self-host
Tem a grande vantagem
De poder trabalhar melhor
A memória
Então, no curso
Eu coloco, tá pessoal
Um giga aqui, tá?
Mas eu cansei
De falar para vocês, tá gente?
Eu vou ser repetitivo
Porque é meu papel
Um giga para começar
Para começar
Para você poder rodar hoje
Tá?
Mas amanhã
Você pode vir aqui
E aumentar
Conforme é necessário
Conforme você vê
Que os seus workflows
Se estão respondendo
Estão dando erro
Você vai aumentando
A memória
Com o passar do tempo
Tá?
Reduza
O consumo de memória
Pessoal
Essa abordagem
É mais complexa
E significa
Reconstruir os seus workflows
Que estão causando problema
Essa sessão
Fornece algumas diretrizes
Sobre como reduzir o uso de memória
Divida os dados
Processados
Em pedaços menores
Por exemplo
Em vez de buscar
10 mil linhas
Em execução
Processa 200 cada vez
Usa a fila
Usa o splitting batch
Faz duas
Três chamadas
Na API
Usa uma paginação
Usa lá um limite
No banco de dados
Só não puxa pessoal
Dez mil de uma vez
Porque vai ter uma carga
Muito grande pra ele
Tá?
Evitar usar o
Node code
Sempre que possível
Né?
Então
Ele é pesadão
Ele carrega muita coisa
Muita biblioteca ali
Tá?
Então
Se der pra resolver
Com o set
Resolve com o set
Resolve com o rename keys
Resolve com o filter
Só usa o Node code
Quando for necessário mesmo
Tá gente?
Evite execuções manuais
A processar grandes
Quantidades de dados
Divida o fluxo
Em subfluxo de trabalho
E garanta que cada subfluxo
Retorne uma quantidade
Limitada de dados
Ao fluxo pai
Então a gente vai ver depois
Na hora de modularização
Como que você pode usar
Esse cara aqui
Que é o execute workflow
Então esse cara aqui
Ele ajuda muito
Ele é muito flexível
Pra que vocês possam trabalhar
Com subworkflows
E aí você melhora bem
O desempenho do NETN
Ele vai rodar uma thread
Com o pai
Vai abrir uma outra thread
Pro filho
Então você vai dividir
Muito mais o fluxo ali
A chance de dar trabalho
Também é bem menor
Tá?
Então pessoal
Fica só atento
Em relação a isso daí
Tá bom?
São dicas do próprio NETN
Eu vou deixar pra vocês
Aqui essa página
Como que vocês podem
Otimizar aí o seu NETN
Como que vocês podem
Montar melhor
Os seus workflows
E vamos ter bastante aulas
Sobre isso também
Ao longo do curso
