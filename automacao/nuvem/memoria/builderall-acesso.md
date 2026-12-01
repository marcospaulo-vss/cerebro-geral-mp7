---
name: builderall-acesso
description: Acesso à API do Builderall/MailingBoss; chave em ~/.config/builderall/api_key, vai no caminho da URL
metadata:
  type: reference
---

Conectado em 07/11/2026. API do MailingBoss (Builderall): base em `~/.config/builderall/base_url` (`https://member.mailingboss.com/integration/index.php`), chave em `~/.config/builderall/api_key` (600, fora do repo). A chave vai no caminho, não em cabeçalho: GET `<base>/lists/<chave>` lista os formulários e listas (testado, HTTP 200). Por isso não colar URL com a chave em log, nota ou commit. Só esse endpoint foi testado; o restante veio sem documentação oficial (a página do knowledgebase deu 404). Ver [[activecampaign-acesso]].
