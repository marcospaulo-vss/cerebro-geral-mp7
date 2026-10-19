---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "2. Digital Ocean"
tag: "#F020"
message_id: 22
tamanho_mb: 10.09
atualizado: 2026-10-19
---

# #F020 07. Restaurando Backup na Digital Ocean - khpcajhj

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `2. Digital Ocean`
- **Tamanho do Arquivo Original:** `10.09 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Uma vez pessoal, que eu tenho aqui os meus backups habilitados, eu estou aqui com os backups em mão, deixa eu mudar aqui a minha câmera, o que eu posso fazer com eles?
[00:09 - 00:28] Então olha só, clicando aqui em More, você vai ter aqui o backup, então esse backup aqui por exemplo, ele mostra a lista ao contrário, então esse backup que é o primeiro, na verdade ele é o mais antigo, esse daqui é o novo, eu também não gosto dessa maneira, eu prefiro que o novo backup fique em cima, o último fique embaixo,
[00:28 - 00:56] mas é a maneira como eles acharam melhor fazer aí, então ele mostra para mim aqui, esse backup que é dia 19 do 5, então eu posso clicar aqui em More, eu posso converter esse backup para um snapshot, daqui a pouquinho eu vou falar com vocês sobre snapshots no DigitalOcean, eu posso criar um novo droplet, ao criar o novo droplet, eu vou ter uma nova senha e eu vou ter um novo IP nessa minha máquina, ou eu posso restaurar nessa máquina mesmo,
[00:56 - 01:14] então ele vai fazer o que? Ele vai apagar tudo dessa máquina e vai restaurar o backup nela, a grande lista hoje pessoal, eu não tenho uma tela que fala o tamanho do backup, nada disso, é bem mais limitado nesse sentido, assim como na Hatchner, eu não posso também migrar backups de projeto,
[01:14 - 01:33] então pessoal, basicamente as mesmas opções aqui, convertei para o snapshot, criar um droplet ou restaurar, Luiz, eu fiz um backup aqui e eu quero restaurar, então você vai vir aqui e vai dar um restore,
[01:33 - 01:45] ele vai substituir essa própria VPS, vai manter o seu IP, tudo, a rede ali, a região, tudo, só que ele vai apagar todos os dados e vai jogar no lugar do seu disco todos os dados do backup,
[01:46 - 01:50] então bem simples de funcionar aí o backup e o restore do DigitalOcean.

---

## 📄 Transcrição Integral Contínua

Uma vez pessoal, que eu tenho aqui os meus backups habilitados, eu estou aqui com os backups em mão, deixa eu mudar aqui a minha câmera, o que eu posso fazer com eles?
Então olha só, clicando aqui em More, você vai ter aqui o backup, então esse backup aqui por exemplo, ele mostra a lista ao contrário, então esse backup que é o primeiro, na verdade ele é o mais antigo, esse daqui é o novo, eu também não gosto dessa maneira, eu prefiro que o novo backup fique em cima, o último fique embaixo,
mas é a maneira como eles acharam melhor fazer aí, então ele mostra para mim aqui, esse backup que é dia 19 do 5, então eu posso clicar aqui em More, eu posso converter esse backup para um snapshot, daqui a pouquinho eu vou falar com vocês sobre snapshots no DigitalOcean, eu posso criar um novo droplet, ao criar o novo droplet, eu vou ter uma nova senha e eu vou ter um novo IP nessa minha máquina, ou eu posso restaurar nessa máquina mesmo,
então ele vai fazer o que? Ele vai apagar tudo dessa máquina e vai restaurar o backup nela, a grande lista hoje pessoal, eu não tenho uma tela que fala o tamanho do backup, nada disso, é bem mais limitado nesse sentido, assim como na Hatchner, eu não posso também migrar backups de projeto,
então pessoal, basicamente as mesmas opções aqui, convertei para o snapshot, criar um droplet ou restaurar, Luiz, eu fiz um backup aqui e eu quero restaurar, então você vai vir aqui e vai dar um restore,
ele vai substituir essa própria VPS, vai manter o seu IP, tudo, a rede ali, a região, tudo, só que ele vai apagar todos os dados e vai jogar no lugar do seu disco todos os dados do backup,
então bem simples de funcionar aí o backup e o restore do DigitalOcean.
