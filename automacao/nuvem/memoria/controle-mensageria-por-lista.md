---
name: controle-mensageria-por-lista
description: "Padrão do Marcos Paulo: todo projeto de disparo tem um controle em MD com uma aba de API e outra de e-mail, por lista, com imagem, copy embaixo e link"
metadata:
  type: feedback
---

Pedido de 21/10/2026, para virar padrão sempre que ele pedir organização da mensageria: na pasta do projeto, `controle/api.md` e `controle/email.md` (as duas "abas").
- Separado por lista/base ("essa lista recebe isso"), em ordem cronológica, com uma tabela-resumo por lista no topo.
- Cada envio: título com data, hora, peça e status; a imagem (arte ou print do e-mail); a copy embaixo, em citação; template, link e número de enviados.
- Gerado por script (modelo: `projetos/grupo-participa/prof-marcio/atm-2026-10/pecas/fonte/gera-controle.py`, que puxa o texto da Infobip e tira print do HTML dos e-mails). Atualizar depois de cada disparo.
- Telefone e meeting ID com cara de celular não entram (o guard.js bloqueia); link da sala com senha fica na planilha.

**Why:** ele quer controle visual do que cada lista recebeu sem garimpar conversa.
**How to apply:** em todo projeto novo, criar `controle/` junto de notas.md; ver [[bloco-de-notas-projeto]] e [[atm-marcio-padrao-pecas]].
