---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "9. N8N"
tag: "#F131"
message_id: 133
tamanho_mb: 112.93
atualizado: 2026-10-19
---

# #F131 44. N8N - Visão Geral

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `9. N8N`
- **Tamanho do Arquivo Original:** `112.93 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:12] Olá, nesse módulo eu vou falar com vocês sobre como configurar o N8N no modo fila. O N8N pessoal, ele tem dois modos de funcionamento, tem o modo fila e o modo regular.
[00:13 - 00:24] O modo regular pessoal, ele é muito prático porque eu vou ter um único container e eu vou ter o banco do postgris, mais nada, eu não vou ter heads, eu não vou ter escalabilidade, eu não tenho nada.
[00:24 - 00:32] Porém pessoal, no dia a dia, o uso do N8N ele acaba impondo na gente que a gente use ele no modo fila.
[00:32 - 00:37] Então usar o N8N no modo regular pessoal, por mais que seja mais fácil, não é aconselhado.
[00:37 - 00:53] Aqui na promo web eu vou montar para vocês um conteúdo extra aqui sobre rodar ele sem ser em modo fila, mas pessoal, em produção não vale a pena, não aconselho, não recomendo que vocês usam o N8N sem ser através de fila.
[00:53 - 01:04] Então nesse módulo aqui eu vou explicar para vocês o serviço do N8N, são três stacks que compõem o N8N e é bom para vocês entenderem também como é que funciona algumas regrinhas de stack.
[01:04 - 01:14] Então faz esse curso com calma, assiste primeiro, depois você volta e executa a instalação, porque nossa sequência de cursos aqui, esse aqui já é o mais complexo.
[01:14 - 01:16] Aqui já começou um grau de dificuldade um pouquinho maior.
[01:17 - 01:29] Então rodar o N8N não é tão simples como rodar um Maltic, rodar um WordPress, rodar uma Evolution, ele já tem ali três serviços, vocês já vão ter que ter um trabalhinho a mais para poder configurar ele.
[01:29 - 01:34] E lembrando pessoal que o foco desse curso é um curso mais básico, uma instalação padrão do N8N.
[01:35 - 01:40] Com ela você vai conseguir rodar super bem o seu N8N.
[01:40 - 01:47] Luiz, eu quero mais, cara, o meu workflow aqui, eu vou ter 500 workflows, eu vou rodar um milhão de execuções por mês.
[01:47 - 01:55] Então vai lá na nossa formação do N8N, lá vai ter o curso de DevOps, que é um curso completo para você poder extrair o máximo possível do N8N.
[01:55 - 02:03] Nesse módulo aqui pessoal, para você que está começando agora, eu recomendo que você faça esse módulo e não entre na parte mais complexa ainda.
[02:04 - 02:07] Porque senão pessoal, é muita coisa para você aprender, é muita coisa para você lidar.
[02:07 - 02:14] Então, de novo, vai funcionar para você pessoal, para a grande maioria das pessoas, vamos chutar o número aí, 80% das pessoas,
[02:14 - 02:19] o que eu vou mostrar aqui vai servir super bem, não precisa de mais do que isso.
[02:19 - 02:25] Para esses 20%, pessoal, depois de um tempo usando a ferramenta, para quem já está mais familiarizado com o Docker,
[02:25 - 02:29] compensa ir lá e assistir aquele curso mais avançado, que ele é um curso avançado.
[02:29 - 02:36] Esse daqui não, esse daqui é um curso para você que acabou de entrar e quer ter o N8N funcionando bonitinho ali,
[02:37 - 02:44] rodando escalável de uma maneira simples, profissional e que não vai ficar travando e que vai ajudar você a rodar suas operações.
[02:44 - 02:52] Então, foca nesse curso, faz esse curso primeiro, faz esse curso duas, três, quatro vezes para você ficar familiarizado com ele,
[02:52 - 02:55] depois você parte para os módulos avançados, tá bom?

---

## 📄 Transcrição Integral Contínua

Olá, nesse módulo eu vou falar com vocês sobre como configurar o N8N no modo fila. O N8N pessoal, ele tem dois modos de funcionamento, tem o modo fila e o modo regular.
O modo regular pessoal, ele é muito prático porque eu vou ter um único container e eu vou ter o banco do postgris, mais nada, eu não vou ter heads, eu não vou ter escalabilidade, eu não tenho nada.
Porém pessoal, no dia a dia, o uso do N8N ele acaba impondo na gente que a gente use ele no modo fila.
Então usar o N8N no modo regular pessoal, por mais que seja mais fácil, não é aconselhado.
Aqui na promo web eu vou montar para vocês um conteúdo extra aqui sobre rodar ele sem ser em modo fila, mas pessoal, em produção não vale a pena, não aconselho, não recomendo que vocês usam o N8N sem ser através de fila.
Então nesse módulo aqui eu vou explicar para vocês o serviço do N8N, são três stacks que compõem o N8N e é bom para vocês entenderem também como é que funciona algumas regrinhas de stack.
Então faz esse curso com calma, assiste primeiro, depois você volta e executa a instalação, porque nossa sequência de cursos aqui, esse aqui já é o mais complexo.
Aqui já começou um grau de dificuldade um pouquinho maior.
Então rodar o N8N não é tão simples como rodar um Maltic, rodar um WordPress, rodar uma Evolution, ele já tem ali três serviços, vocês já vão ter que ter um trabalhinho a mais para poder configurar ele.
E lembrando pessoal que o foco desse curso é um curso mais básico, uma instalação padrão do N8N.
Com ela você vai conseguir rodar super bem o seu N8N.
Luiz, eu quero mais, cara, o meu workflow aqui, eu vou ter 500 workflows, eu vou rodar um milhão de execuções por mês.
Então vai lá na nossa formação do N8N, lá vai ter o curso de DevOps, que é um curso completo para você poder extrair o máximo possível do N8N.
Nesse módulo aqui pessoal, para você que está começando agora, eu recomendo que você faça esse módulo e não entre na parte mais complexa ainda.
Porque senão pessoal, é muita coisa para você aprender, é muita coisa para você lidar.
Então, de novo, vai funcionar para você pessoal, para a grande maioria das pessoas, vamos chutar o número aí, 80% das pessoas,
o que eu vou mostrar aqui vai servir super bem, não precisa de mais do que isso.
Para esses 20%, pessoal, depois de um tempo usando a ferramenta, para quem já está mais familiarizado com o Docker,
compensa ir lá e assistir aquele curso mais avançado, que ele é um curso avançado.
Esse daqui não, esse daqui é um curso para você que acabou de entrar e quer ter o N8N funcionando bonitinho ali,
rodando escalável de uma maneira simples, profissional e que não vai ficar travando e que vai ajudar você a rodar suas operações.
Então, foca nesse curso, faz esse curso primeiro, faz esse curso duas, três, quatro vezes para você ficar familiarizado com ele,
depois você parte para os módulos avançados, tá bom?
