---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F302"
message_id: 304
tamanho_mb: 119.47
atualizado: 2026-10-19
---

# #F302 170. Acompanhando Cotas dos Serviços do Google

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `119.47 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:18] Pessoal, é importante observar que quando você for utilizar algum serviço do Google através de API, Gmail, Google Calendar, Google Contatos, Google Sheets, o Google vai liberar para você uma cota, ou seja, vai liberar para você um espaço de requisições onde você pode trabalhar.
[00:19 - 00:34] Geralmente ele vai cobrar, entre aspas, essa cota por requisições por minuto, por hora ou por dia. Cada serviço do Google tem a sua maneira de ser cobrada, vamos dizer assim, não vai cobrar financeiramente, vai cobrar que você faça as requisições dentro de um limite, dentro de um cercadinho.
[00:35 - 00:42] Aqui no painel do Google Cloud, você vai acessar aqui a opção, as APIs e serviços, vai clicar em APIs e serviços ativados.
[00:43 - 00:49] Ele vai listar para você aqui, todas as APIs que você ativar no seu projeto do Google Cloud.
[00:49 - 00:54] Então nesse meu caso aqui, eu só tenho a API do Google Calendar, que ela está ativada aqui.
[00:54 - 00:58] E aqui nesse detalhe da API, eu posso visualizar uma série de métricas.
[00:58 - 01:09] Eu posso verificar o quanto eu consumi em um período específico, eu posso verificar as minhas cotas, eu posso até mesmo desativar o serviço se for necessário, aqui nessa tela.
[01:10 - 01:15] Então, por exemplo, ontem eu fiz algumas requisições, está mostrando aqui, dia 20 de março eu fiz algumas requisições.
[01:16 - 01:20] Ele vai listar também erros que podem acontecer nas minhas requisições.
[01:20 - 01:22] É muito legal para você poder fazer um debug.
[01:23 - 01:27] Às vezes o cliente fala assim, ah Luiz, parou de funcionar, vem aqui e olha aqui, aqui é o primeiro lugar que você vai olhar.
[01:28 - 01:33] Parou de funcionar porque extrapolou a cota ou parou de funcionar porque está gerando algum outro erro.
[01:33 - 01:36] Então aqui vai ser muito importante você fazer esse acompanhamento.
[01:38 - 01:40] Então você pode ter uma visão geral dessas métricas aqui.
[01:41 - 01:49] Aqui na aba cotas, você vai clicar aqui em cotas, ele vai mostrar, no caso aqui do meu Google Calendar API, como que está a minha cota.
[01:49 - 01:54] Então eu posso fazer um limite de 10 mil consultas por minuto.
[01:56 - 02:01] Porém, essas 10 mil consultas estão limitadas a 600 por usuário.
[02:02 - 02:04] Então, de novo, pessoal, eu tenho que entender essa métrica aqui.
[02:05 - 02:12] Ele me liberou uma cota de 10 mil, porém, cada usuário pode fazer uso de 600 dentro desse 10 mil.
[02:13 - 02:14] Então, ah Luiz, eu tenho 10 usuários.
[02:15 - 02:18] Então você vai fazer 600, você vai fazer 6 mil.
[02:18 - 02:23] Cada usuário pode fazer 600, 10 usuários, somando todos, fazem 6 mil.
[02:23 - 02:25] Está dentro da sua cota.
[02:25 - 02:30] Então é importante observar isso aí, para você não estar extrapolando a sua cota, tá bom?
[02:30 - 02:36] Aqui nesse painel, ele vai mostrar para você o uso atual da sua cota, uma média, né?
[02:37 - 02:42] E também o uso, uma métrica dos últimos 7 dias, para você ver se você está batendo ou não ali.
[02:42 - 02:49] Quem faz um consumo muito grande, por exemplo, de Google Sheets, Gmail, manda muito e-mail, está sempre lendo muita linha ali do Google Sheets,
[02:50 - 02:51] geralmente esbarra em problema de cota.
[02:52 - 02:56] Às vezes não é problema de autenticação, mas é sim a quantidade de dados que você leu.
[02:57 - 02:57] De duas uma.
[02:58 - 03:02] Ou você muda para um outro sistema, para um banco de dados mesmo, e aí não tem limite, né?
[03:02 - 03:06] Ou você muda o seu workflow para trabalhar dentro dessa cota.
[03:06 - 03:13] Mas é importante saber que tem um painel aqui, onde você pode acessar e visualizar a cota de cada um dos serviços que você tiver,
[03:14 - 03:15] aqui no Google, né?
[03:15 - 03:21] E você observar o quanto o Google vai te dar de cota, o quanto o Google vai te dar de permissão de uso, tá?
[03:22 - 03:24] Cada serviço vai ter o seu.
[03:24 - 03:26] Então vamos olhar aqui, por exemplo, o Google Sheets API.
[03:27 - 03:31] Se eu clicar no Google Sheets API, ele vai mostrar para mim quais são...
[03:31 - 03:32] Eu não tenho ele aqui, né?
[03:32 - 03:36] Eu tinha habilitado, desabilitei, não tenho mais ele aqui, mas eu fiz algumas consultas, ó, ao longo do tempo.
[03:36 - 03:39] Ele vai mostrar para mim os tipos, a latência, tudo.
[03:39 - 03:42] Se você ver em cotas, olha só as cotas do Google Sheets.
[03:43 - 03:49] Você pode fazer, geralmente, 300 requisições de escrita por minuto.
[03:49 - 03:53] Você pode fazer 300 requisições de leitura por minuto.
[03:54 - 03:58] E você pode fazer 60 por usuário.
[03:59 - 04:02] Então, é praticamente uma por segundo que ele te dá.
[04:02 - 04:04] Ah, Luiz, eu tenho aqui 5 usuários.
[04:04 - 04:09] 5 usuários por 60 por minuto, você está dentro da sua cota geral dos serviços.
[04:09 - 04:12] Um sexto usuário já vai atrapalhar a sua cota.
[04:12 - 04:19] Então, é bom você fazer esse cálculo, acompanhar aqui como é que está o uso das suas APIs.
[04:20 - 04:26] Você pode observar, criar uma rotina de abrir esse painel aqui e acompanhar.
[04:26 - 04:31] Lembrando sempre, você tem uma cota geral e você vai ter uma cota por usuário.
[04:32 - 04:35] Geralmente, a cota do usuário é bem menor do que a cota geral.
[04:35 - 04:43] Então, se você está com problemas de uso da API do Google, qualquer que seja, abre esse painel, vê como é que está aqui o histórico de uso.
[04:43 - 04:47] E aí, você muda a maneira de fazer.
[04:48 - 04:52] Você cria um novo projeto, você divide os seus workflows em projetos diferentes.
[04:52 - 04:54] Aí, você vai ter cotas diferentes.
[04:54 - 04:56] Enfim, tem alguma maneira de você resolver isso daí.
[04:57 - 05:00] Mas, tem um painel que você pode acessar aqui e acompanhar.
[05:01 - 05:01] Tá bom?
[05:01 - 05:03] Pessoal, um abraço e até o próximo vídeo.

---

## 📄 Transcrição Integral Contínua

Pessoal, é importante observar que quando você for utilizar algum serviço do Google através de API, Gmail, Google Calendar, Google Contatos, Google Sheets, o Google vai liberar para você uma cota, ou seja, vai liberar para você um espaço de requisições onde você pode trabalhar.
Geralmente ele vai cobrar, entre aspas, essa cota por requisições por minuto, por hora ou por dia. Cada serviço do Google tem a sua maneira de ser cobrada, vamos dizer assim, não vai cobrar financeiramente, vai cobrar que você faça as requisições dentro de um limite, dentro de um cercadinho.
Aqui no painel do Google Cloud, você vai acessar aqui a opção, as APIs e serviços, vai clicar em APIs e serviços ativados.
Ele vai listar para você aqui, todas as APIs que você ativar no seu projeto do Google Cloud.
Então nesse meu caso aqui, eu só tenho a API do Google Calendar, que ela está ativada aqui.
E aqui nesse detalhe da API, eu posso visualizar uma série de métricas.
Eu posso verificar o quanto eu consumi em um período específico, eu posso verificar as minhas cotas, eu posso até mesmo desativar o serviço se for necessário, aqui nessa tela.
Então, por exemplo, ontem eu fiz algumas requisições, está mostrando aqui, dia 20 de março eu fiz algumas requisições.
Ele vai listar também erros que podem acontecer nas minhas requisições.
É muito legal para você poder fazer um debug.
Às vezes o cliente fala assim, ah Luiz, parou de funcionar, vem aqui e olha aqui, aqui é o primeiro lugar que você vai olhar.
Parou de funcionar porque extrapolou a cota ou parou de funcionar porque está gerando algum outro erro.
Então aqui vai ser muito importante você fazer esse acompanhamento.
Então você pode ter uma visão geral dessas métricas aqui.
Aqui na aba cotas, você vai clicar aqui em cotas, ele vai mostrar, no caso aqui do meu Google Calendar API, como que está a minha cota.
Então eu posso fazer um limite de 10 mil consultas por minuto.
Porém, essas 10 mil consultas estão limitadas a 600 por usuário.
Então, de novo, pessoal, eu tenho que entender essa métrica aqui.
Ele me liberou uma cota de 10 mil, porém, cada usuário pode fazer uso de 600 dentro desse 10 mil.
Então, ah Luiz, eu tenho 10 usuários.
Então você vai fazer 600, você vai fazer 6 mil.
Cada usuário pode fazer 600, 10 usuários, somando todos, fazem 6 mil.
Está dentro da sua cota.
Então é importante observar isso aí, para você não estar extrapolando a sua cota, tá bom?
Aqui nesse painel, ele vai mostrar para você o uso atual da sua cota, uma média, né?
E também o uso, uma métrica dos últimos 7 dias, para você ver se você está batendo ou não ali.
Quem faz um consumo muito grande, por exemplo, de Google Sheets, Gmail, manda muito e-mail, está sempre lendo muita linha ali do Google Sheets,
geralmente esbarra em problema de cota.
Às vezes não é problema de autenticação, mas é sim a quantidade de dados que você leu.
De duas uma.
Ou você muda para um outro sistema, para um banco de dados mesmo, e aí não tem limite, né?
Ou você muda o seu workflow para trabalhar dentro dessa cota.
Mas é importante saber que tem um painel aqui, onde você pode acessar e visualizar a cota de cada um dos serviços que você tiver,
aqui no Google, né?
E você observar o quanto o Google vai te dar de cota, o quanto o Google vai te dar de permissão de uso, tá?
Cada serviço vai ter o seu.
Então vamos olhar aqui, por exemplo, o Google Sheets API.
Se eu clicar no Google Sheets API, ele vai mostrar para mim quais são...
Eu não tenho ele aqui, né?
Eu tinha habilitado, desabilitei, não tenho mais ele aqui, mas eu fiz algumas consultas, ó, ao longo do tempo.
Ele vai mostrar para mim os tipos, a latência, tudo.
Se você ver em cotas, olha só as cotas do Google Sheets.
Você pode fazer, geralmente, 300 requisições de escrita por minuto.
Você pode fazer 300 requisições de leitura por minuto.
E você pode fazer 60 por usuário.
Então, é praticamente uma por segundo que ele te dá.
Ah, Luiz, eu tenho aqui 5 usuários.
5 usuários por 60 por minuto, você está dentro da sua cota geral dos serviços.
Um sexto usuário já vai atrapalhar a sua cota.
Então, é bom você fazer esse cálculo, acompanhar aqui como é que está o uso das suas APIs.
Você pode observar, criar uma rotina de abrir esse painel aqui e acompanhar.
Lembrando sempre, você tem uma cota geral e você vai ter uma cota por usuário.
Geralmente, a cota do usuário é bem menor do que a cota geral.
Então, se você está com problemas de uso da API do Google, qualquer que seja, abre esse painel, vê como é que está aqui o histórico de uso.
E aí, você muda a maneira de fazer.
Você cria um novo projeto, você divide os seus workflows em projetos diferentes.
Aí, você vai ter cotas diferentes.
Enfim, tem alguma maneira de você resolver isso daí.
Mas, tem um painel que você pode acessar aqui e acompanhar.
Tá bom?
Pessoal, um abraço e até o próximo vídeo.
