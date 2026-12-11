---
tipo: indice
dominio: mensageria
dono: Marcos Paulo
status: ativo
atualizado: 2026-10-19
---

# Mensageria

Volta para [[Home]].

A frente de mensageria do Marcos Paulo: disparo por API, organização de réguas e números de envio. As automações que a servem (skills, agentes, travas) são montadas em [[automacao/CONTEXT|Automação e IA]]. O Marcos deixou o Comercial em 2026-10-20 ([[arquivo/comercial/README|arquivo]]).

**Estado:** diário, dossiê de referência do WhatsApp (Meta e Unnichat) e, desde 19/10/2026, sete notas de regras e operação trazidas do repositório do João Pedro (`jotacraq/segundo-cerebro-ias`). Essas notas são **rascunho**: vêm da prática de outro operador, com amostra pequena, e ainda não foram conferidas com o playbook da casa em `empresa/` (não clonado neste Mac). Ainda não há agentes próprios.

**Formato das regras:** cada linha traz a regra, a prova (o número ou o incidente) e a origem. ✅ acerto validado, ❌ erro que virou regra, 🔁 reincidente, ⚖️ as fontes se contradizem e falta decidir. Regra nova entra na nota do assunto, com a prova.

Projetos em andamento (plano, copies e peças de cada ação) ficam em [[projetos/CONTEXT|Projetos]]; o ATM do Prof. Marcio está em [[projetos/grupo-participa/prof-marcio/atm-2026-10/README]].

## Contrato desta pasta

| | |
|---|---|
| **Guarda** | O mapa da Mensageria, o diário da frente e o dossiê de referência do WhatsApp (Meta e Unnichat). Regras e processos da casa ficam no `empresa/`, e aqui só há ponteiros |
| **Leia primeiro** | Este arquivo. Depois só o arquivo da tarefa |
| **Não carregue** | A pasta `arquivo/`, nem o `empresa/` inteiro |
| **Quem escreve** | O Marcos Paulo, com o Claude |
| **Para onde vai o produto** | Fluxo, régua, copy e planilha de links vão para o Drive do projeto. Tarefa vai para o ClickUp. O disparo que saiu vai para o log central. Lista de contatos nunca fica aqui |

## Roteamento

