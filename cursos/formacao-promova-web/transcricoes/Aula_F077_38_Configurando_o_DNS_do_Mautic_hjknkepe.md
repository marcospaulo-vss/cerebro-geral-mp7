---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "4. Mautic"
tag: "#F077"
message_id: 79
tamanho_mb: 33.34
atualizado: 2026-10-19
---

# #F077 38. Configurando o DNS do Mautic - hjknkepe

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `4. Mautic`
- **Tamanho do Arquivo Original:** `33.34 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:11] Depois que você configurou o seu stack, então você já veio aqui e definiu tudo certinho, configurou as variáveis de ambiente, colocou aqui o endereço do seu Mautic, vamos fazer o que?
[00:11 - 00:26] Vamos primeiro, pessoal, lançar o DNS dele, então vocês vão vir aqui no seu Cloudflare, ou no sistema que vocês usam de DNS, e vamos lançar aqui o registro, então no meu caso, pessoal, pode ver aqui no meu stack, que eu optei por esse nome aqui,
[00:27 - 00:30] mktagenciacinca.com.br
[00:30 - 00:32] então, no meu caso aqui é um CNAME
[00:32 - 00:34] chamado MKT
[00:34 - 00:40] esse CNAME vai apontar para o meu manager aqui, meu manager 01
[00:40 - 00:40] aqui, ó
[00:40 - 00:47] Luiz, posso pôr o IP? Pode, pessoal, está no curso, eu falei para vocês, eu gosto de usar CNAME
[00:47 - 00:49] porque eu acho que é mais prático, mais rápido
[00:49 - 00:54] de propagar o DNS, de gerenciar tudo, se você quiser lançar os IPs também, não tem problema, tá?
[00:54 - 00:57] talvez o Cloudflare lance alguma mensagem para você depois de um tempo
[00:57 - 01:03] por causa de ter muito IP ali, né? Porque realmente não é uma boa prática, mas está tranquilo ele pausar
[01:03 - 01:05] na descrição, né pessoal?
[01:05 - 01:07] esse aqui é o Maltic
[01:07 - 01:09] ferramenta
[01:09 - 01:12] de automação
[01:12 - 01:16] lembrando sempre, pessoal, que você documenta
[01:16 - 01:17] para outros
[01:17 - 01:19] e para você no futuro
[01:19 - 01:22] eu, por exemplo, sou extremamente esquecido
[01:22 - 01:24] né, eu sou esquecido
[01:24 - 01:26] de um ponto de esquecer mesmo
[01:26 - 01:26] tudo assim, sabe?
[01:27 - 01:28] é, eu documento aqui, ó
[01:28 - 01:30] porque eu falo, o que é esse meu MKT aqui mesmo?
[01:31 - 01:32] ah, tá, é o Maltic
[01:32 - 01:33] lá, o de automação de marketing
[01:33 - 01:35] o que é esse DB mesmo aqui?
[01:35 - 01:37] ah, é o acesso rápido aos bancos
[01:37 - 01:38] o que é o painel?
[01:39 - 01:39] ah, é o portainer
[01:40 - 01:42] então, pessoal, você documenta
[01:42 - 01:43] para outros
[01:43 - 01:44] da sua equipe
[01:44 - 01:46] um terceiro
[01:46 - 01:48] e documenta também para você no futuro, tá?
[01:48 - 01:48] você no futuro
[01:48 - 01:51] vai fazer muita coisa até lá
[01:51 - 01:52] se Deus quiser, né?
[01:52 - 01:53] e você não vai lembrar
[01:53 - 01:55] porque que tem esse MKT aqui, tá bom?
[01:55 - 01:57] por isso que vocês vão sempre vir aqui
[01:57 - 01:58] e documentar
[01:58 - 02:00] e aí, pessoal, eu vou fazer o quê?
[02:00 - 02:01] eu vou abrir aqui o MX2Box
[02:01 - 02:04] o link dele está aqui na descrição para vocês, tá?
[02:04 - 02:05] eu gosto de utilizar ele
[02:05 - 02:07] pode ser qualquer outro sistema
[02:07 - 02:09] que verifica a propagação
[02:09 - 02:10] como eu lancei um CNAME
[02:10 - 02:12] então eu vou vir aqui no cantinho, ó
[02:12 - 02:13] CNAME LOCAP
[02:13 - 02:14] e eu vou aguardar, pessoal
[02:14 - 02:16] pode ser que demore
[02:16 - 02:18] para propagar
[02:18 - 02:19] aqui no curso mesmo
[02:19 - 02:20] recentemente que demorou
[02:20 - 02:21] mais de meia hora
[02:21 - 02:22] para poder propagar
[02:22 - 02:24] e olha que o Cloudflare é rápido, tá gente?
[02:24 - 02:25] ele é bem rápido mesmo
[02:25 - 02:26] para propagar
[02:26 - 02:27] então eu vou primeiro
[02:27 - 02:28] ter que esperar
[02:28 - 02:30] aparecer aqui
[02:30 - 02:32] que o DNS existe
[02:32 - 02:33] tá?
[02:33 - 02:34] enquanto ele não mostrar
[02:34 - 02:35] para mim que ele existe
[02:35 - 02:36] eu não vou poder continuar
[02:36 - 02:38] com a instalação
[02:38 - 02:38] porque senão, pessoal
[02:38 - 02:39] não gera o SSL
[02:39 - 02:40] tá?
[02:40 - 02:41] então aqui, por exemplo
[02:41 - 02:42] já propagou
[02:42 - 02:42] tá?
[02:42 - 02:44] então o Cloudflare voltou a ficar
[02:44 - 02:46] do jeitinho que a gente gosta
[02:46 - 02:46] né?
[02:46 - 02:47] já lançou aqui, ó
[02:47 - 02:48] MKT Agência 5
[02:48 - 02:49] apontando para o meu manager 1
[02:49 - 02:51] significa que o DNS
[02:51 - 02:52] foi propagado, tá gente?
[02:52 - 02:53] então
[02:53 - 02:54] Luiz, coloquei aqui, ó
[02:54 - 02:55] apareceu
[02:55 - 02:57] DNS Record Not Found
[02:57 - 02:58] vai ter que esperar
[02:58 - 02:59] pessoal
[02:59 - 03:00] espera o tempo aí
[03:00 - 03:02] não lança lá o stack
[03:02 - 03:03] sem ter o DNS
[03:03 - 03:04] porque senão
[03:04 - 03:05] ele não vai gerar o SSL
[03:05 - 03:06] e cada vez que ele tentar
[03:06 - 03:07] gerar o SSL
[03:07 - 03:08] e não ter o DNS
[03:08 - 03:10] você ganha 15 minutos
[03:10 - 03:11] de punição
[03:11 - 03:12] do Let's Encrypt
[03:12 - 03:13] então você vai ter que esperar
[03:13 - 03:13] um tempão aí
[03:13 - 03:15] para poder configurar
[03:15 - 03:15] o seu
[03:15 - 03:17] o seu SSL
[03:17 - 03:18] e o Let's Encrypt
[03:18 - 03:19] pessoal
[03:19 - 03:20] a cada 4 tentativas
[03:20 - 03:22] ele dá 24 horas de punição
[03:22 - 03:24] então se ele tentar agora
[03:24 - 03:25] 4 vezes
[03:25 - 03:26] não conseguir
[03:26 - 03:27] só amanhã
[03:27 - 03:28] então
[03:28 - 03:29] faz primeiro isso aqui
[03:29 - 03:30] segura um pouco a ansiedade
[03:30 - 03:31] tá gente?
[03:31 - 03:33] lança aqui o DNS primeiro
[03:33 - 03:34] espera propagar
[03:34 - 03:34] acessa aqui
[03:34 - 03:36] verifica se existe
[03:36 - 03:37] Luiz apareceu
[03:37 - 03:38] beleza pessoal
[03:38 - 03:39] vai aparecer essa mensagem
[03:39 - 03:40] ó
[03:40 - 03:42] DNS Record Published
[03:42 - 03:44] DNS Record Found
[03:44 - 03:45] e tá aqui em cima
[03:45 - 03:46] mostrando DNS
[03:46 - 03:47] aí sim
[03:47 - 03:48] você vai poder continuar
[03:48 - 03:49] aqui com a aula

---

## 📄 Transcrição Integral Contínua

Depois que você configurou o seu stack, então você já veio aqui e definiu tudo certinho, configurou as variáveis de ambiente, colocou aqui o endereço do seu Mautic, vamos fazer o que?
Vamos primeiro, pessoal, lançar o DNS dele, então vocês vão vir aqui no seu Cloudflare, ou no sistema que vocês usam de DNS, e vamos lançar aqui o registro, então no meu caso, pessoal, pode ver aqui no meu stack, que eu optei por esse nome aqui,
mktagenciacinca.com.br
então, no meu caso aqui é um CNAME
chamado MKT
esse CNAME vai apontar para o meu manager aqui, meu manager 01
aqui, ó
Luiz, posso pôr o IP? Pode, pessoal, está no curso, eu falei para vocês, eu gosto de usar CNAME
porque eu acho que é mais prático, mais rápido
de propagar o DNS, de gerenciar tudo, se você quiser lançar os IPs também, não tem problema, tá?
talvez o Cloudflare lance alguma mensagem para você depois de um tempo
por causa de ter muito IP ali, né? Porque realmente não é uma boa prática, mas está tranquilo ele pausar
na descrição, né pessoal?
esse aqui é o Maltic
ferramenta
de automação
lembrando sempre, pessoal, que você documenta
para outros
e para você no futuro
eu, por exemplo, sou extremamente esquecido
né, eu sou esquecido
de um ponto de esquecer mesmo
tudo assim, sabe?
é, eu documento aqui, ó
porque eu falo, o que é esse meu MKT aqui mesmo?
ah, tá, é o Maltic
lá, o de automação de marketing
o que é esse DB mesmo aqui?
ah, é o acesso rápido aos bancos
o que é o painel?
ah, é o portainer
então, pessoal, você documenta
para outros
da sua equipe
um terceiro
e documenta também para você no futuro, tá?
você no futuro
vai fazer muita coisa até lá
se Deus quiser, né?
e você não vai lembrar
porque que tem esse MKT aqui, tá bom?
por isso que vocês vão sempre vir aqui
e documentar
e aí, pessoal, eu vou fazer o quê?
eu vou abrir aqui o MX2Box
o link dele está aqui na descrição para vocês, tá?
eu gosto de utilizar ele
pode ser qualquer outro sistema
que verifica a propagação
como eu lancei um CNAME
então eu vou vir aqui no cantinho, ó
CNAME LOCAP
e eu vou aguardar, pessoal
pode ser que demore
para propagar
aqui no curso mesmo
recentemente que demorou
mais de meia hora
para poder propagar
e olha que o Cloudflare é rápido, tá gente?
ele é bem rápido mesmo
para propagar
então eu vou primeiro
ter que esperar
aparecer aqui
que o DNS existe
tá?
enquanto ele não mostrar
para mim que ele existe
eu não vou poder continuar
com a instalação
porque senão, pessoal
não gera o SSL
tá?
então aqui, por exemplo
já propagou
tá?
então o Cloudflare voltou a ficar
do jeitinho que a gente gosta
né?
já lançou aqui, ó
MKT Agência 5
apontando para o meu manager 1
significa que o DNS
foi propagado, tá gente?
então
Luiz, coloquei aqui, ó
apareceu
DNS Record Not Found
vai ter que esperar
pessoal
espera o tempo aí
não lança lá o stack
sem ter o DNS
porque senão
ele não vai gerar o SSL
e cada vez que ele tentar
gerar o SSL
e não ter o DNS
você ganha 15 minutos
de punição
do Let's Encrypt
então você vai ter que esperar
um tempão aí
para poder configurar
o seu
o seu SSL
e o Let's Encrypt
pessoal
a cada 4 tentativas
ele dá 24 horas de punição
então se ele tentar agora
4 vezes
não conseguir
só amanhã
então
faz primeiro isso aqui
segura um pouco a ansiedade
tá gente?
lança aqui o DNS primeiro
espera propagar
acessa aqui
verifica se existe
Luiz apareceu
beleza pessoal
vai aparecer essa mensagem
ó
DNS Record Published
DNS Record Found
e tá aqui em cima
mostrando DNS
aí sim
você vai poder continuar
aqui com a aula
