---
name: pb-claudemp7-automatica
description: Planilha PB-CLAUDEMP7 reúne tudo que eu coleto do PB, atualizada de hora em hora pelo n8n; todo disparo novo do PB precisa subir a lista para o cruzamento pegar
metadata:
  type: project
---

Desde 03/11/2026 a planilha PB-CLAUDEMP7 (136kMts57PH5TlxhNATTUFOWA0FtY6y-uh_YgC5aOikc) é onde o Marcos Paulo vê tudo o que eu coleto do Patrimônio Brasil, uma aba por tipo. O n8n `[pb-2026-11] ATUALIZA PB-CLAUDEMP7` (k3hxb15UO6bgR6cu, às :35) lê a planilha de leads pela credencial "Ponte planilhas", que ele criou na tela, e grava as abas. Código do nó em `projetos/grupo-participa/elaine/pb-2026-11/pecas/fonte/n8n-claudemp7-montar-abas.js`.

**Why:** ele pediu "sempre atualizado" e preferiu o n8n ao Mac. Criar credencial e instalar agente no Mac são bloqueados pelo sistema de permissões: ele faz na tela.
**How to apply:** a cada disparo de recuperação do PB, logo após o envio: `python3 -I sobe-lista-disparo.py rjLk7YgFJU5qoQxa "<dd/mm hhhmm · nome>" "<aaaa-mm-dd hh:mm>" <VIP|GERAL> exata <lista>`. Sem isso, o disparo não entra no cruzamento. Ver [[planilha-sempre-atualizada]] e [[planilha-leads-pb-so-leitura]]. A chave da ponte passou pelo chat em 03/11: rotacionar.
