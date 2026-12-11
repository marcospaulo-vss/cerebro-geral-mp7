---
tipo: porta
projeto: jrp-07-2026-12
cliente: Alessandro Lima Pires (ALP)
atualizado: 2026-11-13
---

# Jornada da Revolução Patrimonial · dezembro/2026

Voltar: [[projetos/grupo-participa/diamante/alessandro-lima-pires/README|ALP]]. Voz e regras: [[projetos/grupo-participa/diamante/alessandro-lima-pires/persona|persona]]. Respostas dele: [[projetos/grupo-participa/diamante/alessandro-lima-pires/perguntas-seminario|perguntas]]. Bloco de notas: [[projetos/grupo-participa/diamante/alessandro-lima-pires/jrp-07-2026-12/notas|notas]].

**Tag padrão:** `jrp-07-2026-12` (templates: `jrp_07_2026_12`). **Orçamento de API:** R$ 3.000 no evento todo.

## Calendário (tudo às 19h30, horário de Brasília)

| Quando | O quê |
|---|---|
| 17 a 21/11 | Teste |
| 22/11 a 06/12 | Captação (datas a confirmar) |
| 23/11 | Live 1 · Testamento, doação ou seguro de vida: qual deles realmente evita o inventário? |
| 26/11 | Live 2 · Lula reeleito: o que pode mudar no seu patrimônio e na herança dos seus filhos? |
| 30/11 | Live 3 · Como a reforma tributária muda o futuro dos seus filhos? |
| 03/12 | Pré-seminário |
| 07, 08 e 09/12 | Seminário |
| 10/12 | Dia 4 |
| 14/12 | Live tira-dúvidas · fecha o carrinho |
| ? | Lembretes (a definir) |

## Jornada do inscrito

```
Página de captura → AC lista 6 [jrp-07-2026-12] LEADS
   ├─ e-mail de onboarding (evento, temas, botão do grupo)
   └─ webhook → Make → ManyChat (WhatsApp)
         template "Aviso" [Entrar no grupo | Sair]
         → Mensagem 1: inscrição confirmada + agenda + quem é ele
         → Mensagem 2: link do grupo (98% concluída)
         → Mensagem 3: o presente, link do formulário
Grupo (SendFlow) → descrição com o presente + mensagem fixada
```

## Nomes e IDs

| Onde | O quê | Nome / ID |
|---|---|---|
| ActiveCampaign | Lista | `[jrp-07-2026-12] LEADS` · id 6 (criada 13/11) |
| ActiveCampaign | Tag | `[jrp-07-2026-12] LEAD` · id 30 (criada 13/11) |
| ActiveCampaign | Automação | `[jrp-07-2026-12] ONBOARDING` · id 13 · **inativa** (criada 13/11): lista 6 → tag 30 → webhook Make → e-mail |
| ActiveCampaign | E-mail | "Inscrição confirmada: Jornada da Revolução Patrimonial" · campanha 102, mensagem 77 · versão simples com o botão do grupo |
| Make | Cenário | `[jrp-07-2026-12] ONBOARDING · AC → ManyChat (ALP)` · id 5042874, pasta "Diamante - Alessandro Lima Pires (JRP)" · **inativo** (criado 13/11) |
| Make | Webhook (colar na automação do AC) | `https://hook.us1.make.com/gcce7gbnygjmwmhjt08awc7gs0eyg8fs` |
| Make | Trava de reenvio | data store `[jrp-07-2026-12] onboarding enviados` (id 100249), chave = telefone |
| ManyChat | Tag | `[jrp-07-2026-12] lead` · id 101706086 (criada 13/11) |
| ManyChat | Template | `jrp_07_2026_12_insc_u1` (reserva `_u2`) |
| ManyChat | Fluxo | `[jrp-07-2026-12] ONBOARDING API` (a criar no painel; o `flow_ns` dele entra no lugar de `FLOW_NS_PENDENTE` no cenário) |
| Planilha | LEADS 360 (cruzamento lead x grupo x API x e-mail) | `1sueGzUVii_-Z_IB6d_eJhqGAjYOUWenXvLP4kyG0nog`, robô `pecas/fonte/consolida.py` |
| Planilha | Leads da página (Luis, só leitura) | `1A54PN3_uyKF0oiu7ykxfoJEx04lFH90FeuQZCFvnXXo`, abas Dashboard, Geral, MQL |
| SendFlow | Campanha | `[JRP] Dezembro` · grupos "Jornada da Revolução Patrimonial #n" · limite 350 · só admins falam · modo seguro |
| SendFlow | Link | `https://sndflw.com/i/jornadarevolucao` (criado 13/11, testado: abre o convite do grupo) |

Contas do SendFlow na campanha: DISPARO 2 (final 8317, Business), DISPARO 3 (final 2229) e Disparo 1 (final 4141), as três conectadas em 13/11.

## Pendências de informação

- Link da página de captura. (Isca e formulário recebidos em 16/11: [[projetos/grupo-participa/diamante/alessandro-lima-pires/jrp-07-2026-12/formulario]].)
- Foto do grupo e identidade visual.
- Plataforma da transmissão.
- Datas exatas da captação e dos lembretes.

## Cenário do Make, passo a passo

1. Webhook recebe o POST da automação do AC (`contact[phone]`, `contact[first_name]`, `contact[email]`).
2. Normaliza o telefone (+55…). Sem telefone válido, para.
3. Confere no data store se esse telefone já recebeu. Se já, para (nunca manda duas vezes).
4. Cria o contato no ManyChat (WhatsApp). Se já existe, acha pelo telefone.
5. Põe a tag `[jrp-07-2026-12] lead`, dispara o fluxo de onboarding e marca o telefone como enviado.

Modelo: cenário "ATM SET26 - LEAD (CORRIGIDO - MODELO)" do Arthur. As chamadas ao ManyChat vão por HTTP com a chave do ALP no cabeçalho (não há conexão ManyChat do ALP no Make).
