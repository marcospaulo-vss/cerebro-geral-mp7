---
tipo: referencia
dominio: mensageria
dono: Marcos Paulo
status: rascunho
atualizado: 2026-10-19
---

# n8n na mensageria: padrões e armadilhas

Volta para [[mensageria/CONTEXT]]. O disparo em si: [[mensageria/fluxo-de-disparo]].

**Origem:** Livro de Mensageria (seção 6), skill `n8n-mensageria` e READMEs de campanha do repositório `jotacraq/segundo-cerebro-ias` (lidos em 19/10/2026). Descrevem o n8n **do Grupo Participa**, que é o mesmo servidor da chave do Marcos Paulo (`n8n.grupoparticipa.app.br`).

## Acesso do Marcos Paulo

A chave fica em `~/.config/n8n/api_key`, carregada pelo terminal, com o comando `n8n-api`. Em 19/10/2026 a chave respondeu (HTTP 200), mas **a lista de workflows veio vazia**. O time do João Pedro registra 63 workflows na instância em 14/10. A chave provavelmente não enxerga os workflows (permissão da conta ou do projeto). Falta confirmar com quem administra. **A chave passou pelo chat: rotacionar depois.**
Fluxo de campanha pertence ao responsável do projeto. Aqui só se lê. Alterar ou ativar workflow só com pedido.

## A instância

- Auto-hospedada em VPS (Easypanel), plano **Community**: sem pastas, sem Variables e sem compartilhar credencial entre projetos.
- Há notas de instâncias mais antigas ainda citadas (Infra CSM e CNHF). Não se sabe se ainda existem.
- Hotmart e ClickUp **não** passam pelo n8n. Hotmart vai por Edge Function do Supabase e ClickUp por API direta.

## Padrões que funcionam

- **Disparo por webhook** com três modos: teste (só o número do responsável), simular e lista. Lotes de 100. Cada lote e cada clique gravados em abas de log. ✅
- **Relay** quando uma plataforma não aceita o formato da outra. O Unnichat só lê `contact.phone` e ignora o mapeamento. Um fluxo reescreve o campo. ✅
- **Um webhook por finalidade.** Cada webhook do Unnichat dispara todas as suas automações. ✅
- **Botão:** o fluxo casa o texto **exato** do botão, nunca palavra solta. Uma autoresposta de escritório com "detalhes" recebeu o link do grupo. ✅
- **Credencial** compartilhada entre projetos (trava paga): usar nó HTTP com a credencial do projeto. O nó não embrulha erro: tratar o status. ✅
- Webhooks novos devem nascer com **segredo no cabeçalho** e **dedupe** (telefone + evento). Os mais antigos não têm.

## Armadilhas da API

| Armadilha | Consequência |
|---|---|
| `PUT` exige o corpo inteiro | O que faltar é apagado |
| Sobrescrever `parameters` | Apaga as `credentials` ("Credentials not found" e a API responde sucesso) |
| `DELETE` | Apaga de vez. Exportar antes |
| `executeOnce` | Trunca o input em vez de rodar uma vez |
| `updateNode` | Faz merge: para apagar campo, mandar null |
| Nó Code | Morre em 60 s. Espera longa vai em nó Wait com laço |
| `$env` no Code com task runner externo | Fica vazio. Usar expressão em nó comum |
| `saveDataSuccessExecution: "none"` | Deixou execuções presas em `running`. Usar `EXECUTIONS_DATA_MAX_AGE` |
| Data Table `insert` com `columns.value = {}` | Responde ok mas não grava |
| MCP do n8n | Só vê workflows com `availableInMCP` ligado. Não cria credencial |
| Webhook de plataforma responde "Success" | Não prova que o telefone chegou: 67 leads se perderam |
| 422 de webhook | Pode ser lookup do destino e não o formato: sondar antes de reescrever |

Depois de editar por API: ler o nó de volta e rodar numa **cópia**. Workflow ao vivo só troca depois de testado.

## Planilhas alimentadas pelo n8n

A aba que o workflow regrava a cada hora **não se edita à mão**. Antes de `update_values`, ler a coluna A da linha alvo e confirmar o ID. No log compartilhado usar `append` com âncora no cabeçalho, nunca âncora fixa. Fórmula em pt-BR usa `;`.
