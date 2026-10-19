---
tipo: processo
dominio: mensageria
dono: Marcos Paulo
status: rascunho
atualizado: 2026-10-19
---

# Fluxo de disparo: fases, trava e relatório

Volta para [[mensageria/CONTEXT]]. Complementa, e não substitui, o processo da casa em `empresa/.../mensageria/processos/disparar-por-api` (não conferido neste Mac).

**Origem:** skill `protocolo-mensageria` e Livro de Mensageria do repositório `jotacraq/segundo-cerebro-ias` (lidos em 19/10/2026). O time do João Pedro divide o trabalho em agentes de IA com um papel por fase. Aqui o papel fica descrito e o dono é o Marcos Paulo com o Claude.

## As 8 fases (cada uma tem uma saída verificável)

| Fase | O que sai |
|---|---|
| 0 · Situar | Briefing de 1 tela: objetivo, evento, data e hora, o que **não** pode aparecer, público, canais, prazo |
| 1 · Público | Listas por canal com a conta: base menos cada exclusão (com número) igual ao final. Ver [[mensageria/telefone-e-publico]] |
| 2 · Roteiro | 1 linha por disparo (dia, hora, canal, **ângulo próprio**, categoria, o que o botão faz). Nenhum ângulo repetido |
| 3 · Copy e arte | Um documento por canal, por dia e hora. **Uma arte única por disparo** (conferir por hash). Ler a imagem final |
| 4 · Montagem | Templates submetidos em várias versões até aprovar Utility ([[mensageria/template-utility]]). Fluxos de botão, lotes e agendamento prontos |
| 5 · Teste | No número do responsável, pelo **mesmo caminho** do disparo real, com o **mesmo agendamento**. Depois o destino de ponta a ponta |
| 6 · Trava | Veredito LIBERADO ou BARRADO no checklist abaixo. Volume só sai LIBERADO |
| 7 · Disparo e fechamento | Envio, conferência da entrega pelo relatório da API, registro no log com custo real ou "(estimado)", métricas em D+1 e lições |

Campanha pequena (1 disparo, 1 canal, público já tratado) pode ser feita de uma vez, mas **teste e trava nunca se pulam**.

## Teste de ponta a ponta do destino

Regra de 18/10/2026, depois de um formulário quebrado por 2 dias (58 leads perdidos): abrir cada link, enviar cada formulário com dado de teste e conferir a linha no banco ou na planilha, seguir o redirecionamento até o grupo e ver a entrada registrada. **Refazer no dia do disparo.** Teste de outro dia não vale. Apagar o dado de teste depois.

## Checklist da trava (um item falho barra)

0. Template, identificador de lote e nome da campanha com a **sigla do projeto**.
1. Template aprovado **e** categoria final Utility (ou ordem explícita para Marketing neste disparo).
2. Teste no número do responsável pelo mesmo caminho e **com o mesmo agendamento**, com botões conferidos.
3. Contador do público bate com a lista da fase 1.
4. Lista sem quem clicou Sair, sem blocklist e sem quem já entrou no grupo.
5. Arte única, imagem final e copy sem a campanha interna.
6. **Horário de envio provado.** A API da Infobip já ignorou o horário agendado: 383 mensagens saíram 28 minutos antes (16/10). Provar o agendamento com 1 destinatário real, uns 10 minutos à frente, e conferir que ficou pendente. O time do João confirmou em 19/10 que `/whatsapp/1/message/template` **ignora o `sendAt`**, ou seja, não agenda. O agendamento é feito pelo n8n ou por script. Envio em lotes de 100, com `bulkId` para medir depois.
7. Linha planejada no registro **antes** do envio.
8. Destino testado de ponta a ponta no dia.

## Sigla do projeto em tudo

Sem sigla, o disparo cai em "sem projeto" e o consumo do projeto fica errado.

| Peça | Padrão |
|---|---|
| Template | `sigla_disparo_versao`, minúsculas |
| Lote por API | `SIGLA--disparo--lote` |
| Campanha de e-mail, broadcast, SendFlow | `[SIGLA] descrição` |

No repositório deles, um hook barra a chamada sem sigla. Aqui isso **ainda não existe**: a regra vale por disciplina.

## Modo simular e modo teste

Todo fluxo de disparo por webhook deve ter **modo teste** (só o número do responsável), **modo simular** (faz a busca e a limpeza com dado real e para antes de enviar, mostrando "receberiam: N") e **modo lista**, em lotes de 100, com cada lote e cada clique gravados na planilha. Rodar o simular antes de todo disparo de volume.

## Travas de segurança do envio

Template na categoria esperada; número conectado com qualidade acima do mínimo; uso do limite de 24 h abaixo de 95%; saldo suficiente; **disjuntor:** se mais de 35% falharam nas últimas 3 horas, o envio para. Durante o envio, vigiar entregue, bloqueio e qualidade. Bloqueio subindo, parar.

## Parada obrigatória: pedir o ok antes

- Disparo em volume por API ou em grupos.
- Marketing (só com ordem para aquele disparo).
- Gastar crédito pago além do previsto.
- Token ou senha novos, ou mexer em credencial.
- Ação irreversível com escopo ambíguo (cancelar, apagar campanha ou grupo): repetir nome, horário e canal em uma linha antes.
- Se o responsável disser "para", pausar pela ação-pai na hora e dizer exatamente o que já saiu.

## Relatório de fechamento

Feito · Não feito · Verificado (aceitos, entregues, lidos, cliques, Sair, blocklist, custo reais) · Não verificado · Risco · Decisão minha · Lições. Quando a plataforma não dá a métrica, registrar `n/d`, nunca zero.

Registro e custo: ver [[mensageria/saude-do-numero-e-custo]].
