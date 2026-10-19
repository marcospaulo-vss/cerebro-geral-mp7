---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "4. Acesso Via SSH da VPS com Termius"
tag: "#F039"
message_id: 41
tamanho_mb: 23.15
atualizado: 2026-10-19
---

# #F039 26. Acesso SSH via Windows 10 ou 11

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `4. Acesso Via SSH da VPS com Termius`
- **Tamanho do Arquivo Original:** `23.15 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:07] Pessoal, aqui no Windows, você também vai conseguir fazer um acesso SSH nativo no seu servidor.
[00:07 - 00:14] Então, eu estou aqui no Windows 11. No Windows 11, não precisa fazer o que eu vou mostrar aqui para vocês, tá bom?
[00:15 - 00:21] Mas caso vocês estejam no Windows 10 ou no Windows 11, que não seja o Pro, vocês vão ter que fazer isso daí.
[00:22 - 00:27] Então, o primeiro passo, pessoal, é vocês abrirem aqui o Microsoft Store, vocês vão pesquisar aqui por Terminal.
[00:28 - 00:35] Então, você vai encontrar um aplicativo da própria Microsoft chamado Windows Terminal, da própria Microsoft, esse aplicativo.
[00:35 - 00:42] Ele é gratuito, você vai instalar ele, porque esse aqui vai ser um dos melhores terminais que você vai poder utilizar aqui no Windows, tá?
[00:42 - 00:47] Ele fica nativo no seu Windows, olha, é um terminal completo para você utilizar.
[00:47 - 00:55] Mas além disso, pessoal, se você está no Windows 10 ou no Windows 11, você vai vir aqui e vai digitar a palavra opcional.
[00:57 - 01:01] Você vai ter aqui, pessoal, essa tela do Windows, olha, chamada Recursos Opcionais.
[01:02 - 01:07] Aqui em Recursos Opcionais, eu já tenho aqui no meu caso, né, o Cliente SSH.
[01:07 - 01:15] Então, caso você não tenha instalado no seu Windows um Cliente SSH, você vai vir aqui em cima, olha, Exibir Recursos, para adicionar.
[01:15 - 01:23] Você vai digitar aqui, ó, SSH e você vai marcar tanto o Servidor SSH quanto o Cliente SSH.
[01:24 - 01:29] E vai clicar aqui em Avançar para você poder instalar ele efetivamente na sua máquina.
[01:29 - 01:33] Então, isso aqui funciona tanto no Windows 10 quanto no Windows 11, tá, pessoal?
[01:33 - 01:43] E aí, uma vez que você instalar aqui o Cliente Open SSH e o Servidor Open SSH, tá tudo certo, você vai conseguir acessar aqui a sua VPS.
[01:43 - 01:46] E aqui, pessoal, vai ser o mesmo processo lá do Mac.
[01:46 - 01:50] Então, eu tenho aqui o IP, deixa eu pegar aqui o IP do meu Manager aqui.
[01:52 - 02:01] O que eu vou fazer? Eu vou digitar, uma vez que eu instalei lá o Cliente Open SSH e o Servidor Open SSH, o comandinho SSH vai estar disponível para você aqui no Windows.
[02:02 - 02:11] Então, SSH, root, arroba, e aí você vai colar aqui o IP lá da sua máquina da Retner.
[02:11 - 02:15] Ele vai fazer aquela mesma pergunta que ele não tem aqui no host, só quer adicionar.
[02:15 - 02:18] Eu vou digitar aqui, yes, tem que pôr a palavra yes.
[02:18 - 02:21] Ele adicionou aqui na minha lista de hosts conhecidos.
[02:21 - 02:24] E eu vou vir aqui e eu vou digitar a minha senha.
[02:25 - 02:27] Então, bem prático, olha lá, apertei enter.
[02:28 - 02:30] Eu estou dentro do meu servidor, dentro do Windows.
[02:30 - 02:38] Então, no Windows, eu consigo instalar nativamente nele um Cliente Open SSH e também um Servidor Open SSH, caso necessário.
[02:38 - 02:47] E através desse aplicativo Terminal, que é maravilhoso, eu consigo gerenciar normal o meu SSH aqui, como se eu estivesse no Mac.
[02:47 - 02:50] Pessoal, não tem diferença nenhuma desse Terminal aqui, Terminal do Mac.
[02:50 - 02:51] Exatamente igual.
[02:51 - 02:56] Então, muito prático você poder fazer acesso aí ao SSH aqui no Windows.

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui no Windows, você também vai conseguir fazer um acesso SSH nativo no seu servidor.
Então, eu estou aqui no Windows 11. No Windows 11, não precisa fazer o que eu vou mostrar aqui para vocês, tá bom?
Mas caso vocês estejam no Windows 10 ou no Windows 11, que não seja o Pro, vocês vão ter que fazer isso daí.
Então, o primeiro passo, pessoal, é vocês abrirem aqui o Microsoft Store, vocês vão pesquisar aqui por Terminal.
Então, você vai encontrar um aplicativo da própria Microsoft chamado Windows Terminal, da própria Microsoft, esse aplicativo.
Ele é gratuito, você vai instalar ele, porque esse aqui vai ser um dos melhores terminais que você vai poder utilizar aqui no Windows, tá?
Ele fica nativo no seu Windows, olha, é um terminal completo para você utilizar.
Mas além disso, pessoal, se você está no Windows 10 ou no Windows 11, você vai vir aqui e vai digitar a palavra opcional.
Você vai ter aqui, pessoal, essa tela do Windows, olha, chamada Recursos Opcionais.
Aqui em Recursos Opcionais, eu já tenho aqui no meu caso, né, o Cliente SSH.
Então, caso você não tenha instalado no seu Windows um Cliente SSH, você vai vir aqui em cima, olha, Exibir Recursos, para adicionar.
Você vai digitar aqui, ó, SSH e você vai marcar tanto o Servidor SSH quanto o Cliente SSH.
E vai clicar aqui em Avançar para você poder instalar ele efetivamente na sua máquina.
Então, isso aqui funciona tanto no Windows 10 quanto no Windows 11, tá, pessoal?
E aí, uma vez que você instalar aqui o Cliente Open SSH e o Servidor Open SSH, tá tudo certo, você vai conseguir acessar aqui a sua VPS.
E aqui, pessoal, vai ser o mesmo processo lá do Mac.
Então, eu tenho aqui o IP, deixa eu pegar aqui o IP do meu Manager aqui.
O que eu vou fazer? Eu vou digitar, uma vez que eu instalei lá o Cliente Open SSH e o Servidor Open SSH, o comandinho SSH vai estar disponível para você aqui no Windows.
Então, SSH, root, arroba, e aí você vai colar aqui o IP lá da sua máquina da Retner.
Ele vai fazer aquela mesma pergunta que ele não tem aqui no host, só quer adicionar.
Eu vou digitar aqui, yes, tem que pôr a palavra yes.
Ele adicionou aqui na minha lista de hosts conhecidos.
E eu vou vir aqui e eu vou digitar a minha senha.
Então, bem prático, olha lá, apertei enter.
Eu estou dentro do meu servidor, dentro do Windows.
Então, no Windows, eu consigo instalar nativamente nele um Cliente Open SSH e também um Servidor Open SSH, caso necessário.
E através desse aplicativo Terminal, que é maravilhoso, eu consigo gerenciar normal o meu SSH aqui, como se eu estivesse no Mac.
Pessoal, não tem diferença nenhuma desse Terminal aqui, Terminal do Mac.
Exatamente igual.
Então, muito prático você poder fazer acesso aí ao SSH aqui no Windows.
