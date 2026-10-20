---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "13 Integração do Mautic com N8N (Módulo Intermediário)"
tag: "#F278"
message_id: 280
tamanho_mb: 9.8
atualizado: 2026-10-19
---

# #F278 146. Adicionando uma Credencial API

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `13 Integração do Mautic com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `9.8 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Eu vou começar então pela Mautic API, eu vou utilizar essa autenticação de usuário e senha, então ele pede para mim aqui o endereço do Mautic, então eu vou pôr aqui o meu Mautic, LuizDUF.dev, só o endereço mesmo, sem barra, sem mais nada no final, e ele vai pedir o usuário e senha, eu recomendo que você venha aqui no seu Mautic e cria um usuário,
[00:30 - 00:59] usuário específico para o N8N, então eu vou fazer o que? Eu vou vir aqui, eu vou chamar ele de integração N8N, aqui o nome de usuário eu vou pôr N8N mesmo, e aqui no e-mail eu vou colocar N8N arroba LuizDUF.dev, eu tenho aqui no meu Chrome um utilitário que gera uma senha grande para mim, eu vou gerar aqui essa senha e eu vou criar então esse meu usuário.
[01:00 - 01:11] Criei ele, ele é um administrador, tá? Em preferência esse que seja um administrador, eu vou vir agora aqui, eu vou colocar a senha que eu gerei ali no meu utilitário e o meu usuário, e eu vou apertar o botão salvar.
[01:12 - 01:24] O N8N vai fazer o que? Ele vai testar a conexão com o meu Mautic, então se por algum motivo eu digitei o usuário errado, a senha errada, o endereço errado, ele dá um erro ali, informando para você que não é possível fazer a conexão com o seu Mautic.
[01:25 - 01:41] Aqui eu criei um usuário específico para o N8N pelo seguinte, quando você for fazer uma alteração no contato, ou fazer alguma mudança, por um segmento, você vai incluindo uma campanha, vai ficar registrado na auditoria do Mautic quem foi o usuário que fez isso.
[01:41 - 01:48] Então se você usa o seu usuário pessoal ali, tudo que você fizer e tudo que o N9N fizer fica no seu crédito.
[01:49 - 02:03] Então é bom você ter essa separação para fins de auditoria também, de organização e de segurança, de você ter o seu usuário que você acessa o Mautic e você ter o outro usuário que vai fazer a automação, vamos dizer assim, que vai fazer um acesso aqui no Mautic.
[02:03 - 02:17] Então eu vou chamar aqui essa conta de luizof.dev/API, então aqui eu consigo agora acessar já o meu Mautic aqui pelo N8N utilizando o modo de API.
[02:17 - 02:18] E aí

---

## 📄 Transcrição Integral Contínua

Eu vou começar então pela Mautic API, eu vou utilizar essa autenticação de usuário e senha, então ele pede para mim aqui o endereço do Mautic, então eu vou pôr aqui o meu Mautic, LuizDUF.dev, só o endereço mesmo, sem barra, sem mais nada no final, e ele vai pedir o usuário e senha, eu recomendo que você venha aqui no seu Mautic e cria um usuário,
usuário específico para o N8N, então eu vou fazer o que? Eu vou vir aqui, eu vou chamar ele de integração N8N, aqui o nome de usuário eu vou pôr N8N mesmo, e aqui no e-mail eu vou colocar N8N arroba LuizDUF.dev, eu tenho aqui no meu Chrome um utilitário que gera uma senha grande para mim, eu vou gerar aqui essa senha e eu vou criar então esse meu usuário.
Criei ele, ele é um administrador, tá? Em preferência esse que seja um administrador, eu vou vir agora aqui, eu vou colocar a senha que eu gerei ali no meu utilitário e o meu usuário, e eu vou apertar o botão salvar.
O N8N vai fazer o que? Ele vai testar a conexão com o meu Mautic, então se por algum motivo eu digitei o usuário errado, a senha errada, o endereço errado, ele dá um erro ali, informando para você que não é possível fazer a conexão com o seu Mautic.
Aqui eu criei um usuário específico para o N8N pelo seguinte, quando você for fazer uma alteração no contato, ou fazer alguma mudança, por um segmento, você vai incluindo uma campanha, vai ficar registrado na auditoria do Mautic quem foi o usuário que fez isso.
Então se você usa o seu usuário pessoal ali, tudo que você fizer e tudo que o N9N fizer fica no seu crédito.
Então é bom você ter essa separação para fins de auditoria também, de organização e de segurança, de você ter o seu usuário que você acessa o Mautic e você ter o outro usuário que vai fazer a automação, vamos dizer assim, que vai fazer um acesso aqui no Mautic.
Então eu vou chamar aqui essa conta de luizof.dev/API, então aqui eu consigo agora acessar já o meu Mautic aqui pelo N8N utilizando o modo de API.
E aí
