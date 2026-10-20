---
tipo: indice
dominio: comercial
dono: Marcos Paulo
status: ativo
atualizado: 2026-10-16
---

# Comercial

Volta para [[Home]].

A frente de vendas do Marcos Paulo no Grupo Participa. Ele é vendedor e dono da Prospecção. O trabalho acontece no CRM Participa, com o Slack dele e a Clint só para o que já estava aberto lá.

## Contrato desta pasta

| | |
|---|---|
| **Guarda** | O mapa do Comercial: regras comuns dos agentes, o mapa dos agentes, o diário da frente e as decisões |
| **Leia primeiro** | Este arquivo. Depois só o arquivo da tarefa, pela tabela abaixo |
| **Não carregue** | A pasta `mensageria/`, nem o `empresa/` inteiro |
| **Quem escreve** | O Marcos Paulo, com o Claude |
| **Para onde vai o produto** | Dado de lead nunca fica aqui: nome, telefone, e-mail e conversa ficam no CRM. Aqui só entram regras, decisões, contagens e aprendizados |

## Roteamento

| Se a tarefa é | Leia | Pule |
|---|---|---|
| Atender, buscar histórico ou preparar reunião | [[arquivo/comercial/agentes]] e [[arquivo/comercial/regras-comuns]] | O diário |
| Saber o que foi pedido e feito no Comercial | [[arquivo/comercial/diario]] | O resto |
| Saber o que um agente pode e não pode fazer | [[arquivo/comercial/agentes]] | O diário |
| Lembrar o que já foi descoberto no Comercial | [[arquivo/comercial/aprendizados]] | O diário |
| Regra de marca, dono do lead, WhatsApp, LGPD | [[arquivo/comercial/regras-comuns]] | O resto |
| Como o Comercial da casa funciona (playbook oficial) | [[empresa/departamentos/comercial/CONTEXT]], só leitura | Os outros departamentos |

## Fontes, em ordem

1. **O CRM Participa** (MCP `comercial`): lead novo nasce nele.
2. **O playbook do CRM** (`comercial_playbook_buscar`), citando a seção.
3. **O `empresa/`**, só como apoio. O playbook de lá (versão 1) ainda trata a Clint como CRM.

## Fronteira com a Mensageria

Disparo por API, régua e número de envio são da frente [[mensageria/CONTEXT]]. O Comercial usa o disparo pela ficha da Mensageria. Aqui só ficam ponteiros, sem cópia.

## Arquivos desta pasta

| Arquivo | O que tem |
|---|---|
| [[arquivo/comercial/regras-comuns]] | As regras que todo agente do Comercial segue |
| [[arquivo/comercial/agentes]] | Os três agentes: nome, arquivo, ferramentas e como abrir |
| [[arquivo/comercial/aprendizados]] | O que já foi descoberto, em frases curtas, com link para o registro de origem |
| [[arquivo/comercial/diario]] | O registro do que foi pedido e feito no Comercial. É o mesmo texto da nota "Comercial" do canvas |
