---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "2. Digital Ocean"
tag: "#F022"
message_id: 24
tamanho_mb: 20.36
atualizado: 2026-10-19
---

# #F022 09. Restaurando Snapshots no Digital Ocean

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `2. Digital Ocean`
- **Tamanho do Arquivo Original:** `20.36 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] E também pessoal, você vai poder restaurar esse seu snapshot, então como eu já tenho aqui um snapshot, eu vou ter as opções aqui ó, eu posso renomear esse snapshot, eu posso criar um novo droplet com ele e aí ele vai criar uma nova senha pra mim e um novo IP pra minha máquina, eu posso adicionar ele numa região específica, então imagina pessoal que você pode ter uma rotina aí de failover e falar assim ó, toda segunda-feira eu vou vir aqui, eu vou criar um snapshot, eu vou jogar esse snapshot lá pra
[00:29 - 00:59] pra Europa, porque se der um, se cair uma bomba ali nos Estados Unidos, eu tenho um snapshot na Europa, então você vai poder pelo DigitalOcean poder fazer isso, é um recurso bem interessante mesmo essa opção dele, eu vou poder transferir ele de projeto e eu vou poder restaurar, o restaurar pessoal é nessa própria máquina aqui, ele vai zerar essa máquina, vai manter o IP, tudo, vai zerar essa máquina e vai devolver ali todos os dados pra ela, então é a maneira mais simples, você
[00:59 - 01:13] pode vir aqui também apagar o snapshot depois que você utilizou, é a maneira mais simples de você poder ter essa cópia de segurança temporária, sim, né, pra você poder fazer essa, essa, é a melhor boa prática que você pode ter, Luiz, eu vou atualizar
[01:13 - 01:23] o meu netchain, meu chat ult, meu mount, que eu venho aqui, eu faço o snapshot, atualizo, se eu não gostar, eu vou lá e volto, né, lembrando que ele vai ter um, um tempo de vida menor do que um backup,
[01:23 - 01:31] e também vai ter uma janela de perda de dados menor do que um backup, né, de novo pessoal, o mesmo exemplo, pra ficar claro pra vocês, o meu backup é uma hora da manhã,
[01:31 - 01:41] oito horas da noite, eu fiz uma atualização e deu errado, eu vou perder da uma hora até oito horas da noite, o snapshot me dá a possibilidade de vir agora aqui e criar agora
[01:41 - 01:51] um snapshot, um backup agora, né, então eu faço o update, deu errado, eu venho aqui, ó, aperto restaurar, minha máquina volta do jeitinho que ela tava
[01:51 - 02:01] na hora que eu criei aqui esse backup, né, esse snapshot, então recomendo muito, pessoal, que vocês também utilizem isso, principalmente na hora de você fazer o update do sistema.

---

## 📄 Transcrição Integral Contínua

E também pessoal, você vai poder restaurar esse seu snapshot, então como eu já tenho aqui um snapshot, eu vou ter as opções aqui ó, eu posso renomear esse snapshot, eu posso criar um novo droplet com ele e aí ele vai criar uma nova senha pra mim e um novo IP pra minha máquina, eu posso adicionar ele numa região específica, então imagina pessoal que você pode ter uma rotina aí de failover e falar assim ó, toda segunda-feira eu vou vir aqui, eu vou criar um snapshot, eu vou jogar esse snapshot lá pra
pra Europa, porque se der um, se cair uma bomba ali nos Estados Unidos, eu tenho um snapshot na Europa, então você vai poder pelo DigitalOcean poder fazer isso, é um recurso bem interessante mesmo essa opção dele, eu vou poder transferir ele de projeto e eu vou poder restaurar, o restaurar pessoal é nessa própria máquina aqui, ele vai zerar essa máquina, vai manter o IP, tudo, vai zerar essa máquina e vai devolver ali todos os dados pra ela, então é a maneira mais simples, você
pode vir aqui também apagar o snapshot depois que você utilizou, é a maneira mais simples de você poder ter essa cópia de segurança temporária, sim, né, pra você poder fazer essa, essa, é a melhor boa prática que você pode ter, Luiz, eu vou atualizar
o meu netchain, meu chat ult, meu mount, que eu venho aqui, eu faço o snapshot, atualizo, se eu não gostar, eu vou lá e volto, né, lembrando que ele vai ter um, um tempo de vida menor do que um backup,
e também vai ter uma janela de perda de dados menor do que um backup, né, de novo pessoal, o mesmo exemplo, pra ficar claro pra vocês, o meu backup é uma hora da manhã,
oito horas da noite, eu fiz uma atualização e deu errado, eu vou perder da uma hora até oito horas da noite, o snapshot me dá a possibilidade de vir agora aqui e criar agora
um snapshot, um backup agora, né, então eu faço o update, deu errado, eu venho aqui, ó, aperto restaurar, minha máquina volta do jeitinho que ela tava
na hora que eu criei aqui esse backup, né, esse snapshot, então recomendo muito, pessoal, que vocês também utilizem isso, principalmente na hora de você fazer o update do sistema.
