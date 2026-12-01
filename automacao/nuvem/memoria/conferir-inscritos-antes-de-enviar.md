---
name: conferir-inscritos-antes-de-enviar
description: Inscrições entram o dia todo; antes de cada envio refazer as listas (inscritos e não inscritos) e conferir o número com a planilha
metadata:
  type: feedback
---

Antes de todo envio de API (e de qualquer peça por público), refazer as listas na hora — inscritos da lista do AC menos quem saiu, não inscritos = base − inscritos − quem saiu — e conferir o total com a planilha de inscritos do evento. Informar o número que foi para cada público.

**Why:** Marcos Paulo, 29/10/2026: "sempre está se inscrevendo pessoas, sempre olhe na planilha os números das pessoas… antes de enviar, sempre faça esse check-up". A aba INSCRITOS da planilha de mensageria do ATM 2 Elaine parou em 26/10.

**How to apply:** nos scripts de agenda, chamar `lista_insc.py` e `lista.py` no minuto do envio (não reaproveitar lista do teste) e registrar o total. Ver [[link-inscrito-vs-nao-inscrito]] e [[canais-padrao-api-email]].
