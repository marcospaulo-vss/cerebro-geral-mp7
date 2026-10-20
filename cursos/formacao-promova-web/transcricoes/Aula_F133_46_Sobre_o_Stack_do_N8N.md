---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "9. N8N"
tag: "#F133"
message_id: 135
tamanho_mb: 37.1
atualizado: 2026-10-19
---

# #F133 46. Sobre o Stack do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `9. N8N`
- **Tamanho do Arquivo Original:** `37.1 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:08] Pessoal, eu deixei para vocês aqui o stack do N8N, então são três stacks, tá bom?
[00:08 - 00:26] Eu vou passar com vocês aqui por cada um deles, mas fazendo um overview do N8N, pessoal, ele é composto por esses três stacks aqui, cada stack corresponde a uma parte da ferramenta, então eu vou ter o editor, eu vou ter os webhooks e eu vou ter os workers.
[00:26 - 00:32] O editor é aquela interface que você abre para poder configurar ali os seus workflows, tá?
[00:32 - 00:39] O webhook, pessoal, é aquele endereço que você tem em produção para que os sistemas possam enviar para você as mensagens, tá?
[00:39 - 00:43] O editor não é escalável, o webhook, ele é escalável, tá?
[00:44 - 00:53] E eu vou ter os workers que efetivamente vão processar o seu workflow, então você vai receber no serviço do webhook,
[00:53 - 00:59] ele salvou no banco de dados, o restante do processamento acontece ali nos workers, tá?
[00:59 - 01:02] Então, é importante, pessoal, que vocês entendam esse funcionamento.
[01:02 - 01:07] Eu vou deixar aqui para vocês, como conteúdo extra desse módulo, um vídeo do nosso YouTube,
[01:07 - 01:12] onde eu mostro, eu faço até um exemplo lá de como é que funciona o N8N,
[01:12 - 01:15] até para que você possa entender melhor como que funciona a ferramenta, tá?
[01:15 - 01:19] Então, são três stacks, estão disponíveis para download para vocês, tá?
[01:19 - 01:21] E de novo, pessoal, aquela mesma ladrinha de sempre.
[01:22 - 01:25] Mantenha o stack na sua máquina, edita na sua máquina.
[01:25 - 01:30] Quando for pôr no Portainer, você vai no Portainer e já edita direto no Portainer, tá, pessoal?
[01:30 - 01:35] Então, assim, salva na máquina, edita na sua máquina, copia e cola no Portainer.
[01:35 - 01:39] Não edita lá direto, não faz a mudança no Portainer, tá?
[01:40 - 01:41] Sem refletir isso na sua máquina.
[01:41 - 01:44] Porque se você perder no Portainer, você não tem mais nada.
[01:44 - 01:46] E o N8N, pessoal, não pode perder o stack dele.
[01:47 - 01:49] Daqui a pouquinho eu vou explicar as variáveis de ambiente.
[01:49 - 01:52] Tem uma variável de ambiente ali que se perder, já era.
[01:52 - 01:54] Então, tem que ficar muito atento, tá, pessoal?
[01:54 - 01:55] É sua responsabilidade.
[01:56 - 02:01] Você que instala, você que vende como serviço, você que é consultor, você que é uma agência,
[02:01 - 02:06] você tem que ter responsabilidade e armazenar bem esses stacks aqui
[02:06 - 02:10] para que não aconteça nenhum problema de principalmente perder, tá bom, pessoal?
[02:10 - 02:12] Então, só para ficar um alerta para vocês aí.

---

## 📄 Transcrição Integral Contínua

Pessoal, eu deixei para vocês aqui o stack do N8N, então são três stacks, tá bom?
Eu vou passar com vocês aqui por cada um deles, mas fazendo um overview do N8N, pessoal, ele é composto por esses três stacks aqui, cada stack corresponde a uma parte da ferramenta, então eu vou ter o editor, eu vou ter os webhooks e eu vou ter os workers.
O editor é aquela interface que você abre para poder configurar ali os seus workflows, tá?
O webhook, pessoal, é aquele endereço que você tem em produção para que os sistemas possam enviar para você as mensagens, tá?
O editor não é escalável, o webhook, ele é escalável, tá?
E eu vou ter os workers que efetivamente vão processar o seu workflow, então você vai receber no serviço do webhook,
ele salvou no banco de dados, o restante do processamento acontece ali nos workers, tá?
Então, é importante, pessoal, que vocês entendam esse funcionamento.
Eu vou deixar aqui para vocês, como conteúdo extra desse módulo, um vídeo do nosso YouTube,
onde eu mostro, eu faço até um exemplo lá de como é que funciona o N8N,
até para que você possa entender melhor como que funciona a ferramenta, tá?
Então, são três stacks, estão disponíveis para download para vocês, tá?
E de novo, pessoal, aquela mesma ladrinha de sempre.
Mantenha o stack na sua máquina, edita na sua máquina.
Quando for pôr no Portainer, você vai no Portainer e já edita direto no Portainer, tá, pessoal?
Então, assim, salva na máquina, edita na sua máquina, copia e cola no Portainer.
Não edita lá direto, não faz a mudança no Portainer, tá?
Sem refletir isso na sua máquina.
Porque se você perder no Portainer, você não tem mais nada.
E o N8N, pessoal, não pode perder o stack dele.
Daqui a pouquinho eu vou explicar as variáveis de ambiente.
Tem uma variável de ambiente ali que se perder, já era.
Então, tem que ficar muito atento, tá, pessoal?
É sua responsabilidade.
Você que instala, você que vende como serviço, você que é consultor, você que é uma agência,
você tem que ter responsabilidade e armazenar bem esses stacks aqui
para que não aconteça nenhum problema de principalmente perder, tá bom, pessoal?
Então, só para ficar um alerta para vocês aí.
