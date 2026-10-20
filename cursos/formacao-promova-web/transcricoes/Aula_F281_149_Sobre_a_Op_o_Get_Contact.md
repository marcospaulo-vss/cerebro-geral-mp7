---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "13 Integração do Mautic com N8N (Módulo Intermediário)"
tag: "#F281"
message_id: 283
tamanho_mb: 10.93
atualizado: 2026-10-19
---

# #F281 149. Sobre a Opção Get Contact

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `13 Integração do Mautic com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `10.93 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Depois que você já conseguiu cadastrar o contato, é importante notar, pessoal, que aquela operação create que a gente viu na aula passada, ela funciona como update também e também como um get, então se você vir aqui no node do mount, que você vai ver que tem a opção get, essa opção get, ela pede o id do contato, mas eu não tenho aqui o id do contato,
[00:30 - 00:59] eu vou ter que fazer uma outra pesquisa na API do Mautic para receber o id do contato e aí fazer o get, geralmente você vai usar essa opção aqui e você não vai utilizar o create quando você já tem o id do contato vindo aqui para mim no webhook, então eu imagino que seja um outro sistema externo, você configurou por exemplo um chatroot ou você configurou alguma outra ferramenta que já vai te mandar essa informação, olha, é o contato número 50, aí sim compensa você vir aqui e dar o get,
[00:59 - 01:28] você passa o id do contato, eu vou dar um exemplo aqui, esse contato que eu criei do hotmart, ele tem esse id aqui, então utilizando aqui o get, você vai ver que ele vai lá na API do Mautic e vai trazer para você aqui todos os dados do contato, todos os dados e metadados, todos os custom fields, é um payload grande, aqui está tudo do contato, quais são as tags que ele tem, o estágio que ele está, vem tudinho aqui, todas as informações do contato vão vir aqui, mas você de preferência tem
[01:28 - 01:54] você tem que ter esse id antes, se não, não compensa utilizar o get, compensa utilizar o create, se você tem o email, você pode ir lá e fazer um get, um create com o email que o Mautic vai te retornar os mesmos dados do contato, então convém utilizar o get mesmo só quando você já tem esse id externo chegando aqui, caso contrário pessoal, usa o create, tá bom?

---

## 📄 Transcrição Integral Contínua

Depois que você já conseguiu cadastrar o contato, é importante notar, pessoal, que aquela operação create que a gente viu na aula passada, ela funciona como update também e também como um get, então se você vir aqui no node do mount, que você vai ver que tem a opção get, essa opção get, ela pede o id do contato, mas eu não tenho aqui o id do contato,
eu vou ter que fazer uma outra pesquisa na API do Mautic para receber o id do contato e aí fazer o get, geralmente você vai usar essa opção aqui e você não vai utilizar o create quando você já tem o id do contato vindo aqui para mim no webhook, então eu imagino que seja um outro sistema externo, você configurou por exemplo um chatroot ou você configurou alguma outra ferramenta que já vai te mandar essa informação, olha, é o contato número 50, aí sim compensa você vir aqui e dar o get,
você passa o id do contato, eu vou dar um exemplo aqui, esse contato que eu criei do hotmart, ele tem esse id aqui, então utilizando aqui o get, você vai ver que ele vai lá na API do Mautic e vai trazer para você aqui todos os dados do contato, todos os dados e metadados, todos os custom fields, é um payload grande, aqui está tudo do contato, quais são as tags que ele tem, o estágio que ele está, vem tudinho aqui, todas as informações do contato vão vir aqui, mas você de preferência tem
você tem que ter esse id antes, se não, não compensa utilizar o get, compensa utilizar o create, se você tem o email, você pode ir lá e fazer um get, um create com o email que o Mautic vai te retornar os mesmos dados do contato, então convém utilizar o get mesmo só quando você já tem esse id externo chegando aqui, caso contrário pessoal, usa o create, tá bom?