| Se a tarefa é | Leia |
|---|---|
| Entender a área da casa | [[empresa/departamentos/marketing/areas/mensageria/CONTEXT]] e o `playbook.md` dela, seções 1 e 4 |
| Registrar e nomear disparos (histórico) | [[mensageria/padrao-registro-disparos]] |
| Disparar por API | [[empresa/departamentos/marketing/areas/mensageria/processos/disparar-por-api]] e o `playbook.md`, seções 5.6 e 7 |
| Disparo pedido pelo Comercial | O `playbook.md` da Mensageria, seção 5.8, e o processo de disparo |
| Montar régua de lançamento | `empresa/.../mensageria/processos/montar-regua-de-lancamento.md` |
| Criar campanha e grupos no SendFlow com segurança (números, criador, avisos) | [[mensageria/criar-grupos-sendflow]] |
| Quais números do SendFlow estão em quais grupos antigos (13/11) | [[mensageria/numeros-nos-grupos-sendflow]] |
| Limite de e-mail do AC (900 mil/ciclo), uso por projeto |  [[mensageria/limite-email-activecampaign]] |
| Automações fixas do AC por evento pago (Hotmart): camadas, mapa, checklist por edição, o que a API faz |  [[mensageria/automacoes-activecampaign-por-evento]] |
| SendFlow: conta em toda campanha, admins em todos os grupos, custo de número | [[mensageria/sendflow-contas-e-admins]] |
| Número de envio e limites | O `playbook.md` da Mensageria, seção 5.6, e a seção `canais` do playbook do CRM |
| Ficha, aprovação e agenda de disparos no CRM | A seção `modulo-disparos` e a `disparo-api` do playbook do CRM (`comercial_playbook_ler`) |
| Regra, preço, limite, termo de uso ou erro da API oficial da Meta; API não oficial; plano e política da Unnichat | [[mensageria/dossie-whatsapp-meta-unnichat]] (conferir a data no cabeçalho e confirmar preço na Meta antes de usar) |
| Criar, aprovar ou reescrever template de WhatsApp (Utility × Marketing) | [[mensageria/template-utility]] |
| Telefone brasileiro, base e limpeza do público | [[mensageria/telefone-e-publico]] |
| Montar e disparar uma campanha (fases, teste, trava, relatório) | [[mensageria/fluxo-de-disparo]] |
| Operar a Infobip (números, rotas, o que a conta alcança) | [[mensageria/infobip-operacao]] |
| Fluxo ou webhook no n8n | [[mensageria/n8n-mensageria]]; escala e fila em [[cerebros_referencias/Luiz_Eduardo_Promovaweb/MAPA_MENTAL#Decisões\|Promovaweb: Decisões]] |
| Classificar respostas de disparo sem gerar texto | [[cerebros_referencias/Jev_TypeSafe/MAPA_MENTAL#Decisões\|Jev: Decisões]] |
| Onboarding de inscrito pelo WhatsApp no n8n (botões, janela de 24h, coleta de dados) | [[mensageria/onboarding-whatsapp-n8n]] |
| Montar a mensageria de um evento novo (tag padrão, AC, Unnichat, planilha) | [[mensageria/setup-de-evento]] |
| Qualidade do número, custo, benchmarks e registro | [[mensageria/saude-do-numero-e-custo]] |
| Incidente, lição ou segurança da mensageria | [[mensageria/licoes-e-incidentes]] |
| Saber o que foi pedido e feito na Mensageria | [[mensageria/diario]] |
| Escrever ou revisar o texto de uma mensagem ou régua | [[mensageria/copy-ladeira-aplicada]] |
| Saber o que Ladeira e Érico recomendam em cada momento da régua | [[mensageria/aplicacao-ladeira-erico]] |

Os caminhos com `...` completam em `empresa/departamentos/marketing/areas/mensageria/`. O `empresa/` é só leitura.

## Fronteira com o Comercial

O Comercial da casa é outra equipe. Quando ele pede um disparo, vale a ficha de 7 itens e as quatro supressões obrigatórias do playbook do Comercial (seção 7) e do processo da Mensageria. Não copie essas regras para cá. As notas antigas do Marcos sobre o Comercial estão em [[arquivo/comercial/README|arquivo]].

## Arquivos desta pasta

| Arquivo | O que tem |
|---|---|
| `CONTEXT.md` | Este mapa |
| [[mensageria/regua-gif-noite-de-evento]] | **Padrão aprovado (08/12):** régua da noite de evento em GIF, um modelo por horário, e-mail na mesma grade |
| [[mensageria/copy-ladeira-aplicada]] | Copy do Ladeira aplicada à mensagem: réguas modelo, esqueletos e checklist. Rascunho |
| [[mensageria/meteorico]] | Meteórico: conceito, caso da Imersão de setembro, régua da live THB de 19/10 e o que levar para o próximo lançamento. Rascunho de 19/10/2026 |
| [[projetos/grupo-participa/prof-marcio/atm-2026-10/planos/atm-marcio-21-10]] | Live de 21/10, 19h30, para todos os ex-alunos do Holding Masters (público único): fases do ATM com motor de Meteórico, regras de copy do João e do Ladeira, e as copies de API, e-mail e grupo. v3, em execução |
| [[mensageria/dossie-whatsapp-meta-unnichat]] | Dossiê de 17/10/2026: API oficial e não oficial, custos no Brasil, regras e termos da Meta, e a Unnichat (planos, política de uso, suporte) |
| [[mensageria/template-utility]] | Utility × Marketing, quem aprova, como encurtar o gargalo, fórmula, custo e processo de submissão. Rascunho de 19/10/2026 |
| [[mensageria/telefone-e-publico]] | As 5 regras de telefone BR, origem da base, limpeza e opt-out. Rascunho de 19/10/2026 |
| [[mensageria/fluxo-de-disparo]] | As 8 fases, teste de ponta a ponta, checklist da trava, sigla do projeto e paradas obrigatórias. Rascunho de 19/10/2026 |
| [[mensageria/infobip-operacao]] | Rotas, números e o que a conta do Marcos Paulo alcança (medido em 19/10/2026). Rascunho |
| [[mensageria/n8n-mensageria]] | Padrões e armadilhas do n8n e o acesso do Marcos Paulo. Rascunho de 19/10/2026 |
| [[mensageria/onboarding-whatsapp-n8n]] | Desenho do onboarding de inscrito todo no n8n: jornada por clique, 5 fluxos, coleta de dados, Infobip ou Meta direta. Rascunho de 21/10/2026 |
| [[mensageria/saude-do-numero-e-custo]] | Qualidade do número, aquecimento, custo, benchmarks e registro. Rascunho de 19/10/2026 |
| [[mensageria/licoes-e-incidentes]] | Incidentes que custaram caro, regras que se repetem, segurança e o que está em aberto. Rascunho de 19/10/2026 |

