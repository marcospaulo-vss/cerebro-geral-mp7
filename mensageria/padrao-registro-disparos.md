---
tipo: regra
atualizado: 2026-10-22
---

# Padrão de registro dos disparos

Pedido do Marcos Paulo em 22/10/2026, depois do ATM do Prof. Marcio: o histórico de comunicação é nosso e tem que ficar padronizado, em sequência e com prova. Volta para [[mensageria/CONTEXT|Mensageria]].

## Nome de todo disparo

`Lista · Etapa · Código · Peça`. Ex.: `Pré-checkout HM · Live · L1 · Falta 1 hora (página de inscrição)`.

| Parte | Valores |
|---|---|
| Lista | nome da base (Ex-alunos, Acelera, Pré-checkout HM, Inscritos, Inscritos fora do grupo); "(não inscritos)" quando for o recorte |
| Etapa | Reativação, Convite, Meteórico, Live, Recuperação, Oferta |
| Código | R (reativação), C (convite), M/H/T (amanhã, hoje, tarde), L (live), G (grupo), O (oferta), E (e-mail); A/B leva -A e -B |
| Peça | o tema em poucas palavras |

## O que cada linha guarda

Data e hora real (Brasília), público com quantidade, canal e número ou campanha, template e categoria, copy completa, arte, link do botão, métricas do sistema de origem, custo e observação do que deu errado. Teste no número de teste (final 1203) de 15 a 10 min antes. O que não saiu fica num bloco cinza no fim.

## Onde fica

- Planilha de mensageria do projeto: uma linha por disparo, um embaixo do outro, por canal (abas API e e-mail).
- Drive do projeto: pasta `Mensageria <projeto>` com `API`, `E-mail` e `Grupo`, um documento por canal com copy, arte e métricas, e um `LEIA PRIMEIRO` com o padrão e as fontes. Modelo: ATM Marcio, pasta "Mensageria ATM 19 a 21-10" dentro de "ATM - Black Friday".
- No repo, só o `notas.md` do projeto (sem dado de lead).

## Fontes (o que vale como prova)

| Canal | Fonte | Cuidado |
|---|---|---|
| API | Infobip `messages-api/1/logs` por bulkId (guardar o bulkId de todo lote no log de envio) | o relatório some em ~48 h: levantar no dia seguinte |
| API | Infobip `whatsapp/2/senders/{n}/templates` para texto e categoria | |
| API | o saldo é da **conta inteira** (todos os números e projetos) | ❌ 23/10: o L1 do ATM "custou o dobro" porque o projeto P3 disparou 8.160 msgs pelo 7946 na mesma janela. Antes de ratear, contar no log todas as mensagens da conta na janela |
| API | saldo antes e depois de **cada** disparo, gravado no log de envio | ❌ 22/10: custo cobrado na hora; sem leitura de saldo o custo vira estimativa, e disparos simultâneos só dão custo por rateio. Disparar um público por vez ou ler o saldo entre eles |
| E-mail | ActiveCampaign v3 (campanha) e v1 `message_view` (HTML, assunto, link) | fuso da conta é Chicago (+2 h para Brasília) |
| Links | abrir o link curto e ver o destino | ❌ 21/10: e-mails das 18h30 e 19h30 saíram para a página, anotado como Zoom |
| Grupo | painel do Sendflow | sem MCP aprovado, conferir à mão |
