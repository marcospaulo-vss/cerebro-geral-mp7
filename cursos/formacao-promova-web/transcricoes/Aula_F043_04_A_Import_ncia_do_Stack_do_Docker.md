---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "1 Estrutura do Stack do Swarm"
tag: "#F043"
message_id: 45
tamanho_mb: 211.93
atualizado: 2026-10-19
---

# #F043 04. A Importância do Stack do Docker

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `1 Estrutura do Stack do Swarm`
- **Tamanho do Arquivo Original:** `211.93 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] E aqui pessoal, eu tenho que dar um alerta para vocês, eu comentei já em alguns vídeos, mas aqui eu vou explicar para vocês com mais calma que é o seguinte, o stack ele vai ter a definição da sua aplicação, então é no stack que você vai colocar por exemplo a senha do banco de dados que o seu sistema vai utilizar, vamos pegar aqui o N8N, no stack do N8N você vai especificar qual que é o seu banco de dados, o nome do banco de dados, o usuário e senha do banco de dados que o N8N vai utilizar para salvar as suas informações,
[00:30 - 00:59] o endereço do seu Redis, você vai colocar Encryption Key e geralmente pessoal os stacks eles contêm essas informações que são mais genéricas, mas a maioria dos stacks contém por exemplo essa Encryption Key, que é uma chave pessoal que você não pode perder, uma vez que você criou a aplicação com aquela chave você não pode trocar aquela chave, aquela chave é um mecanismo gigante de segurança dentro das aplicações, tá então tem que guardar muito
[00:59 - 01:29] bem pessoal, tem que guardar muito bem o seu stack, então por isso que eu falo para vocês, para que vocês não editem ele diretamente no portainer, não edite diretamente no servidor, em relação ao servidor pessoal, como ele é um ambiente de produção, com certeza você vai ter um backup dele, só que as vezes o tempo que demora para você poder restaurar um backup, tudo, só o fato de ter salvado esse arquivo com você, você já tem pelo menos acesso a um Encryption Key, acesso a alguma variável, algum valor
[01:29 - 01:54] que seja importante, seja único na sua aplicação, em relação ao portainer pessoal, o portainer ele é um software também, ele é um sistema também, então ele também não está livre de bugs, não está livre de problemas, então não é aconselhável, não é uma boa prática você editar o seu stack diretamente no portainer, pelo simples motivo de que se ele não abrir, você perdeu o seu stack.
[01:55 - 02:09] Então pessoal, não deixe, é um item tão importante, tão valioso, que você não pode subestimar ele e deixar ele nesse sistema, então na sua rotina pessoal, eu recomendo que você tenha aí uma pastinha no Google Drive,
[02:09 - 02:25] uma pastinha que tenha uma sincronização, que na minha casa, eu falei para vocês, eu salvo em HD externo, eu salvo também na nuvem, porque eu não posso perder, pessoal, os meus clientes confiaram em mim para poder rodar as aplicações dele, eu não posso perder isso daqui, não posso.
[02:25 - 02:39] Ah Luiz, é só definição, mas não é pouca coisa pessoal, isso aqui é importantíssimo, talvez até entendo quem não é da área, quem não é da área de TI, e no nosso mercado pessoal, nesse mercado agora, esse momento que o Open Source está vivendo,
[02:39 - 02:51] das aplicações serem mais fáceis de instalar, das aplicações rodarem melhor, trouxe uma galera que não tem essa bagagem do Open Source, não tem essa malícia de gestão de servidor,
[02:51 - 03:02] de gestão de serviço, de gestão de máquina, então às vezes realmente pode parecer muito atrativo, é muito atraente você ir lá e salvar o Portainer ali, direto no Portainer,
[03:03 - 03:13] sem que a pessoa entenda todos os riscos que correm ali. Então pessoal, é muito importante, acho que é muito importante a gente falar sobre isso, tá, então não salvem diretamente no Portainer.
[03:13 - 03:25] Qual que é a regra, a gente fez isso aqui já no curso, eu salvo na minha máquina, eu edito no VS Code, na minha máquina, eu salvo aqui, eu faço o meu backup, tudo, eu compacto a pastinha,
[03:25 - 03:34] olha, essa aqui é a versão do dia tal. Você aí pessoal, vai encontrar a sua maneira de fazer isso, mas o mais importante é, o seu stack tem que estar no seu computador,
[03:34 - 03:46] no lugar confiável com backup. Você vai abrir ele, copiar o texto e vai colar no Portainer. Então o que está no Portainer é só uma cópia do que está originalmente com você, oficialmente com você.
[03:46 - 03:54] Essa pessoal, é a regra de ouro. E o mesmo vale para o servidor. Ah Luiz, eu vou subir, eu não vou usar o Portainer, eu quero rodar os stacks direto no servidor.
[03:54 - 04:06] Ótimo, tá? Mas é a mesma regra, não edita lá no servidor o seu stack. Você vai editar aqui no seu computador, vai salvar e vai enviar esse arquivo lá para o servidor.
[04:07 - 04:14] É para isso pessoal, eu coloquei no curso aqui o Termos, é para isso que a gente instalou aqui o VS Code, para que vocês sigam essas boas práticas.
[04:14 - 04:24] Então é importante isso pessoal. Cada cliente seu, crie uma pastinha para ele, aí no seu PC, no seu OneDrive, no seu Google Drive, no seu Dropbox, não sei o que você usa aí, no iCloud Drive.
[04:24 - 04:34] Mas mantenha um versionamento. Versione esses arquivos. O que é versionar pessoal? Qualquer mudança que você fez, você também tem um arquivo da versão anterior.
[04:35 - 04:42] Assim pessoal, vai ficar muito mais prático para vocês acompanharem até a evolução ou dar um passo para trás.
[04:42 - 04:49] Mas às vezes é necessário, pessoal, uma mudança que vocês fazem e não dá certo, você fala, nossa, como é que estava o arquivo mesmo? Por quê? Porque não versionou.
[04:49 - 04:56] Então é importantíssimo, tá gente? Vocês cuidarem bem do seu stack. Isso aqui pessoal, é o coração da coisa, é a definição da sua aplicação.
[04:57 - 05:02] Sem um stack a aplicação não funciona. Se o stack está errado, ou a aplicação não roda, ou ela roda errado.
[05:02 - 05:07] Então dá valor para isso pessoal, não subestimem, não achem que o stack não é nada.
[05:07 - 05:14] Ele é sim, é um item técnico importantíssimo no universo do Docker e que você é o responsável por gerenciar isso.
[05:14 - 05:16] Se você trabalha para você mesmo, é a sua empresa que está em risco.
[05:17 - 05:23] Se você trabalha para terceiro, são os seus clientes que estão em risco e consequentemente a sua empresa também está em risco.
[05:24 - 05:29] Se isso aí vazar, se você perder, enfim pessoal, não corre esse risco, não vale a pena.
[05:29 - 05:31] É uma dica que eu dou para vocês que realmente não vale a pena.

---

## 📄 Transcrição Integral Contínua

E aqui pessoal, eu tenho que dar um alerta para vocês, eu comentei já em alguns vídeos, mas aqui eu vou explicar para vocês com mais calma que é o seguinte, o stack ele vai ter a definição da sua aplicação, então é no stack que você vai colocar por exemplo a senha do banco de dados que o seu sistema vai utilizar, vamos pegar aqui o N8N, no stack do N8N você vai especificar qual que é o seu banco de dados, o nome do banco de dados, o usuário e senha do banco de dados que o N8N vai utilizar para salvar as suas informações,
o endereço do seu Redis, você vai colocar Encryption Key e geralmente pessoal os stacks eles contêm essas informações que são mais genéricas, mas a maioria dos stacks contém por exemplo essa Encryption Key, que é uma chave pessoal que você não pode perder, uma vez que você criou a aplicação com aquela chave você não pode trocar aquela chave, aquela chave é um mecanismo gigante de segurança dentro das aplicações, tá então tem que guardar muito
bem pessoal, tem que guardar muito bem o seu stack, então por isso que eu falo para vocês, para que vocês não editem ele diretamente no portainer, não edite diretamente no servidor, em relação ao servidor pessoal, como ele é um ambiente de produção, com certeza você vai ter um backup dele, só que as vezes o tempo que demora para você poder restaurar um backup, tudo, só o fato de ter salvado esse arquivo com você, você já tem pelo menos acesso a um Encryption Key, acesso a alguma variável, algum valor
que seja importante, seja único na sua aplicação, em relação ao portainer pessoal, o portainer ele é um software também, ele é um sistema também, então ele também não está livre de bugs, não está livre de problemas, então não é aconselhável, não é uma boa prática você editar o seu stack diretamente no portainer, pelo simples motivo de que se ele não abrir, você perdeu o seu stack.
Então pessoal, não deixe, é um item tão importante, tão valioso, que você não pode subestimar ele e deixar ele nesse sistema, então na sua rotina pessoal, eu recomendo que você tenha aí uma pastinha no Google Drive,
uma pastinha que tenha uma sincronização, que na minha casa, eu falei para vocês, eu salvo em HD externo, eu salvo também na nuvem, porque eu não posso perder, pessoal, os meus clientes confiaram em mim para poder rodar as aplicações dele, eu não posso perder isso daqui, não posso.
Ah Luiz, é só definição, mas não é pouca coisa pessoal, isso aqui é importantíssimo, talvez até entendo quem não é da área, quem não é da área de TI, e no nosso mercado pessoal, nesse mercado agora, esse momento que o Open Source está vivendo,
das aplicações serem mais fáceis de instalar, das aplicações rodarem melhor, trouxe uma galera que não tem essa bagagem do Open Source, não tem essa malícia de gestão de servidor,
de gestão de serviço, de gestão de máquina, então às vezes realmente pode parecer muito atrativo, é muito atraente você ir lá e salvar o Portainer ali, direto no Portainer,
sem que a pessoa entenda todos os riscos que correm ali. Então pessoal, é muito importante, acho que é muito importante a gente falar sobre isso, tá, então não salvem diretamente no Portainer.
Qual que é a regra, a gente fez isso aqui já no curso, eu salvo na minha máquina, eu edito no VS Code, na minha máquina, eu salvo aqui, eu faço o meu backup, tudo, eu compacto a pastinha,
olha, essa aqui é a versão do dia tal. Você aí pessoal, vai encontrar a sua maneira de fazer isso, mas o mais importante é, o seu stack tem que estar no seu computador,
no lugar confiável com backup. Você vai abrir ele, copiar o texto e vai colar no Portainer. Então o que está no Portainer é só uma cópia do que está originalmente com você, oficialmente com você.
Essa pessoal, é a regra de ouro. E o mesmo vale para o servidor. Ah Luiz, eu vou subir, eu não vou usar o Portainer, eu quero rodar os stacks direto no servidor.
Ótimo, tá? Mas é a mesma regra, não edita lá no servidor o seu stack. Você vai editar aqui no seu computador, vai salvar e vai enviar esse arquivo lá para o servidor.
É para isso pessoal, eu coloquei no curso aqui o Termos, é para isso que a gente instalou aqui o VS Code, para que vocês sigam essas boas práticas.
Então é importante isso pessoal. Cada cliente seu, crie uma pastinha para ele, aí no seu PC, no seu OneDrive, no seu Google Drive, no seu Dropbox, não sei o que você usa aí, no iCloud Drive.
Mas mantenha um versionamento. Versione esses arquivos. O que é versionar pessoal? Qualquer mudança que você fez, você também tem um arquivo da versão anterior.
Assim pessoal, vai ficar muito mais prático para vocês acompanharem até a evolução ou dar um passo para trás.
Mas às vezes é necessário, pessoal, uma mudança que vocês fazem e não dá certo, você fala, nossa, como é que estava o arquivo mesmo? Por quê? Porque não versionou.
Então é importantíssimo, tá gente? Vocês cuidarem bem do seu stack. Isso aqui pessoal, é o coração da coisa, é a definição da sua aplicação.
Sem um stack a aplicação não funciona. Se o stack está errado, ou a aplicação não roda, ou ela roda errado.
Então dá valor para isso pessoal, não subestimem, não achem que o stack não é nada.
Ele é sim, é um item técnico importantíssimo no universo do Docker e que você é o responsável por gerenciar isso.
Se você trabalha para você mesmo, é a sua empresa que está em risco.
Se você trabalha para terceiro, são os seus clientes que estão em risco e consequentemente a sua empresa também está em risco.
Se isso aí vazar, se você perder, enfim pessoal, não corre esse risco, não vale a pena.
É uma dica que eu dou para vocês que realmente não vale a pena.
