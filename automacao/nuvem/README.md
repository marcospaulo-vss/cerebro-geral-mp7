---
tipo: guia
atualizado: 2026-12-01
---

# Claude no celular: Remote Control e nuvem

Duas formas de usar o cérebro pelo celular (app do Claude, aba **Code**, ou claude.ai/code).

| Forma | Quando usar | O que precisa |
|---|---|---|
| **Remote Control** (principal) | Mac ligado | Já ligado em todas as sessões (`remoteControlAtStartup`). Abre a sessão do Mac no celular, com tudo: chaves, MCPs, vigias |
| **Sessão na nuvem** (reserva) | Mac desligado ou com problema | Ambiente em claude.ai/code com as chaves (abaixo) e os conectores do claude.ai |

## Montar a reserva na nuvem (uma vez)

1. **Gerar as chaves no Mac:** `python3 -I automacao/nuvem/gerar-chaves.py <pasta fora do git>`. O bloco já vai para a área de transferência; o arquivo mostra também os cabeçalhos dos conectores. Apague o arquivo depois.
2. **Criar o ambiente:** claude.ai/code › escolher o repositório `cerebro-geral-mp7` › ambiente › editar:
   - **Environment variables:** colar o bloco (3 linhas: `MP7_CONFIG_B64`, `INFOBIP_BASE_URL`, `INFOBIP_API_KEY`).
   - **Network access:** Limited, com estes domínios em Allowed domains:
     `*.api-us.infobip.com`, `api.switchy.io`, `graphql.switchy.io`, `n8n.grupoparticipa.app.br`, `script.google.com`, `script.googleusercontent.com`, `*.activehosted.com`, `*.api-us1.com`, `api.manychat.com`, `*.unnichat.app`, `*.unnichat.com.br`, `sendflow.pro`, `*.sendflow.pro`, `sndflw.com`, `o.guardioesdolegado.com.br`, `gist.githubusercontent.com`, `api.github.com`
   - O ambiente é só do Marcos Paulo; não compartilhar (variáveis do ambiente ficam visíveis para quem usa).
3. **Conectores** em claude.ai › Customize › Connectors › Add custom connector (valem na nuvem e no chat do app):

| Conector | Endereço | Login |
|---|---|---|
| SendFlow | já existe na conta | — |
| Google Sheets, Drive, Docs | já existem | — |
| ActiveCampaign | `https://drmarciosa79109.activehosted.com/api/agents/mcp/http` | entrar com a conta (OAuth) |
| ActiveCampaign ALP | `https://alp.activehosted.com/api/agents/mcp/http` | OAuth |
| Unnichat | `https://mcp.unnichat.app/mcp` | OAuth |
| n8n | `https://n8n.grupoparticipa.app.br/mcp-server/http` | Request headers: o `Authorization` do arquivo de chaves |
| Comercial | `https://grupoparticipa.app.br/api/mcp` | Request headers: o `Authorization` do arquivo de chaves |

## Como funciona

- No início de cada sessão o hook `SessionStart` roda `preparar.sh`: com `MP7_CONFIG_B64` presente, recria `~/.config/<serviço>/` (Infobip, Switchy, n8n, SendFlow, AC, ManyChat, Unnichat, painel, ponte da planilha). No Mac a variável não existe e ele não faz nada.
- As memórias do Mac ficam em `automacao/nuvem/memoria/` (telefones só com o final, sem e-mail). Atualizar: `python3 -I automacao/nuvem/sincronizar-memoria.py` e commit.
- Não vão para a nuvem: Hostinger, YouTube (login OAuth no Mac), MCPs locais de planilhas, ManyChat, YouTube e Clint (na nuvem, planilha pela ponte `planilha.py` ou pelo conector do Google Sheets), vigias com `caffeinate` e artes com Chrome.

## Trocar uma chave

Trocou a chave no Mac: rode o passo 1 de novo e substitua as linhas no ambiente.

## Infobip e Switchy pelo conector do n8n (01/12/2026)

Não têm conector próprio: o Claude do app usa o conector **n8n** e roda (execute_workflow, tipo webhook, `body`) estes fluxos; o resultado sai em get_execution (nó "Chama a …").

| Fluxo | ID | Corpo |
|---|---|---|
| [mp7] FERRAMENTA DO CLAUDE · Infobip | `PmxtonJb5deIhgjy` | `{metodo, caminho, corpo, confirmar}` · base `https://8k6q23.api-us.infobip.com` · ex.: GET `/whatsapp/2/senders/<remetente>/templates`, GET `/whatsapp/2/logs?bulkId=…`, POST `/whatsapp/1/message/template` |
| [mp7] FERRAMENTA DO CLAUDE · Switchy | `paCwNpEqaVGCxEyb` | `{acao: cliques, ids, dominio}` · `{acao: consulta, query}` · `{acao: criar, link}` · `{acao: editar, uniq, link}` |

Travas: tudo que não é leitura exige `confirmar: "SIM"` (só depois da prévia e da ordem do Marcos Paulo); no máximo 1000 mensagens por pedido. As chaves ficam nas credenciais do n8n (Infobip e Switchy API). O webhook só aceita chamada interna (IP 127.0.0.1); o caminho é pelo conector.
