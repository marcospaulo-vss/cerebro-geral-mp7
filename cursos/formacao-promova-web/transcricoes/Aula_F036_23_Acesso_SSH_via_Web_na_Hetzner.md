---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "4. Acesso Via SSH da VPS com Termius"
tag: "#F036"
message_id: 38
tamanho_mb: 11.27
atualizado: 2026-10-19
---

# #F036 23. Acesso SSH via Web na Hetzner

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `4. Acesso Via SSH da VPS com Termius`
- **Tamanho do Arquivo Original:** `11.27 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Pessoal, antes de mostrar o Termius para vocês, eu vou mostrar aqui como que você faz o acesso SSH na Retner, tá?
[00:09 - 00:14] Então aqui na Retner, pessoal, você vai acessar aqui alguma das suas máquinas, tá?
[00:14 - 00:17] E você vai ter aqui em cima esse ícone, ó, Console.
[00:17 - 00:23] Você vai clicar nele e você vai cair no console da Retner, tá?
[00:23 - 00:29] Então você já cai e você vai poder vir aqui e fazer o login, o seu usuário e senha, tá pessoal?
[00:29 - 00:36] Então, por aqui, você consegue ter algum tipo de acesso SSH no seu servidor.
[00:36 - 00:37] Deixa eu entrar aqui para vocês verem.
[00:42 - 00:44] Tá lá, tô dentro da minha máquina.
[00:44 - 00:48] O problema, pessoal, é que é um terminal muito limitado.
[00:48 - 00:50] Esse da Retner, então, nem se fala.
[00:50 - 00:54] Eu só tenho elogios para a Retner, mas que o terminal dela é ruim, é.
[00:54 - 00:55] O terminal web, né?
[00:55 - 00:56] Por quê, pessoal?
[00:56 - 00:59] Se eu for colar, quem usa o instalador da Promovive, quando você cola o comando,
[00:59 - 01:03] vem tudo errado, porque eles trocam aqui caracteres.
[01:03 - 01:06] Então, pessoal, tem aqui, ó, para uma emergência.
[01:06 - 01:08] Luiz, nossa, estou numa emergência, cara.
[01:08 - 01:13] Se você não tem saída, pessoal, aí sim, vem aqui e usa esse terminal.
[01:13 - 01:19] Qualquer outra possibilidade que você tem, pessoal, de evitar acessar o terminal,
[01:19 - 01:24] vamos evitar acessar o terminal, pessoal, porque esse terminal web aqui, ele realmente é queixo duro,
[01:25 - 01:28] é ruinzinho da gente poder mexer nele, tá, pessoal?
[01:28 - 01:32] Então, realmente, no dia a dia, vocês vão encontrar várias dificuldades aqui
[01:32 - 01:33] ao manipular esse terminal.
[01:33 - 01:36] Então, fica aqui o registro, porque caso, numa emergência,
[01:37 - 01:41] vocês precisem acessar um sistema, vocês vão poder vir aqui e acessar o terminal.
[01:42 - 01:45] É só clicar nesse íconezinho aqui no console da Retner.

---

## 📄 Transcrição Integral Contínua

Pessoal, antes de mostrar o Termius para vocês, eu vou mostrar aqui como que você faz o acesso SSH na Retner, tá?
Então aqui na Retner, pessoal, você vai acessar aqui alguma das suas máquinas, tá?
E você vai ter aqui em cima esse ícone, ó, Console.
Você vai clicar nele e você vai cair no console da Retner, tá?
Então você já cai e você vai poder vir aqui e fazer o login, o seu usuário e senha, tá pessoal?
Então, por aqui, você consegue ter algum tipo de acesso SSH no seu servidor.
Deixa eu entrar aqui para vocês verem.
Tá lá, tô dentro da minha máquina.
O problema, pessoal, é que é um terminal muito limitado.
Esse da Retner, então, nem se fala.
Eu só tenho elogios para a Retner, mas que o terminal dela é ruim, é.
O terminal web, né?
Por quê, pessoal?
Se eu for colar, quem usa o instalador da Promovive, quando você cola o comando,
vem tudo errado, porque eles trocam aqui caracteres.
Então, pessoal, tem aqui, ó, para uma emergência.
Luiz, nossa, estou numa emergência, cara.
Se você não tem saída, pessoal, aí sim, vem aqui e usa esse terminal.
Qualquer outra possibilidade que você tem, pessoal, de evitar acessar o terminal,
vamos evitar acessar o terminal, pessoal, porque esse terminal web aqui, ele realmente é queixo duro,
é ruinzinho da gente poder mexer nele, tá, pessoal?
Então, realmente, no dia a dia, vocês vão encontrar várias dificuldades aqui
ao manipular esse terminal.
Então, fica aqui o registro, porque caso, numa emergência,
vocês precisem acessar um sistema, vocês vão poder vir aqui e acessar o terminal.
É só clicar nesse íconezinho aqui no console da Retner.
