---
tipo: indice
dominio: mensageria
dono: Marcos Paulo
status: ativo
atualizado: 2026-10-17
---

# Mensageria

Volta para [[Home]].

A frente de mensageria do Marcos Paulo: disparo por API, organização de réguas e números de envio. Ela é ligada ao [[comercial/CONTEXT|Comercial]], mas fica separada: cada uma se lê sem a outra.

**Estado:** esqueleto com o diário e o dossiê de referência do WhatsApp (Meta e Unnichat). Ainda não há agentes nem regras próprias.

## Contrato desta pasta

| | |
|---|---|
| **Guarda** | O mapa da Mensageria, o diário da frente e o dossiê de referência do WhatsApp (Meta e Unnichat). Regras e processos da casa ficam no `empresa/`, e aqui só há ponteiros |
| **Leia primeiro** | Este arquivo. Depois só o arquivo da tarefa |
| **Não carregue** | A pasta `comercial/`, nem o `empresa/` inteiro |
| **Quem escreve** | O Marcos Paulo, com o Claude |
| **Para onde vai o produto** | Fluxo, régua, copy e planilha de links vão para o Drive do projeto. Tarefa vai para o ClickUp. O disparo que saiu vai para o log central. Lista de contatos nunca fica aqui |

## Roteamento

| Se a tarefa é | Leia |
|---|---|
| Entender a área da casa | [[empresa/departamentos/marketing/areas/mensageria/CONTEXT]] e o `playbook.md` dela, seções 1 e 4 |
| Disparar por API | [[empresa/departamentos/marketing/areas/mensageria/processos/disparar-por-api]] e o `playbook.md`, seções 5.6 e 7 |
| Disparo pedido pelo Comercial | O `playbook.md` da Mensageria, seção 5.8, e o processo de disparo |
| Montar régua de lançamento | `empresa/.../mensageria/processos/montar-regua-de-lancamento.md` |
| Número de envio e limites | O `playbook.md` da Mensageria, seção 5.6, e a seção `canais` do playbook do CRM |
| Ficha, aprovação e agenda de disparos no CRM | A seção `modulo-disparos` e a `disparo-api` do playbook do CRM (`comercial_playbook_ler`) |
| Regra, preço, limite, termo de uso ou erro da API oficial da Meta; API não oficial; plano e política da Unnichat | [[mensageria/dossie-whatsapp-meta-unnichat]] (conferir a data no cabeçalho e confirmar preço na Meta antes de usar) |
| Saber o que foi pedido e feito na Mensageria | [[mensageria/diario]] |
| Escrever ou revisar o texto de uma mensagem ou régua | [[mensageria/copy-ladeira-aplicada]] |

Os caminhos com `...` completam em `empresa/departamentos/marketing/areas/mensageria/`. O `empresa/` é só leitura.

## Fronteira com o Comercial

O disparo do [[comercial/CONTEXT|Comercial]] usa uma ficha de 7 itens e quatro supressões obrigatórias, que moram no playbook do Comercial (seção 7) e no processo da Mensageria. Não copie essas regras para cá.

## Arquivos desta pasta

| Arquivo | O que tem |
|---|---|
| `CONTEXT.md` | Este mapa |
| [[mensageria/copy-ladeira-aplicada]] | Copy do Ladeira aplicada à mensagem: réguas modelo, esqueletos e checklist. Rascunho |
| [[mensageria/meteorico]] | Meteórico: conceito, caso da Imersão de setembro, régua da live THB de 19/10 e o que levar para o próximo lançamento. Rascunho de 19/10/2026 |
| [[mensageria/dossie-whatsapp-meta-unnichat]] | Dossiê de 17/10/2026: API oficial e não oficial, custos no Brasil, regras e termos da Meta, e a Unnichat (planos, política de uso, suporte) |

