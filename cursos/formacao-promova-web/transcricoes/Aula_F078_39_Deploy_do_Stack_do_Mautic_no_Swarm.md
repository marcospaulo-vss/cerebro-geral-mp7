---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "4. Mautic"
tag: "#F078"
message_id: 80
tamanho_mb: 63.14
atualizado: 2026-10-19
---

# #F078 39. Deploy do Stack do Mautic no Swarm

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `4. Mautic`
- **Tamanho do Arquivo Original:** `63.14 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:13] Pessoal, e agora que o DNS está propagado, então o meu stack está pronto, o DNS está propagado, você aguardou e esperou chegar a hora de propagar o DNS, vamos lançar ele efetivamente no nosso Swarm.
[00:14 - 00:21] Então pessoal, de novo, aquela mesma regrinha de sempre, para que vocês não esqueçam, eu preciso passar para vocês isso daqui.
[00:21 - 00:39] Tenham uma cópia do seu stack na sua máquina, copiem o texto e colem no Portainer, jamais editem direto no Portainer, por diversos motivos, o Portainer pode não abrir, o próprio Portainer pode travar, pode acontecer uma série de problemas nesse caminho aí e vocês não podem ficar sem o stack.
[00:39 - 00:45] Então, uma cópia na sua máquina e aí você vai lá e edita ele no Portainer, tá gente?
[00:45 - 00:59] Então eu vou copiar aqui o meu stack, já propagou o DNS, tudo certinho, eu vou abrir meu Portainer aqui pessoal, eu vou acessar o meu manager, eu vou vir em stacks, adicionar stack e eu vou colar aqui.
[00:59 - 01:09] Lembrando pessoal, que o Maltic já faz o servicinho para a gente de criar o banco lá no MySQL, o Maltic não usa Redis, nada disso, é só o Maltic e o MySQL, tá bom?
[01:09 - 01:20] Então eu já tenho aqui o MySQL rodando, a gente já configurou no curso o nosso MySQL, tem lá o WordPress rodando já nesse MySQL também, eu defini aqui o nome do meu banco de dados como Maltic mesmo, né?
[01:21 - 01:26] Então vai ficar mais simples de eu poder identificar esse nome aí, tá?
[01:26 - 01:33] Então tá aqui ó, o stack pessoal, eu sigo sempre o mesmo padrão, o nome do meu serviço vai ser o nome do meu stack, tá?
[01:33 - 01:34] Luiz, posso mudar?
[01:35 - 01:39] Fica à vontade pessoal, eu gosto de seguir esse padrão porque eu acho que é mais fácil para mim.
[01:39 - 01:47] Lembrando pessoal, isso aqui também é uma espécie de documentação, você no futuro talvez identifique melhor esse setup se você trabalhar assim, tá bom?
[01:48 - 01:53] Então vem aqui, eu vou tirar aqui o Access Control e vou dar um deploy nele.
[01:54 - 01:57] O Swarm vai fazer aquele velho trabalhinho de sempre, né?
[01:57 - 01:59] Você pode vir aqui em Services e acompanhar, ó.
[01:59 - 02:03] Vai ficar como Preparing, ele tá baixando lá a imagem, né?
[02:03 - 02:07] Vai baixar ali a imagem do Maltic no meu servidor, vai iniciar o container.
[02:08 - 02:11] Quando iniciar, fica como Running, tá?
[02:11 - 02:15] Então quando tiver como Running ali, significa que começou a rodar o Maltic.
[02:15 - 02:21] Como é a primeira vez agora, pessoal, ele vai fazer para mim a instalação, configuração do Maltic,
[02:21 - 02:25] aquelas variáveis de ambiente vão ser incluídas no arquivo de configuração do Maltic
[02:25 - 02:31] e no final da conta você vai ter o Maltic pronto, prontinho para poder vir e fazer login nele, tá?
[02:31 - 02:32] Então tá como Running.
[02:32 - 02:37] Vamos vir aqui em Containers, Maltic, vamos olhar aqui os logs dele.
[02:38 - 02:42] Olha lá, pessoal, ó, eu vou vir aqui em cima e eu vou tirar essa opçãozinha aqui, tá?
[02:42 - 02:47] Esse auto-refresh, porque senão, pessoal, ele fica posicionando aqui a tela e fica difícil para poder acompanhar.
[02:48 - 02:51] Mas vamos pegar do começo o log do Maltic, pessoal, olha lá, ó.
[02:51 - 02:53] Maltic not found.
[02:53 - 02:56] Ok, pessoal, acabei de instalar o Maltic, eu não tenho o Maltic ali ainda mesmo, né?
[02:57 - 03:04] Aí ele vem, ó, o Maltic fez download e foi copiado, garantindo que o banco de dados está presente.
[03:04 - 03:07] Não tinha o banco de dados, o Maltic foi lá e criou para mim.
[03:08 - 03:14] Aí ele vem aqui, pessoal, ó, e mostra, ó, hostname, database name, username e senha, beleza?
[03:16 - 03:18] Criando um novo Maltic, olha lá, ó.
[03:20 - 03:23] Aí ele vem aqui e configura, ó, o Maltic não está instalado.
[03:23 - 03:28] Ele vem aqui e vai instalar o Maltic para mim com aquele usuário e senha que eu forneci para ele, ó.
[03:28 - 03:32] Criou o banco, carregou o banco, rodou o migrations, fez tudo, ó.
[03:32 - 03:41] Chegou no final, pessoal, ó, instalação completa, Chrome ativada, iniciando o Maltic, meu Maltic está pronto para poder ser acessado.
[03:41 - 03:50] Então eu posso vir aqui, por exemplo, agora, ó, e digitar mktagenciacinca.com.br.
[03:51 - 03:54] Eu vou cair aqui na tela de login do Maltic, tá, gente?
[03:54 - 03:59] Então, prontinho, pode ver que é bem simples, bem prático de instalar.
[03:59 - 04:08] Pessoal, aqui no Maltic é sempre importante, assim que você instalar ele, que você vem aqui, ó, e dá uma olhadinha nos logs para você garantir.
[04:08 - 04:14] Pode ver como eu abri já aqui a URL dele, ele já encheu meu log de um monte de coisa já, né, ó.
[04:14 - 04:23] Então já encheu meu log aqui de informações, então eu prefiro instalar o Maltic e antes de eu tentar abrir ele, eu já vim aqui e já olho, o meu log está mais limpinho, tá, gente?
[04:23 - 04:29] Então é uma dica para vocês de experiência aí, vai ficar muito mais prático para vocês fazerem assim.
[04:29 - 04:37] Então instalou o Maltic, primeira vez, pessoal, já corre aqui, olha, vê lá o passo a passo que ele mostrou para você ali, deu tudo certo, acessa.
[04:37 - 04:41] Se tiver qualquer erro, pessoal, na configuração, no banco, vocês não vão ver cada login.
[04:42 - 04:47] Se você não, ou então vai mostrar um homenzinho assim, e encontrei um erro.
[04:48 - 04:50] Então, deu login, é sinal que deu certo.
[04:51 - 04:56] Algo deu errado, pessoal, vocês vão ver o Maltibot, né, que é uma mensagenzinha de erro, tá bom?
[04:56 - 05:01] Mas se você seguir esse passo a passo aqui, pessoal, vai dar tudo certinho, o container dele é muito bem feito.

---

## 📄 Transcrição Integral Contínua

Pessoal, e agora que o DNS está propagado, então o meu stack está pronto, o DNS está propagado, você aguardou e esperou chegar a hora de propagar o DNS, vamos lançar ele efetivamente no nosso Swarm.
Então pessoal, de novo, aquela mesma regrinha de sempre, para que vocês não esqueçam, eu preciso passar para vocês isso daqui.
Tenham uma cópia do seu stack na sua máquina, copiem o texto e colem no Portainer, jamais editem direto no Portainer, por diversos motivos, o Portainer pode não abrir, o próprio Portainer pode travar, pode acontecer uma série de problemas nesse caminho aí e vocês não podem ficar sem o stack.
Então, uma cópia na sua máquina e aí você vai lá e edita ele no Portainer, tá gente?
Então eu vou copiar aqui o meu stack, já propagou o DNS, tudo certinho, eu vou abrir meu Portainer aqui pessoal, eu vou acessar o meu manager, eu vou vir em stacks, adicionar stack e eu vou colar aqui.
Lembrando pessoal, que o Maltic já faz o servicinho para a gente de criar o banco lá no MySQL, o Maltic não usa Redis, nada disso, é só o Maltic e o MySQL, tá bom?
Então eu já tenho aqui o MySQL rodando, a gente já configurou no curso o nosso MySQL, tem lá o WordPress rodando já nesse MySQL também, eu defini aqui o nome do meu banco de dados como Maltic mesmo, né?
Então vai ficar mais simples de eu poder identificar esse nome aí, tá?
Então tá aqui ó, o stack pessoal, eu sigo sempre o mesmo padrão, o nome do meu serviço vai ser o nome do meu stack, tá?
Luiz, posso mudar?
Fica à vontade pessoal, eu gosto de seguir esse padrão porque eu acho que é mais fácil para mim.
Lembrando pessoal, isso aqui também é uma espécie de documentação, você no futuro talvez identifique melhor esse setup se você trabalhar assim, tá bom?
Então vem aqui, eu vou tirar aqui o Access Control e vou dar um deploy nele.
O Swarm vai fazer aquele velho trabalhinho de sempre, né?
Você pode vir aqui em Services e acompanhar, ó.
Vai ficar como Preparing, ele tá baixando lá a imagem, né?
Vai baixar ali a imagem do Maltic no meu servidor, vai iniciar o container.
Quando iniciar, fica como Running, tá?
Então quando tiver como Running ali, significa que começou a rodar o Maltic.
Como é a primeira vez agora, pessoal, ele vai fazer para mim a instalação, configuração do Maltic,
aquelas variáveis de ambiente vão ser incluídas no arquivo de configuração do Maltic
e no final da conta você vai ter o Maltic pronto, prontinho para poder vir e fazer login nele, tá?
Então tá como Running.
Vamos vir aqui em Containers, Maltic, vamos olhar aqui os logs dele.
Olha lá, pessoal, ó, eu vou vir aqui em cima e eu vou tirar essa opçãozinha aqui, tá?
Esse auto-refresh, porque senão, pessoal, ele fica posicionando aqui a tela e fica difícil para poder acompanhar.
Mas vamos pegar do começo o log do Maltic, pessoal, olha lá, ó.
Maltic not found.
Ok, pessoal, acabei de instalar o Maltic, eu não tenho o Maltic ali ainda mesmo, né?
Aí ele vem, ó, o Maltic fez download e foi copiado, garantindo que o banco de dados está presente.
Não tinha o banco de dados, o Maltic foi lá e criou para mim.
Aí ele vem aqui, pessoal, ó, e mostra, ó, hostname, database name, username e senha, beleza?
Criando um novo Maltic, olha lá, ó.
Aí ele vem aqui e configura, ó, o Maltic não está instalado.
Ele vem aqui e vai instalar o Maltic para mim com aquele usuário e senha que eu forneci para ele, ó.
Criou o banco, carregou o banco, rodou o migrations, fez tudo, ó.
Chegou no final, pessoal, ó, instalação completa, Chrome ativada, iniciando o Maltic, meu Maltic está pronto para poder ser acessado.
Então eu posso vir aqui, por exemplo, agora, ó, e digitar mktagenciacinca.com.br.
Eu vou cair aqui na tela de login do Maltic, tá, gente?
Então, prontinho, pode ver que é bem simples, bem prático de instalar.
Pessoal, aqui no Maltic é sempre importante, assim que você instalar ele, que você vem aqui, ó, e dá uma olhadinha nos logs para você garantir.
Pode ver como eu abri já aqui a URL dele, ele já encheu meu log de um monte de coisa já, né, ó.
Então já encheu meu log aqui de informações, então eu prefiro instalar o Maltic e antes de eu tentar abrir ele, eu já vim aqui e já olho, o meu log está mais limpinho, tá, gente?
Então é uma dica para vocês de experiência aí, vai ficar muito mais prático para vocês fazerem assim.
Então instalou o Maltic, primeira vez, pessoal, já corre aqui, olha, vê lá o passo a passo que ele mostrou para você ali, deu tudo certo, acessa.
Se tiver qualquer erro, pessoal, na configuração, no banco, vocês não vão ver cada login.
Se você não, ou então vai mostrar um homenzinho assim, e encontrei um erro.
Então, deu login, é sinal que deu certo.
Algo deu errado, pessoal, vocês vão ver o Maltibot, né, que é uma mensagenzinha de erro, tá bom?
Mas se você seguir esse passo a passo aqui, pessoal, vai dar tudo certinho, o container dele é muito bem feito.
