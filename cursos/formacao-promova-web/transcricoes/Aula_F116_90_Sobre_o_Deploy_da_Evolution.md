---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "7. Setup Evolution API 2"
tag: "#F116"
message_id: 118
tamanho_mb: 41.62
atualizado: 2026-10-19
---

# #F116 90. Sobre o Deploy da Evolution

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `7. Setup Evolution API 2`
- **Tamanho do Arquivo Original:** `41.62 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:11] Pessoal, e aqui a gente já passou pelas variáveis de ambiente da Evolution, tá? Então eu vou falar com vocês aqui um pouquinho sobre essa parte de deploy da aplicação, né?
[00:11 - 00:21] Antes de definitivamente rodar o stack lá no servidor. Pessoal, a Evolution ela roda no modo replicado, porém, porém com uma única réplica.
[00:21 - 00:38] Isso aqui é importante de entender. Eu não consigo subir duas Evolutions, né? Replicadas, porque pro WhatsApp seriam dois aparelhos com os mesmos tokens, as mesmas coisas, ou você ia receber um bloqueio, um ban, ou ele ia desconectar, porque não é assim que ele funciona.
[00:38 - 00:45] Não tem como eu ter dois aparelhos exatamente iguais na mesma conta, tá? Então, por isso que eu tenho que rodar como replicado, mas é uma réplica só.
[00:46 - 00:54] E aqui, pessoal, você pode escolher aonde você quer rodar, no seu manager, no seu worker. Aqui no curso, mais pra frente, a gente vai aprender a configurar a proxy.
[00:55 - 01:02] Então você vai poder rodar em qualquer máquina, mas a conexão mesmo, que será feita com o WhatsApp, ela vai ser feita pelo proxy.
[01:02 - 01:12] Então, independente de onde você roda, aí sim você pode rodar sua máquina na Retner, na Finlândia, pra pagar baratinho lá na Retner, porque as conexões serão feitas pelo proxy.
[01:12 - 01:23] Então, você pode ter o seu swarm aí, você pode ter uma única instância da Evolution, uma única instalação da Evolution, ali dentro, por várias instâncias, vários números conectados,
[01:23 - 01:26] e cada número deles com proxy diferente, funciona normal.
[01:27 - 01:33] Se você não vai usar proxy, aí já é arriscado usar sim, porque daí pode ser que um número atrapalhe todos os outros, né?
[01:33 - 01:35] Por causa do IP, por uma série de fatores ali.
[01:36 - 01:42] Mas você pode rodar em qualquer máquina do seu swarm aí, a sua Evolution.
[01:43 - 01:48] E eu recomendo, pessoal, que você logo de cara configure esse limite, que é o nosso limite padrão do curso.
[01:49 - 01:52] É um limite bem pequeno, eu sei, tá gente? Mas a ideia é essa mesmo.
[01:52 - 02:00] E vocês colocam lá uma CPU e um giga de memória pra começar a brincadeira, pra você observar como é que tá a Evolution.
[02:00 - 02:03] É pra dar conta, tá gente? É pra dar conta.
[02:03 - 02:11] Mas conforme vocês forem enviando mensagens, configurando integrações, adicionando novas instâncias, conectando mais número,
[02:11 - 02:17] dá uma olhadinha no Portainer, como é que tá o uso do CPU, uso de memória, pra ver se precisa vir aqui e aumentar.
[02:17 - 02:20] Com certeza, em algum momento, você vai vir aqui e vai ter que aumentar.
[02:21 - 02:25] Em relação ao Traffic, eu vou vir aqui e vou configurar esse meu endereço.
[02:25 - 02:28] No meu caso, eu coloquei como WSAPI, né?
[02:29 - 02:31] Então, ele tá como WSAPI.
[02:31 - 02:35] Eu tenho que vir aqui no Traffic e digitar aquele mesmo endereço lá em cima.
[02:35 - 02:40] Eu tenho que vir aqui e colocar aqui no meu Traffic, WSAPI.agencia5.
[02:40 - 02:42] Você vai pôr o seu endereço aqui, tá gente?
[02:42 - 02:45] Eu recebi algumas mensagens de pessoas que querem colocar no meu domínio.
[02:46 - 02:50] Não, tem que ser no seu domínio que tem que colocar esse endereço aqui, tá?
[02:50 - 02:56] Então, qualquer mensagem que chegar nesse endereço aqui, o Traffic vai encaminhar para esse nosso serviço, Evolution 2.
[02:57 - 03:03] Lembrando que se você modificar o nome aqui em cima, mudou esse nome aqui, colocou Evolution 3,
[03:04 - 03:07] você vai ter que vir aqui embaixo e mudar em todinho, todinho tá aqui, ó.
[03:07 - 03:09] O legal do WS Code é que ele já mostra, né?
[03:09 - 03:15] O que você seleciona, ele já mostra as ocorrências e aonde você tem que vir aqui e modificar, tá bom?
[03:16 - 03:18] E aqui, pessoal, tem também o volume.
[03:18 - 03:21] Eu falei no comecinho do curso com vocês que eu ia explicar, né?
[03:21 - 03:24] Como eu vou salvar tudo no minio, então eu não preciso de volume.
[03:24 - 03:27] Ele vai fazer só um cache bem rápido aqui no disco.
[03:28 - 03:32] Então, eu deixei aqui só para poder ter mesmo esse volume como cache mesmo, tá?
[03:32 - 03:39] Mas, em teoria, você poderia totalmente remover esse volume aqui, que a Evolution ia funcionar normal para vocês.
[03:39 - 03:40] E a rede, né, gente?
[03:40 - 03:44] Lembrando, de novo, para não faltar aí com vocês, né?
[03:45 - 03:50] Até então, nos três primeiros cursos nossos, era Network Public.
[03:50 - 03:52] Agora é Network Swarm Public.
[03:52 - 03:56] Se o seu servidor está configurado como Network Public, é só você vir aqui e mudar.
[03:56 - 04:00] Mudou lá em cima no Stack e mudou aqui embaixo no Networks.
[04:00 - 04:00] Só isso.
[04:01 - 04:04] E está tudo pronto para você poder rodar a Evolution no seu servidor.
[04:04 - 04:05] Sim.

---

## 📄 Transcrição Integral Contínua

Pessoal, e aqui a gente já passou pelas variáveis de ambiente da Evolution, tá? Então eu vou falar com vocês aqui um pouquinho sobre essa parte de deploy da aplicação, né?
Antes de definitivamente rodar o stack lá no servidor. Pessoal, a Evolution ela roda no modo replicado, porém, porém com uma única réplica.
Isso aqui é importante de entender. Eu não consigo subir duas Evolutions, né? Replicadas, porque pro WhatsApp seriam dois aparelhos com os mesmos tokens, as mesmas coisas, ou você ia receber um bloqueio, um ban, ou ele ia desconectar, porque não é assim que ele funciona.
Não tem como eu ter dois aparelhos exatamente iguais na mesma conta, tá? Então, por isso que eu tenho que rodar como replicado, mas é uma réplica só.
E aqui, pessoal, você pode escolher aonde você quer rodar, no seu manager, no seu worker. Aqui no curso, mais pra frente, a gente vai aprender a configurar a proxy.
Então você vai poder rodar em qualquer máquina, mas a conexão mesmo, que será feita com o WhatsApp, ela vai ser feita pelo proxy.
Então, independente de onde você roda, aí sim você pode rodar sua máquina na Retner, na Finlândia, pra pagar baratinho lá na Retner, porque as conexões serão feitas pelo proxy.
Então, você pode ter o seu swarm aí, você pode ter uma única instância da Evolution, uma única instalação da Evolution, ali dentro, por várias instâncias, vários números conectados,
e cada número deles com proxy diferente, funciona normal.
Se você não vai usar proxy, aí já é arriscado usar sim, porque daí pode ser que um número atrapalhe todos os outros, né?
Por causa do IP, por uma série de fatores ali.
Mas você pode rodar em qualquer máquina do seu swarm aí, a sua Evolution.
E eu recomendo, pessoal, que você logo de cara configure esse limite, que é o nosso limite padrão do curso.
É um limite bem pequeno, eu sei, tá gente? Mas a ideia é essa mesmo.
E vocês colocam lá uma CPU e um giga de memória pra começar a brincadeira, pra você observar como é que tá a Evolution.
É pra dar conta, tá gente? É pra dar conta.
Mas conforme vocês forem enviando mensagens, configurando integrações, adicionando novas instâncias, conectando mais número,
dá uma olhadinha no Portainer, como é que tá o uso do CPU, uso de memória, pra ver se precisa vir aqui e aumentar.
Com certeza, em algum momento, você vai vir aqui e vai ter que aumentar.
Em relação ao Traffic, eu vou vir aqui e vou configurar esse meu endereço.
No meu caso, eu coloquei como WSAPI, né?
Então, ele tá como WSAPI.
Eu tenho que vir aqui no Traffic e digitar aquele mesmo endereço lá em cima.
Eu tenho que vir aqui e colocar aqui no meu Traffic, WSAPI.agencia5.
Você vai pôr o seu endereço aqui, tá gente?
Eu recebi algumas mensagens de pessoas que querem colocar no meu domínio.
Não, tem que ser no seu domínio que tem que colocar esse endereço aqui, tá?
Então, qualquer mensagem que chegar nesse endereço aqui, o Traffic vai encaminhar para esse nosso serviço, Evolution 2.
Lembrando que se você modificar o nome aqui em cima, mudou esse nome aqui, colocou Evolution 3,
você vai ter que vir aqui embaixo e mudar em todinho, todinho tá aqui, ó.
O legal do WS Code é que ele já mostra, né?
O que você seleciona, ele já mostra as ocorrências e aonde você tem que vir aqui e modificar, tá bom?
E aqui, pessoal, tem também o volume.
Eu falei no comecinho do curso com vocês que eu ia explicar, né?
Como eu vou salvar tudo no minio, então eu não preciso de volume.
Ele vai fazer só um cache bem rápido aqui no disco.
Então, eu deixei aqui só para poder ter mesmo esse volume como cache mesmo, tá?
Mas, em teoria, você poderia totalmente remover esse volume aqui, que a Evolution ia funcionar normal para vocês.
E a rede, né, gente?
Lembrando, de novo, para não faltar aí com vocês, né?
Até então, nos três primeiros cursos nossos, era Network Public.
Agora é Network Swarm Public.
Se o seu servidor está configurado como Network Public, é só você vir aqui e mudar.
Mudou lá em cima no Stack e mudou aqui embaixo no Networks.
Só isso.
E está tudo pronto para você poder rodar a Evolution no seu servidor.
Sim.
