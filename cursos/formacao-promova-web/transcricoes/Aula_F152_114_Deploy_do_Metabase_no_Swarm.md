---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "11. Metabase"
tag: "#F152"
message_id: 154
tamanho_mb: 62.22
atualizado: 2026-10-19
---

# #F152 114. Deploy do Metabase no Swarm

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `11. Metabase`
- **Tamanho do Arquivo Original:** `62.22 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:26] E aí pessoal, vou rodar então o meu MetaBase lá no meu servidor, eu vou selecionar ele aqui, já fiz toda a modificação e vamos lá pessoal, de novo, só para não ficar, para eu não esquecer e para ficar chato, não mexe no seu stack direto no Portainer, mexe no seu stack direto na sua máquina, para que você não perca o seu stack, você não pode perder o stack, um gestor de VPS, um gestor de aplicação, não pode perder stack.
[00:26 - 00:55] Então tem que estar na sua máquina aí, copia lá para o seu Google Drive, joga no Git, o que você quiser, só que não deixa ele só no Portainer, eu vou copiar e colar ele lá no Portainer, então copiei aqui, lancei DNS, criei o banco, vou vir aqui no meu Portainer e eu vou colar o meu stack do MetaBase, eu vou vir aqui e eu vou colocar o meu nome do stack com o mesmo nome do serviço, é um padrão que eu uso aqui no curso, que eu acho que vai ficar muito bom para vocês seguirem também,
[00:55 - 01:16] e eu vou apertar o deploy, deploy the stack, pessoal, o bichinho é nervoso também, deixa eu ver o tamanho dele aqui, vamos ver, o tamanho da criança, 490 MB, tem ele aqui, então não é lá também um, olha, ele faz, nossa, ele é infinitamente mais complexo do que o Cal,
[01:16 - 01:19] e ele tem um terço do tamanho do Cal, como é que pode, né?
[01:21 - 01:35] Então em algum momento vai surgir aqui o, ele vai baixar a imagem, olha lá, já baixou a imagem, já estamos running, está aqui o meu MetaBase, eu vou clicar nele, eu vou pôr em logs e eu vou acompanhar tudo aqui, vamos ver aqui,
[01:35 - 01:50] Ele, pessoal, ele é muito verboso, ou seja, tudo que ele fizer, ele vai escrever aqui, tudo, tudo, tudo, tudo, tudo que ele fizer, ele vai escrever aqui, olha lá, então começou a rodar migrations, rodou 50 migrations, tudo, isso aqui é um,
[01:51 - 02:09] Ele demora, pessoal, quase que um minuto para subir, então não é assim, rodou o stack e já vai no endereço dele, tem que abrir o console e esperar vir até o final, a hora que você viu que não escreveu mais nenhuma linha ali, significa que ele rodou, aí sim eu posso ir lá e abrir o endereço dele, senão ele não vai abrir, não vai funcionar, tá gente?
[02:09 - 02:26] Ele tem que esperar esse processo aqui, ele é um sistema muito, muito, muito carregado, ele faz muita operação antes de se iniciar, então vocês vão ter que ter esse cuidado aí, esses detalhes, né, de vocês aguardarem isso daqui, tá?
[02:26 - 02:49] Não vai ser um papum ali de falar assim, ó Luiz, rodei e abriu, não, rodou, espera, pega um cafezinho lá, enche a garrafa de água, vamos lá encher a garrafa de água lá, faz um cafezinho, ó, que você voltar e você vai abrir a interface dele, então vamos ver se vai abrir, reports agenciacinca.com.br, abriu, ó,
[02:50 - 03:01] Às vezes, pessoal, ele até abre isso daqui, mas se ele não terminou de carregar, quando você clicar no botão, ele não vai continuar, então se abriu e não continuou, é porque ele não carregou ainda, tá?
[03:02 - 03:19] No meu caso aqui, ó, já deu tudo certinho, já tá funcionando, então eu vou vir aqui, eu vou pôr em português do Brasil, vou mostrar o nosso idioma aqui, ó, português do Brasil, totalmente localizado, muito bom, muito bonito a interface dele, todo o sistema devia ser assim, todo o sistema devia ser assim,
[03:20 - 03:22] Como devemos te chamar? Luiz
[03:22 - 03:26] Oliveira
[03:26 - 03:31] Fonseca, vamos pôr aqui Luiz Eduardo
[03:31 - 03:35] Meu e-mail
[03:35 - 03:37] Luiz
[03:37 - 03:38] É o f
[03:38 - 03:40] Arroba gmail.com
[03:40 - 03:41] Nome da empresa
[03:41 - 03:46] PromovaWeb, você vai pôr o nome da sua empresa aí, não é PromovaWeb, tá?
[03:46 - 03:49] Vamos criar uma senha aqui, vamos lá no nosso
[03:49 - 03:50] Avast lá
[03:50 - 03:57] É que se eu criar pelo meu One Password ele vai salvar a senha já, eu não quero que ele salve a senha
[03:57 - 04:00] Vamos colar aqui, vamos ver se ele vai aceitar
[04:00 - 04:01] Opa
[04:01 - 04:03] Foi, hein?
[04:04 - 04:08] Para que você usará o MetaBase? Boa pergunta
[04:08 - 04:12] Análise de auto-atendimento para minha própria empresa
[04:12 - 04:13] Perfeito, é isso mesmo, cara
[04:13 - 04:19] Pessoal, aqui ó, você já poderia adicionar um banco, mas vamos pular essa parte, não é o foco do curso aqui, né?
[04:19 - 04:23] Permitir que o MetaBase colete eventos de uso anônimamente
[04:23 - 04:28] MetaBase nunca coleta informações sobre os seus dados ou resultados de pergunta
[04:28 - 04:33] Toda informação obtido é completamente anônima, a coleção pode ser desativada a qualquer momento
[04:33 - 04:40] Então, pode pegar, pode pegar, porque eu estou usando de graça, então é uma retribuição que eu faço para você e vai com Deus
[04:40 - 04:42] Vim aqui
[04:42 - 04:44] Entrou, estou dentro
[04:44 - 04:46] Estou dentro do MetaBase, pessoal
[04:46 - 04:48] Está aqui o MetaBase, tá?
[04:48 - 04:49] Então, de novo, né?
[04:49 - 04:53] Tem o curso da Promovive para vocês poderem acessar lá e ver como é que funciona o bicho aqui
[04:53 - 04:58] Mas instalado, configurado, pronto para uso o MetaBase
[04:58 - 05:01] Toda o restante configuração você faz pelo próprio painel dele
[05:01 - 05:03] Não é através de variáveis de ambiente
[05:03 - 05:05] Então, eu queria que todos os sistemas fossem assim
[05:05 - 05:10] Porque é muito mais fácil configurar o sistema direto pelo painel do que através de variáveis de ambiente
[05:10 - 05:14] Mas eles já tiveram essa cabeça, já pensaram nisso antes de todo mundo
[05:14 - 05:20] Então, prontinho, instalado e configurado aqui o nosso MetaBase

---

## 📄 Transcrição Integral Contínua

E aí pessoal, vou rodar então o meu MetaBase lá no meu servidor, eu vou selecionar ele aqui, já fiz toda a modificação e vamos lá pessoal, de novo, só para não ficar, para eu não esquecer e para ficar chato, não mexe no seu stack direto no Portainer, mexe no seu stack direto na sua máquina, para que você não perca o seu stack, você não pode perder o stack, um gestor de VPS, um gestor de aplicação, não pode perder stack.
Então tem que estar na sua máquina aí, copia lá para o seu Google Drive, joga no Git, o que você quiser, só que não deixa ele só no Portainer, eu vou copiar e colar ele lá no Portainer, então copiei aqui, lancei DNS, criei o banco, vou vir aqui no meu Portainer e eu vou colar o meu stack do MetaBase, eu vou vir aqui e eu vou colocar o meu nome do stack com o mesmo nome do serviço, é um padrão que eu uso aqui no curso, que eu acho que vai ficar muito bom para vocês seguirem também,
e eu vou apertar o deploy, deploy the stack, pessoal, o bichinho é nervoso também, deixa eu ver o tamanho dele aqui, vamos ver, o tamanho da criança, 490 MB, tem ele aqui, então não é lá também um, olha, ele faz, nossa, ele é infinitamente mais complexo do que o Cal,
e ele tem um terço do tamanho do Cal, como é que pode, né?
Então em algum momento vai surgir aqui o, ele vai baixar a imagem, olha lá, já baixou a imagem, já estamos running, está aqui o meu MetaBase, eu vou clicar nele, eu vou pôr em logs e eu vou acompanhar tudo aqui, vamos ver aqui,
Ele, pessoal, ele é muito verboso, ou seja, tudo que ele fizer, ele vai escrever aqui, tudo, tudo, tudo, tudo, tudo que ele fizer, ele vai escrever aqui, olha lá, então começou a rodar migrations, rodou 50 migrations, tudo, isso aqui é um,
Ele demora, pessoal, quase que um minuto para subir, então não é assim, rodou o stack e já vai no endereço dele, tem que abrir o console e esperar vir até o final, a hora que você viu que não escreveu mais nenhuma linha ali, significa que ele rodou, aí sim eu posso ir lá e abrir o endereço dele, senão ele não vai abrir, não vai funcionar, tá gente?
Ele tem que esperar esse processo aqui, ele é um sistema muito, muito, muito carregado, ele faz muita operação antes de se iniciar, então vocês vão ter que ter esse cuidado aí, esses detalhes, né, de vocês aguardarem isso daqui, tá?
Não vai ser um papum ali de falar assim, ó Luiz, rodei e abriu, não, rodou, espera, pega um cafezinho lá, enche a garrafa de água, vamos lá encher a garrafa de água lá, faz um cafezinho, ó, que você voltar e você vai abrir a interface dele, então vamos ver se vai abrir, reports agenciacinca.com.br, abriu, ó,
Às vezes, pessoal, ele até abre isso daqui, mas se ele não terminou de carregar, quando você clicar no botão, ele não vai continuar, então se abriu e não continuou, é porque ele não carregou ainda, tá?
No meu caso aqui, ó, já deu tudo certinho, já tá funcionando, então eu vou vir aqui, eu vou pôr em português do Brasil, vou mostrar o nosso idioma aqui, ó, português do Brasil, totalmente localizado, muito bom, muito bonito a interface dele, todo o sistema devia ser assim, todo o sistema devia ser assim,
Como devemos te chamar? Luiz
Oliveira
Fonseca, vamos pôr aqui Luiz Eduardo
Meu e-mail
Luiz
É o f
Arroba gmail.com
Nome da empresa
PromovaWeb, você vai pôr o nome da sua empresa aí, não é PromovaWeb, tá?
Vamos criar uma senha aqui, vamos lá no nosso
Avast lá
É que se eu criar pelo meu One Password ele vai salvar a senha já, eu não quero que ele salve a senha
Vamos colar aqui, vamos ver se ele vai aceitar
Opa
Foi, hein?
Para que você usará o MetaBase? Boa pergunta
Análise de auto-atendimento para minha própria empresa
Perfeito, é isso mesmo, cara
Pessoal, aqui ó, você já poderia adicionar um banco, mas vamos pular essa parte, não é o foco do curso aqui, né?
Permitir que o MetaBase colete eventos de uso anônimamente
MetaBase nunca coleta informações sobre os seus dados ou resultados de pergunta
Toda informação obtido é completamente anônima, a coleção pode ser desativada a qualquer momento
Então, pode pegar, pode pegar, porque eu estou usando de graça, então é uma retribuição que eu faço para você e vai com Deus
Vim aqui
Entrou, estou dentro
Estou dentro do MetaBase, pessoal
Está aqui o MetaBase, tá?
Então, de novo, né?
Tem o curso da Promovive para vocês poderem acessar lá e ver como é que funciona o bicho aqui
Mas instalado, configurado, pronto para uso o MetaBase
Toda o restante configuração você faz pelo próprio painel dele
Não é através de variáveis de ambiente
Então, eu queria que todos os sistemas fossem assim
Porque é muito mais fácil configurar o sistema direto pelo painel do que através de variáveis de ambiente
Mas eles já tiveram essa cabeça, já pensaram nisso antes de todo mundo
Então, prontinho, instalado e configurado aqui o nosso MetaBase
