---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "9 Integração do MySQL com N8N (Módulo Intermediário)"
tag: "#F242"
message_id: 244
tamanho_mb: 62.03
atualizado: 2026-10-19
---

# #F242 110. Executando Query Dinâmcias do MySQL no N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `9 Integração do MySQL com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `62.03 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:16] Outro caso de uso muito comum aqui do MySQL é você poder fazer o que a gente chama de consultas dinâmicas, eu vou montar o SQL de acordo com os dados de outros nodes, então esse workflow está disponível para download também dessa aula, tá bom pessoal?
[00:16 - 00:38] então olha só esse workflow aqui, eu tenho um node set onde eu vou informar aqui uma variável domínio, vou criar uma propriedade domínio gmail.com e eu quero utilizar esse valor dentro do meu SQL para poder fazer uma consulta no banco de dados, então aqui no meu caso, deixa eu configurar para vocês aqui o node MySQL, vou para o credencial, o que você pode fazer?
[00:38 - 01:08] você pode usar uma expressão para poder criar sua consulta SQL, então assim fica muito mais prático para você poder passar parâmetros para sua consulta, você concatena ali na query, lembrando que é uma string, uma query do MySQL, então se você for pesquisar um campo texto, você tem que pôr aspas, se for um campo numérico é sem aspas, se for data é com aspas, ficar atento a isso daí, lembrar que o MySQL também usa datas no padrão americano, então você tem que formatar lá com o node date,
[01:08 - 01:38] aqui na plataforma tem o curso do node date, para você poder formatar datas, então antes de inserir, atualizar ou pesquisar no MySQL, tem que colocar data no formato ISO, que é o formato que o MySQL vai funcionar, então aqui nesse exemplo, eu estou fazendo a mesma consulta da aula anterior, só que eu vou pesquisar aqui no campo e-mail, eu vou rodar um like, eu coloquei o like aqui, porque o like é um exemplo bom, porque ele tem aspas, tem uma porcentagem e dentro dele tem uma string que vai ser pesquisada, então olha só,
[01:38 - 02:07] fica like, abrir aspas, rodei aqui, eu coloquei esse sinalzinho da porcentagem e eu usei o campo que está imputando aqui, o campo domínio, que vem do node 7, aqui embaixo no NTN você já vê como é que vai ficar a consulta do SQL, está certinho a consulta, aspas, porcentagem, gmail.com, porcentagem e aspas, então se eu rodar aqui esse SQL, ele vai retornar para mim todos os leads que tem o e-mail, que tem ali o gmail, né, no domínio.
[02:08 - 02:37] Então pessoal, é bem simples fazer esse tipo de consulta, é um modo mais utilizado aí, você passar parâmetros dinamicamente para o node do MySQL, para você poder alimentar ali as suas consultas, né, então como você pode ver ele rodou e busca todo mundo que tem aqui e-mail, arroba gmail, tá, então é bem simples, você pode arrastar os dados daqui para cá, ou você pode editar a expressão, caso a sua consulta seja maior, uma consulta grande, né, então fica mais fácil de estar por aqui, né.
[02:37 - 02:47] E aí você tem toda a liberdade de vir aqui e montar seu SQL usando aí dados dinâmicos e gerando um resultado muito bom aí, e aqui você continua com o seu workflow.

---

## 📄 Transcrição Integral Contínua

Outro caso de uso muito comum aqui do MySQL é você poder fazer o que a gente chama de consultas dinâmicas, eu vou montar o SQL de acordo com os dados de outros nodes, então esse workflow está disponível para download também dessa aula, tá bom pessoal?
então olha só esse workflow aqui, eu tenho um node set onde eu vou informar aqui uma variável domínio, vou criar uma propriedade domínio gmail.com e eu quero utilizar esse valor dentro do meu SQL para poder fazer uma consulta no banco de dados, então aqui no meu caso, deixa eu configurar para vocês aqui o node MySQL, vou para o credencial, o que você pode fazer?
você pode usar uma expressão para poder criar sua consulta SQL, então assim fica muito mais prático para você poder passar parâmetros para sua consulta, você concatena ali na query, lembrando que é uma string, uma query do MySQL, então se você for pesquisar um campo texto, você tem que pôr aspas, se for um campo numérico é sem aspas, se for data é com aspas, ficar atento a isso daí, lembrar que o MySQL também usa datas no padrão americano, então você tem que formatar lá com o node date,
aqui na plataforma tem o curso do node date, para você poder formatar datas, então antes de inserir, atualizar ou pesquisar no MySQL, tem que colocar data no formato ISO, que é o formato que o MySQL vai funcionar, então aqui nesse exemplo, eu estou fazendo a mesma consulta da aula anterior, só que eu vou pesquisar aqui no campo e-mail, eu vou rodar um like, eu coloquei o like aqui, porque o like é um exemplo bom, porque ele tem aspas, tem uma porcentagem e dentro dele tem uma string que vai ser pesquisada, então olha só,
fica like, abrir aspas, rodei aqui, eu coloquei esse sinalzinho da porcentagem e eu usei o campo que está imputando aqui, o campo domínio, que vem do node 7, aqui embaixo no NTN você já vê como é que vai ficar a consulta do SQL, está certinho a consulta, aspas, porcentagem, gmail.com, porcentagem e aspas, então se eu rodar aqui esse SQL, ele vai retornar para mim todos os leads que tem o e-mail, que tem ali o gmail, né, no domínio.
Então pessoal, é bem simples fazer esse tipo de consulta, é um modo mais utilizado aí, você passar parâmetros dinamicamente para o node do MySQL, para você poder alimentar ali as suas consultas, né, então como você pode ver ele rodou e busca todo mundo que tem aqui e-mail, arroba gmail, tá, então é bem simples, você pode arrastar os dados daqui para cá, ou você pode editar a expressão, caso a sua consulta seja maior, uma consulta grande, né, então fica mais fácil de estar por aqui, né.
E aí você tem toda a liberdade de vir aqui e montar seu SQL usando aí dados dinâmicos e gerando um resultado muito bom aí, e aqui você continua com o seu workflow.
