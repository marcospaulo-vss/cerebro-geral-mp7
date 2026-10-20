---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "7. Setup Evolution API 2"
tag: "#F118"
message_id: 120
tamanho_mb: 26.78
atualizado: 2026-10-19
---

# #F118 92. Atualização da Evolution API

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `7. Setup Evolution API 2`
- **Tamanho do Arquivo Original:** `26.78 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Pessoal, e também tem a situação de você querer atualizar a Evolution, em algum momento você vai atualizar a sua Evolution, então nesse momento que eu não tenho uma versão nova para colocar nela, mas basicamente é você acessar o Docker Hub e na comunidade eu vou sempre publicar para vocês as versões novas e é bom frisar sempre, nem sempre eu vou publicar no dia, eu vou publicar depois que eu testar, então se eu sair uma versão na segunda-feira e eu publicar na quarta-feira,
[00:29 - 00:51] porque eu testei a versão segunda, terça, aí eu tive um veredito, aí eu tive uma opinião sobre ela, aí eu vou publicar na comunidade, gente, pode rodar, gente, não pode rodar, gente, vamos ficar de olho, olha, esses são os novos recursos, porque senão pessoal, fica uma corrida contra o tempo ali e aí o cliente fica fora do ar, que não pode acontecer, né?
[00:51 - 01:07] Então vem aqui e viu que tem a versão 2.0.10, basicamente vocês vão vir aqui nessa imagem e mudar para a versão que vocês querem atualizar, caso vocês não queiram mudar a versão, pode ser que vocês modifiquem alguma configuração, alguma variável de ambiente,
[01:07 - 01:27] ou até mesmo vem aqui e dê mais memória, dê mais CPU, mude ele de máquina, então é um processo bem simples, vocês vão copiar o stack, depois que vocês fizerem a modificação, sempre, nunca modifique no Portainer, sempre modifique na sua máquina e só cola no Portainer as modificações.
[01:27 - 01:41] Eu vou colar aqui as modificações que eu fiz e eu vou apertar o botãozinho aqui, ó, eu vou selecionar esse Prune Services e eu vou apertar a opção aqui, ó, Update the Stack e eu vou marcar a opção Repool Imagem Redeploy.
[01:42 - 01:55] Feito isso, pessoal, o Docker vai baixar a imagem nova, ele vai matar o container que está rodando, ele vai remover esse container que está rodando e ele vai lançar o novo container com a nova imagem para o ar da Revolution.
[01:56 - 02:08] Basicamente é isso que ele vai fazer para você, né, você vai poder vir aqui, como eu não modifiquei nada, né, então ele não mexeu, o Docker é assim, eu copiei o stack, é o mesmo igualzinho que estava rodando, então ele falou assim, opa, não mudou nada, então eu não vou mexer.
[02:08 - 02:18] Se eu mudasse uma variável de ambiente, a versão, alguma coisinha, ele recriaria, mas como eu não mudei nada no stack e atualizei, não serviu de nada, o Docker sempre preza por manter a coisa funcionando.
[02:18 - 02:36] Então, é bem simples, só fica de olho na comunidade, onde eu publico para vocês ali as notícias, para vocês ficarem por dentro dos releases, qual que é o veredito, se você pode utilizar, não pode utilizar, se tem coisa, tem que ficar atento, se tem coisa ali que é de teste ainda, para que vocês não entrem em fria, meu objetivo é que vocês não entrem em fria, tá gente?
[02:37 - 02:41] Então, um abraço para vocês aí e até o próximo módulo.

---

## 📄 Transcrição Integral Contínua

Pessoal, e também tem a situação de você querer atualizar a Evolution, em algum momento você vai atualizar a sua Evolution, então nesse momento que eu não tenho uma versão nova para colocar nela, mas basicamente é você acessar o Docker Hub e na comunidade eu vou sempre publicar para vocês as versões novas e é bom frisar sempre, nem sempre eu vou publicar no dia, eu vou publicar depois que eu testar, então se eu sair uma versão na segunda-feira e eu publicar na quarta-feira,
porque eu testei a versão segunda, terça, aí eu tive um veredito, aí eu tive uma opinião sobre ela, aí eu vou publicar na comunidade, gente, pode rodar, gente, não pode rodar, gente, vamos ficar de olho, olha, esses são os novos recursos, porque senão pessoal, fica uma corrida contra o tempo ali e aí o cliente fica fora do ar, que não pode acontecer, né?
Então vem aqui e viu que tem a versão 2.0.10, basicamente vocês vão vir aqui nessa imagem e mudar para a versão que vocês querem atualizar, caso vocês não queiram mudar a versão, pode ser que vocês modifiquem alguma configuração, alguma variável de ambiente,
ou até mesmo vem aqui e dê mais memória, dê mais CPU, mude ele de máquina, então é um processo bem simples, vocês vão copiar o stack, depois que vocês fizerem a modificação, sempre, nunca modifique no Portainer, sempre modifique na sua máquina e só cola no Portainer as modificações.
Eu vou colar aqui as modificações que eu fiz e eu vou apertar o botãozinho aqui, ó, eu vou selecionar esse Prune Services e eu vou apertar a opção aqui, ó, Update the Stack e eu vou marcar a opção Repool Imagem Redeploy.
Feito isso, pessoal, o Docker vai baixar a imagem nova, ele vai matar o container que está rodando, ele vai remover esse container que está rodando e ele vai lançar o novo container com a nova imagem para o ar da Revolution.
Basicamente é isso que ele vai fazer para você, né, você vai poder vir aqui, como eu não modifiquei nada, né, então ele não mexeu, o Docker é assim, eu copiei o stack, é o mesmo igualzinho que estava rodando, então ele falou assim, opa, não mudou nada, então eu não vou mexer.
Se eu mudasse uma variável de ambiente, a versão, alguma coisinha, ele recriaria, mas como eu não mudei nada no stack e atualizei, não serviu de nada, o Docker sempre preza por manter a coisa funcionando.
Então, é bem simples, só fica de olho na comunidade, onde eu publico para vocês ali as notícias, para vocês ficarem por dentro dos releases, qual que é o veredito, se você pode utilizar, não pode utilizar, se tem coisa, tem que ficar atento, se tem coisa ali que é de teste ainda, para que vocês não entrem em fria, meu objetivo é que vocês não entrem em fria, tá gente?
Então, um abraço para vocês aí e até o próximo módulo.
