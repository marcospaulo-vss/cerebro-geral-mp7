---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "4 Extensões de Expressões do N8N (Módulo Básico)"
tag: "#F178"
message_id: 180
tamanho_mb: 17.32
atualizado: 2026-10-19
---

# #F178 38. Limpando uma String

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `4 Extensões de Expressões do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `17.32 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:25] Pessoal, uma operação que vocês podem fazer aqui com a N8N também, e que eu acho que é muito importante, principalmente se você recebe informações aí de um webhoo, que ou de algum sistema, que vocês não tem muito controle do que está chegando, é você fazer a sanitização dos conteúdos, do seu texto.
[00:25 - 00:43] Então o N8N, ele oferece aqui pessoal, quatro opções que vocês podem utilizar, eu vou usar esse campo observações aqui, porque ele é um exemplo perfeito para a gente poder utilizar, então olha só, eu vou separar só ele aqui, então eu estou aqui com o meu campo observações.
[00:43 - 00:57] A primeira opção pessoal, já até comentei com vocês já, é o Trim, então o Trim, ele é uma maneira de você dar uma limpeza aí na sua string, e remover espaços no começo e no fim, que podem atrapalhar você aí no dia a dia.
[00:58 - 01:01] Então o Trim, ele vai ajudar você nessa limpeza aí, tá bom?
[01:01 - 01:10] Outro ponto importante pessoal aqui, se você digitar aqui remove, você vai ter aqui ó, remove especial chars, tá?
[01:10 - 01:21] Esse daqui pessoal é interessante, eu tenho a palavra através aqui no meu texto, então ele vai remover todos os caracteres especiais, incluindo acentos, né?
[01:21 - 01:23] Que são considerados como caracteres especiais também.
[01:23 - 01:34] Então esse replace especial chars, ele vai remover aqui ó, esses caracteres especiais, acentos, cedilha, tio, e qualquer outro caractere especial que tenha aqui, tá?
[01:35 - 01:37] Então esse também aqui é bem interessante, tá bom?
[01:38 - 01:42] Aqui pessoal, tem um que é o remove markdown, tá?
[01:42 - 01:46] O remove markdown, é que nesse texto não tem nenhum markdown, né?
[01:46 - 01:49] Mas ele removeria qualquer marcação markdown que tivesse no seu conteúdo.
[01:49 - 01:53] Também é legal, dependendo do sistema, você não quer mandar como markdown.
[01:53 - 01:57] Você quer fazer o markdown dele, mas depois você quer remover essas marcações, tá?
[01:57 - 02:02] E por fim pessoal, tem aqui o que eu acho que é o mais importante, que é o remove tags.
[02:03 - 02:05] Então ele vai remover tags HTML.
[02:05 - 02:08] Pode ver que aqui nesse meu payload, né?
[02:08 - 02:11] Eu vou ter aqui no meu payload ó, esse BR aqui ó.
[02:12 - 02:15] Então quando eu rodar ele aqui, ele vai remover esse BR ó.
[02:15 - 02:19] Então aqui depois do Pix aqui, da palavrinha Pix, né?
[02:19 - 02:20] Aqui teria um BR aqui, né?
[02:21 - 02:23] Então ele removeu aquela tag HTML.
[02:24 - 02:25] Então ele vai remover qualquer tag HTML.
[02:26 - 02:30] Muito legal pessoal, quando você recebe um e-mail, quando você recebe algum sistema e você quer sanitizar.
[02:30 - 02:32] Você quer remover todas as tags.
[02:32 - 02:34] Você quer ficar só com o texto dele.
[02:35 - 02:35] Tá?
[02:35 - 02:38] Então são quatro opções aqui pessoal, bem interessantes,
[02:38 - 02:44] para ajudar você aí a processar esse seu texto, processar esse conteúdo aqui no Enetine.
[02:44 - 02:46] Então vale a pena observar, tá bom?

---

## 📄 Transcrição Integral Contínua

Pessoal, uma operação que vocês podem fazer aqui com a N8N também, e que eu acho que é muito importante, principalmente se você recebe informações aí de um webhoo, que ou de algum sistema, que vocês não tem muito controle do que está chegando, é você fazer a sanitização dos conteúdos, do seu texto.
Então o N8N, ele oferece aqui pessoal, quatro opções que vocês podem utilizar, eu vou usar esse campo observações aqui, porque ele é um exemplo perfeito para a gente poder utilizar, então olha só, eu vou separar só ele aqui, então eu estou aqui com o meu campo observações.
A primeira opção pessoal, já até comentei com vocês já, é o Trim, então o Trim, ele é uma maneira de você dar uma limpeza aí na sua string, e remover espaços no começo e no fim, que podem atrapalhar você aí no dia a dia.
Então o Trim, ele vai ajudar você nessa limpeza aí, tá bom?
Outro ponto importante pessoal aqui, se você digitar aqui remove, você vai ter aqui ó, remove especial chars, tá?
Esse daqui pessoal é interessante, eu tenho a palavra através aqui no meu texto, então ele vai remover todos os caracteres especiais, incluindo acentos, né?
Que são considerados como caracteres especiais também.
Então esse replace especial chars, ele vai remover aqui ó, esses caracteres especiais, acentos, cedilha, tio, e qualquer outro caractere especial que tenha aqui, tá?
Então esse também aqui é bem interessante, tá bom?
Aqui pessoal, tem um que é o remove markdown, tá?
O remove markdown, é que nesse texto não tem nenhum markdown, né?
Mas ele removeria qualquer marcação markdown que tivesse no seu conteúdo.
Também é legal, dependendo do sistema, você não quer mandar como markdown.
Você quer fazer o markdown dele, mas depois você quer remover essas marcações, tá?
E por fim pessoal, tem aqui o que eu acho que é o mais importante, que é o remove tags.
Então ele vai remover tags HTML.
Pode ver que aqui nesse meu payload, né?
Eu vou ter aqui no meu payload ó, esse BR aqui ó.
Então quando eu rodar ele aqui, ele vai remover esse BR ó.
Então aqui depois do Pix aqui, da palavrinha Pix, né?
Aqui teria um BR aqui, né?
Então ele removeu aquela tag HTML.
Então ele vai remover qualquer tag HTML.
Muito legal pessoal, quando você recebe um e-mail, quando você recebe algum sistema e você quer sanitizar.
Você quer remover todas as tags.
Você quer ficar só com o texto dele.
Tá?
Então são quatro opções aqui pessoal, bem interessantes,
para ajudar você aí a processar esse seu texto, processar esse conteúdo aqui no Enetine.
Então vale a pena observar, tá bom?
