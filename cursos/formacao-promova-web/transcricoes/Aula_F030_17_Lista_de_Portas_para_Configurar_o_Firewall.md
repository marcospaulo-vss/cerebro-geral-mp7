---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "3. Configurações de Firewall"
tag: "#F030"
message_id: 32
tamanho_mb: 17.65
atualizado: 2026-10-19
---

# #F030 17. Lista de Portas para Configurar o Firewall

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `3. Configurações de Firewall`
- **Tamanho do Arquivo Original:** `17.65 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:12] Pessoal, eu vou deixar para vocês aqui essa colinha que tem aqui todas as portas que você tem que lançar no seu firewall e qual é o nível de permissão que você tem que dar.
[00:12 - 00:25] Então é a seguinte pessoal, as duas primeiras aqui, a porta 80 e a 443, que são as portas HTP e HTPS do tipo TCP, vocês vão deixar abertas ao mundo.
[00:25 - 00:30] Então no DigitalOcean ou na Hetzner, qualquer pessoa vai poder acessar essa porta.
[00:30 - 00:34] São as duas únicas que ficarão abertas para o mundo, tá?
[00:34 - 00:38] Aí pessoal, vai ter aqui a porta 22, que é a porta SSH.
[00:38 - 00:43] Você vai colocar nessa porta todos os IPs de todas as VPSs.
[00:43 - 00:50] Caso você queira, você pode colocar o seu IP também, para você poder acessar ali o SSH.
[00:51 - 00:58] Pessoal, durante uma manutenção do servidor, você vai ter que vir aqui ou você vai abrir a porta ou você vai lançar o seu IP ali.
[00:59 - 01:05] Não tem como você acessar a sua VPS por SSH se você não colocar o seu IP ali, tá bom?
[01:06 - 01:16] Pessoal, aí eu vou ter a 2377, a 2376, 7943 TCP, 7946 UDP e a 4789.
[01:17 - 01:20] Aqui pessoal, você não precisa colocar o seu IP.
[01:20 - 01:26] Você vai colocar somente o IP de todas as VPSs que fazem parte do seu SWARM, tá?
[01:27 - 01:29] Aí você vai ter as portas de banco de dados.
[01:30 - 01:37] 3306 do MySQL, 5A32 do Postgre, 5672 do Rebit, 6379 do Regis.
[01:38 - 01:41] E aí você vai ter a 27017, que é do MongoDB.
[01:42 - 01:46] Nessas portas, você vai colocar o IP de todas as máquinas do SWARM.
[01:46 - 01:52] E caso você queira fazer o acesso ao banco de dados, você vai colocar o seu IP também, tá?
[01:52 - 01:54] E aqui pessoal, duas por fim, né?
[01:55 - 02:01] Duas outras portas, 9001 e a 9443, que são portas do Portainer, tá?
[02:01 - 02:07] Que você vai colocar somente o IP das VPSs, de todas as VPSs do seu SWARM nessa regra aí.
[02:07 - 02:13] Então, pessoal, isso aqui é tudo o que você precisa para você poder configurar o seu SWARM.
[02:13 - 02:17] Caso tenha alguma dúvida, pessoal, acesse o Discord, manda um print lá para a gente,
[02:18 - 02:20] lá na nossa área de ajuda, para a gente poder ajudar você.
[02:20 - 02:25] Mas é só seguir essa regrinha do jeitinho que eu expliquei aqui na aula para vocês.

---

## 📄 Transcrição Integral Contínua

Pessoal, eu vou deixar para vocês aqui essa colinha que tem aqui todas as portas que você tem que lançar no seu firewall e qual é o nível de permissão que você tem que dar.
Então é a seguinte pessoal, as duas primeiras aqui, a porta 80 e a 443, que são as portas HTP e HTPS do tipo TCP, vocês vão deixar abertas ao mundo.
Então no DigitalOcean ou na Hetzner, qualquer pessoa vai poder acessar essa porta.
São as duas únicas que ficarão abertas para o mundo, tá?
Aí pessoal, vai ter aqui a porta 22, que é a porta SSH.
Você vai colocar nessa porta todos os IPs de todas as VPSs.
Caso você queira, você pode colocar o seu IP também, para você poder acessar ali o SSH.
Pessoal, durante uma manutenção do servidor, você vai ter que vir aqui ou você vai abrir a porta ou você vai lançar o seu IP ali.
Não tem como você acessar a sua VPS por SSH se você não colocar o seu IP ali, tá bom?
Pessoal, aí eu vou ter a 2377, a 2376, 7943 TCP, 7946 UDP e a 4789.
Aqui pessoal, você não precisa colocar o seu IP.
Você vai colocar somente o IP de todas as VPSs que fazem parte do seu SWARM, tá?
Aí você vai ter as portas de banco de dados.
3306 do MySQL, 5A32 do Postgre, 5672 do Rebit, 6379 do Regis.
E aí você vai ter a 27017, que é do MongoDB.
Nessas portas, você vai colocar o IP de todas as máquinas do SWARM.
E caso você queira fazer o acesso ao banco de dados, você vai colocar o seu IP também, tá?
E aqui pessoal, duas por fim, né?
Duas outras portas, 9001 e a 9443, que são portas do Portainer, tá?
Que você vai colocar somente o IP das VPSs, de todas as VPSs do seu SWARM nessa regra aí.
Então, pessoal, isso aqui é tudo o que você precisa para você poder configurar o seu SWARM.
Caso tenha alguma dúvida, pessoal, acesse o Discord, manda um print lá para a gente,
lá na nossa área de ajuda, para a gente poder ajudar você.
Mas é só seguir essa regrinha do jeitinho que eu expliquei aqui na aula para vocês.
