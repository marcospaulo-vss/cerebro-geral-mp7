---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "9 Integração do MySQL com N8N (Módulo Intermediário)"
tag: "#F240"
message_id: 242
tamanho_mb: 59.69
atualizado: 2026-10-19
---

# #F240 108. Configurando as Credenciais do MySQL no N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `9 Integração do MySQL com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `59.69 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] o primeiro passo é você configurar a credencial do MySQL aqui no Ntn então aqui na tela de credenciais do seu Ntn você vai clicar aqui em adicionar credencial e vou pesquisar por MySQL eu vou continuar aqui ele pede algumas informações básicas como o host, nome do banco de dados, usuário, senha se você usa o seu banco de dados no caso aqui eu vou utilizar um banco de dados do malte que eu tenho aqui mas se você usa pela promo web
[00:29 - 00:58] você vai conseguir os dados do seu banco de dados na própria tela do aplicativo então olha só aqui na promo web você vem nas suas instalações eu vou abrir aqui o meu servidor está aqui o meu Maltic eu vou clicar nele e aqui eu tenho todas as informações que eu preciso para adicionar no Ntn então olha só eu preciso aqui o hostname do banco de dados é MySQL mesmo o host é MySQL o nome do banco de dados está aqui o nome do banco de dados eu vou copiar esse nome aqui
[00:59 - 01:14] o usuário é root que é o usuário padrão do MySQL a senha do MySQL está aqui ó eu vou clicar aqui para poder ver a senha do MySQL a porta 3306 timeout 1000 eu vou nomear ele para eu vou pôr o nome do banco
[01:14 - 01:31] e eu vou salvar a conexão você vai perceber que depois que você clicou em salvar ele vai dar uma mensagenzinha verde de conexão testada com sucesso sempre que você coloca uma credencial no Ntn ele vai testar se a credencial está valendo
[01:31 - 01:48] não tem nada errado ali no caso aqui deu tudo certinho ele testou validou mas se você tiver um problema de conexão com seu MySQL verifica com seu provedor se o MySQL pode receber acesso remoto se o usuário e senhas estão corretos e se o usuário pode fazer acesso remoto
[01:48 - 02:04] o MySQL ele é bem criterioso em relação a acesso remoto no banco de dados geralmente vem com a conexão remota desativada aqui na promo web também vem com a conexão remota desativada nesse caso aqui eu estou acessando ele internamente pela rede do Docker
[02:04 - 02:16] mas caso eu tenha que acessar ele de um servidor acessar outro servidor tem uma opção aqui no painel você vai no banco de dados MySQL para você poder habilitar o acesso remoto do seu MySQL aqui no servidor
[02:16 - 02:21] feito isso está pronto está configurado o seu credencial aqui do Ntn

---

## 📄 Transcrição Integral Contínua

o primeiro passo é você configurar a credencial do MySQL aqui no Ntn então aqui na tela de credenciais do seu Ntn você vai clicar aqui em adicionar credencial e vou pesquisar por MySQL eu vou continuar aqui ele pede algumas informações básicas como o host, nome do banco de dados, usuário, senha se você usa o seu banco de dados no caso aqui eu vou utilizar um banco de dados do malte que eu tenho aqui mas se você usa pela promo web
você vai conseguir os dados do seu banco de dados na própria tela do aplicativo então olha só aqui na promo web você vem nas suas instalações eu vou abrir aqui o meu servidor está aqui o meu Maltic eu vou clicar nele e aqui eu tenho todas as informações que eu preciso para adicionar no Ntn então olha só eu preciso aqui o hostname do banco de dados é MySQL mesmo o host é MySQL o nome do banco de dados está aqui o nome do banco de dados eu vou copiar esse nome aqui
o usuário é root que é o usuário padrão do MySQL a senha do MySQL está aqui ó eu vou clicar aqui para poder ver a senha do MySQL a porta 3306 timeout 1000 eu vou nomear ele para eu vou pôr o nome do banco
e eu vou salvar a conexão você vai perceber que depois que você clicou em salvar ele vai dar uma mensagenzinha verde de conexão testada com sucesso sempre que você coloca uma credencial no Ntn ele vai testar se a credencial está valendo
não tem nada errado ali no caso aqui deu tudo certinho ele testou validou mas se você tiver um problema de conexão com seu MySQL verifica com seu provedor se o MySQL pode receber acesso remoto se o usuário e senhas estão corretos e se o usuário pode fazer acesso remoto
o MySQL ele é bem criterioso em relação a acesso remoto no banco de dados geralmente vem com a conexão remota desativada aqui na promo web também vem com a conexão remota desativada nesse caso aqui eu estou acessando ele internamente pela rede do Docker
mas caso eu tenha que acessar ele de um servidor acessar outro servidor tem uma opção aqui no painel você vai no banco de dados MySQL para você poder habilitar o acesso remoto do seu MySQL aqui no servidor
feito isso está pronto está configurado o seu credencial aqui do Ntn
