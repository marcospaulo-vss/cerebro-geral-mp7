---
tipo: plano
atualizado: 2026-10-23
---

# Inscrição em um toque (WhatsApp, Infobip 2976)

Voltar: [[projetos/grupo-participa/elaine/atm-27-2026-10/README|ATM 2 Elaine]] · [[projetos/grupo-participa/elaine/atm-27-2026-10/planos/estrategia-23-a-27|estratégia 23 a 27]]

**Status: MONTADO, NÃO EXECUTADO.** Nada foi submetido à Meta nem alterado no n8n. Espera o ok do Marcos Paulo.

## Por que

Hoje o caminho é: mensagem → "Ver detalhes" → página `/ak1` → formulário → confirmação. Em 23/10, cada disparo de ~3.100 trouxe 5 a 8 inscritos (~0,2%). O lead da L2/L3 já está no WhatsApp com a gente: o botão pode **ser** a inscrição.

## Como fica

1. O lead recebe o template com dois botões de resposta rápida: **Quero participar** e **Sair**.
2. Tocou em "Quero participar": o n8n (fluxo de onboarding que já existe no 2976) responde na hora com a Mensagem 1 (agenda) e a Mensagem 2 (arte + link do grupo), que já estão prontas e aprovadas.
3. No mesmo clique, o n8n registra a inscrição:
   - busca o perfil na Infobip People pelo telefone (nome e e-mail da L2/L3);
   - cria ou atualiza o contato no AC com e-mail e telefone, na **lista 640** (inscritos) e com a tag `[sem-atm-27-2026-10] INSCRITO 1 TOQUE`;
   - grava o telefone na Data Table `sem_atm_27_onboarding_enviados`, para a automação 630 não mandar o onboarding de novo;
   - sem e-mail no perfil: grava o telefone numa Data Table `sem_atm_27_inscritos_whatsapp`, que o `lista.py` também passa a tirar dos disparos de não inscritos.
4. Daí em diante a pessoa é inscrita para tudo: sai dos disparos de não inscrito e entra na régua do dia 27 (sala).

## Template (para aprovar)

| Campo | Conteúdo |
|---|---|
| Nome | `sem_atm_27_2026_10_i1_u1` |
| Categoria | UTILITY (pedido) |
| Cabeçalho | imagem `sem_atm_27_grupo.jpg` (já aprovada no onboarding) |
| Botões | resposta rápida `Quero participar` (payload `QUERO_PARTICIPAR`) · resposta rápida `Sair` (payload `SAIR`) |
| Rodapé | Para não receber mais, toque em Sair. |

Corpo:

> Aqui é a Dra. Elaine Montenegro, do Seminário de Estruturação Patrimonial da Família.
>
> Na terça-feira, 27/10, às 19h30 (horário de Brasília), eu faço uma reunião fechada pelo Zoom com os Guardiões do Legado. A participação é gratuita.
>
> Para confirmar a sua presença, toque em *Quero participar* aqui embaixo. Eu te envio a agenda e o acesso por aqui mesmo.

Risco: a Meta pode classificar como Marketing (R$ 0,49 em vez de R$ 0,05). Se voltar Marketing, não usar; plano B é o mesmo corpo com o botão "Confirmar presença".

## Mudança no n8n (fluxo `[sem-atm-27-2026-10] ONBOARDING API · Infobip 2976`)

- No nó "Qual botão?", a saída **grupo** passa a aceitar também `payload === "QUERO_PARTICIPAR"` ou o texto "quero participar".
- Ramo novo depois do clique: Infobip People (busca por telefone) → AC `contact/sync` + `contactLists` (lista 640) + tag → Data Table `onboarding_enviados` (mesmo hash do fluxo `INSCRITO → TEMPLATE`).
- Teste no 1203 antes de qualquer envio: tocar no botão, conferir as duas mensagens, o contato na lista 640 e que a automação 630 não manda o onboarding em duplicidade.

## Onde usar e quanto custa

| Opção | O quê | Custo |
|---|---|---|
| A (recomendada) | Trocar o template do **R3 (sáb 10h)** pelo `i1_u1` se a Meta aprovar Utilidade até 9h30. Mesmo público (~3.050) | igual ao R3: ~R$ 152 |
| B | Manter o R3 e mandar o `i1_u1` num toque extra no sábado à tarde | + ~R$ 152 |

As respostas do n8n (agenda + grupo) vão dentro da janela de 24 h aberta pelo clique: sem custo de template.

## Ordem para executar (depois do ok)

1. Submeter o `i1_u1` no 2976 (Utilidade).
2. Ajustar o fluxo no n8n e testar no 1203.
3. Trocar o template no agendamento do R3 (ou agendar o toque extra).
