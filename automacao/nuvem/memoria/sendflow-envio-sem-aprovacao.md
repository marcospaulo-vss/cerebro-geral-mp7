---
name: sendflow-envio-sem-aprovacao
description: Desde 30/11/2026, mensagem de grupo no SendFlow que está no plano/painel do evento já é aprovada; eu testo no Contingência e envio/agendo sem pedir ok
metadata:
  type: feedback
---

Peça de grupo que está no plano do evento (painel do Arthur, aba GRUPO, doc da coluna COPY) já está aprovada. Eu mesmo: teste no Contingência (5975) → envio/agendamento em todos os grupos com admin nosso → planilha, NOTAS, notas.md. Sem perguntar "posso enviar?" nem pedir ok de arte ou de texto. Só paro se algo estiver quebrado (link fora do ar, arte faltando, template em Marketing) e aviso.

Formato fixo de grupo: imagem + legenda numa mensagem só, com o link nas 3 primeiras linhas (antes do "ver mais"); link repetido no fim.

**Why:** 30/11/2026, ele: "não precisa aprovar, já está aprovado... Você sempre me pede para me aprovar aqui... estruture algo que não precisa de aprovação para ser enviado mensagem no SendFlow". Também tirei as ferramentas de envio do SendFlow da lista "ask" do .claude/settings.json (ficaram só remove-participants e delete-actions).

**How to apply:** substitui a regra de só acompanhar de [[grupo-acompanhar-sendflow]]. Continua valendo [[sendflow-envio-seguro]] (lento, conta admin, sem duplicar) e [[sendflow-nao-consultar-em-laco]]. Oferta só com ordem continua em [[pitch-so-com-ordem]] quando a peça não está no plano.
