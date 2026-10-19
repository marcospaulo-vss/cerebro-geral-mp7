---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "1. Hetzner"
tag: "#F010"
message_id: 12
tamanho_mb: 38.43
atualizado: 2026-10-19
---

# #F010 10. Restaurando um Snapshot na Hetzner

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `1. Hetzner`
- **Tamanho do Arquivo Original:** `38.43 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Pessoal, para você poder restaurar um snapshot, é o mesmo procedimento do backup, então tem aqui na minha listagem de snapshots, eu vou clicar aqui nos três pontinhos e eu vou ter aqui pessoal, aquelas opções, então pode ver, eu vou poder mudar a descrição dele, então eu posso colocar na descrição aqui, N8N 1.50, por exemplo, eu posso pôr labels, que para vocês já é um recurso menos utilizado,
[00:28 - 00:56] o rebuild pessoal, vai pegar essa mesma VPS e vai restaurar esse snapshot nessa VPS, eu posso criar um novo servidor com esse snapshot, e aqui pessoal, tem um recurso que não tem no backup, que é o transferir de projeto, então as vezes pessoal, você pode pegar essa máquina aqui e enviar ela para outro projeto, esse snapshot enviar ela para outro projeto, para poder criar um outro servidor lá, pessoal, não recomendo fazer isso,
[00:56 - 01:07] eu entendo que tem alguns cenários que vocês vão fazer isso, mas é tão rápido, instalar um servidor e configurar o Docker, que eu não vejo como um ganho de produtividade isso daí, tá, então se você puder evitar
[01:07 - 01:18] utilizar isso daí, o professor fica feliz, tá bom, e aqui pessoal, tem esse enable protection, que vai impedir que esse snapshot seja apagado, quando você apaga pessoal, um backup,
[01:18 - 01:29] quando você apaga uma VPS, todos os backups são apagados também, então você apagou a VPS, os backups também são removidos, o snapshot não, quando você protege ele, caso você apague
[01:29 - 01:59] a VPS, o snapshot continua ali, então é claro que não é um acidente, ele faz algumas confirmações ali, mas vamos supor que você acordou num dia muito ruim mesmo, e apagou a maca que não devia, então se você foi esperto, criou um snapshot, protegeu o snapshot, esse snapshot está disponível para você, para você poder restaurar ele, tá, então é um processo bem simples, quando você restaurar o snapshot, você vai receber um e-mail também da Hestner, com uma nova senha, para você poder configurar o acesso SSH do seu servidor.

---

## 📄 Transcrição Integral Contínua

Pessoal, para você poder restaurar um snapshot, é o mesmo procedimento do backup, então tem aqui na minha listagem de snapshots, eu vou clicar aqui nos três pontinhos e eu vou ter aqui pessoal, aquelas opções, então pode ver, eu vou poder mudar a descrição dele, então eu posso colocar na descrição aqui, N8N 1.50, por exemplo, eu posso pôr labels, que para vocês já é um recurso menos utilizado,
o rebuild pessoal, vai pegar essa mesma VPS e vai restaurar esse snapshot nessa VPS, eu posso criar um novo servidor com esse snapshot, e aqui pessoal, tem um recurso que não tem no backup, que é o transferir de projeto, então as vezes pessoal, você pode pegar essa máquina aqui e enviar ela para outro projeto, esse snapshot enviar ela para outro projeto, para poder criar um outro servidor lá, pessoal, não recomendo fazer isso,
eu entendo que tem alguns cenários que vocês vão fazer isso, mas é tão rápido, instalar um servidor e configurar o Docker, que eu não vejo como um ganho de produtividade isso daí, tá, então se você puder evitar
utilizar isso daí, o professor fica feliz, tá bom, e aqui pessoal, tem esse enable protection, que vai impedir que esse snapshot seja apagado, quando você apaga pessoal, um backup,
quando você apaga uma VPS, todos os backups são apagados também, então você apagou a VPS, os backups também são removidos, o snapshot não, quando você protege ele, caso você apague
a VPS, o snapshot continua ali, então é claro que não é um acidente, ele faz algumas confirmações ali, mas vamos supor que você acordou num dia muito ruim mesmo, e apagou a maca que não devia, então se você foi esperto, criou um snapshot, protegeu o snapshot, esse snapshot está disponível para você, para você poder restaurar ele, tá, então é um processo bem simples, quando você restaurar o snapshot, você vai receber um e-mail também da Hestner, com uma nova senha, para você poder configurar o acesso SSH do seu servidor.
