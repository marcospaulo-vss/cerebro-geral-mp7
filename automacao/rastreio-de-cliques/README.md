---
tipo: projeto-automacao
status: mapa (nada construído ainda)
atualizado: 2026-10-28
---

# Rastreio de cliques e engajamento por pessoa

Voltar: [[automacao/CONTEXT]]

Objetivo: saber, em cada envio de API (Infobip), e-mail (ActiveCampaign) e grupo (SendFlow), **quem clicou, quem não clicou e quem engaja**. Também pontuar cada lead (frio, morno, quente, esfriando, só API) e mostrar tudo na planilha do evento sem gastar token, com n8n + Switchy + Google Sheets.

Fontes cruzadas (mapas completos em `anexos/`):

| Fonte | O que deu | Anexo |
|---|---|---|
| Promova Web #F001–F160 | Infra do n8n para pico (fila, réplicas de webhook, fuso, limpeza), normalização, faixas | `anexos/promova-web-1-f001-f160.md` |
| Promova Web #F161–F320 | Redirect rastreado (#F201/#F202), ID na rota, Redis/RabbitMQ, limites do Sheets (#F302), tratamento de erro | `anexos/promova-web-2-f161-f320.md` |
| Promova Web #F321–F460 | Pontuação do Mautic (#F424), faixas por data (#F416), webinar = live (#F433/#F434), régua de quem não clicou, risco do Respond to Webhook (#F336) | `anexos/promova-web-3-f321-f460.md` |
| Matheus do Excel (196 aulas) | Modelagem base → cálculo → painel, fórmulas de funil, score, "não clicou", comparativo, painel | `anexos/matheus-do-excel.md` |
| Switchy (API testada em 28/10) | Leitura: links, cliques totais, domínios, pastas, pixels. Criação: REST `/v1/links/create`. Só total por link, sem quem clicou | memória `switchy-acesso` |
| n8n (o que já existe) | PAINEL API, PAINEL E-MAIL e PAINEL GRUPO do ATM 2 da Elaine: Data Table + webhook CSV + IMPORTDATA | n8n.grupoparticipa.app.br |

## 1. O que dá para saber por canal

| Canal | Quem clicou (por pessoa)? | Como | Situação |
|---|---|---|---|
| **E-mail (AC)** | **Sim, já hoje** | O AC registra o clique de cada contato. Webhook "click" do AC → n8n grava `clique` com o e-mail. Não precisa trocar o link | Pronto para ligar |
| **API (Infobip)** | **Sim, com link por pessoa** | O botão de URL do template tem sufixo dinâmico (o `envia.py` já manda `url_var`). Cada pessoa recebe `…/r/<código>`; o n8n redireciona e grava. Quick reply e resposta já chegam por webhook | Precisa de template com o domínio do redirect na base da URL (aprovação Meta, Utilidade) |
| **Grupo (SendFlow)** | **Não pelo link**: a mensagem é igual para todos | Total de cliques por link do Switchy (por grupo ou campanha) e foto por hora. Por pessoa, só pela pontuação de lead do próprio SendFlow (a conferir) ou com número da Evolution nos grupos captando entrada, saída e mensagens (#F402/#F403) | Agregado já; individual a investigar |

Os links do Switchy continuam valendo para o **total por canal e por peça** (ex.: `live-cons-2710-api` 636, `-grupo` 574, `-email` 138). Eles são o controle: o total do Switchy tem que bater com a soma dos cliques por pessoa.

## 2. Arquitetura

```
 E-mail AC ──(webhook click)───────────────┐
 API Infobip ─ botão …/r/<código> ─► n8n REDIRECT ─► 302 para o destino (na hora)
                 └─ webhook entrega/lido/resposta ──┤
 Grupo ─ link Switchy por grupo/peça ─► Switchy ──(n8n lê de hora em hora)
                                                   ▼
                     n8n Data Tables: pessoas · links · eventos · regras_pontos
                                                   ▼
               n8n PONTUAÇÃO (agendado): score, faixa, pico, tags no AC
                                                   ▼
            webhook CSV ─► planilha do evento (=IMPORTDATA): ENVIOS · PESSOAS · PAINEL
```

### Tabelas no n8n (Data Tables)
- `pessoas`: id curto, e-mail, telefone (55…), id AC, tag do evento, score atual, score pico, faixa, último clique, último canal, canais em que interage.
- `links`: código ou slug, destino, canal, peça, disparo (`bulkId` / campanha AC), janela.
- `eventos`: uma linha por acontecimento (envio, entrega, lido, clique, resposta, entrou/saiu do grupo), com pessoa, canal, link, disparo, ordem do toque, horário e navegador. A base cresce para baixo (Matheus #F181).
- `regras_pontos`: todas as regras num lugar só (Mautic #F424).

### Fluxos
1. **REDIRECT**: Webhook → descarta robô e equipe → **Respond 302 primeiro** → grava o evento depois. Fica num serviço de webhook separado, sem salvar as execuções bem-sucedidas (#F336, #F343, #F202).
2. **EVENTOS**: recebe clique do AC, entrega, lido e resposta da Infobip, e eventos de grupo; grava em `eventos` com a mesma chave de pessoa.
3. **SWITCHY**: de hora em hora, lê os cliques dos links do evento e guarda uma foto por hora (dá a curva de cliques depois de cada envio).
4. **PONTUAÇÃO**: recalcula tudo pelas regras (nunca grava rótulo fixo, #F416), atualiza faixa e pico, põe e tira as tags `quente`, `morno` e `frio` no AC.
5. **CSV**: devolve os resumos (por envio e por pessoa) para o IMPORTDATA. Lê uma tabela de resumo, nunca recalcula a base inteira (#F409/#F410).
6. **RÉGUA DE QUEM NÃO CLICOU** (fase 3): antes de cada toque, tira quem já clicou e manda outra copy e outro canal para quem não clicou na janela (#F427/#F429/#F432).

## 3. Pontuação (proposta inicial, calibrar com os dados do evento)

Base no Mautic (#F424): −1 por toque recebido e pontos por interação, então quem não interage esfria sozinho. Os pesos são proposta minha; as aulas não dão cortes de frio, morno e quente.

| Ação | Pontos |
|---|---|
| Recebeu um toque (qualquer canal) | −1 |
| Clicou no e-mail | +3 |
| Clicou na API | +3 |
| Respondeu ou apertou quick reply na API | +5 |
| Clicou no link da sala durante a live (conta 1 vez) | +10 |
| Clicou no replay | +3 |
| Clicou em 2 ou mais envios em 24 h | +5 |

| Faixa | Regra |
|---|---|
| 🔥 Quente | score ≥ 30 **ou** clique nos últimos 7 dias |
| 🟡 Morno | score de 10 a 29 |
| 🧊 Frio | score < 10 **ou** sem clique há mais de 30 dias |
| 📉 Esfriando | já foi quente (pico ≥ 30) e hoje está frio: é o público da reativação |
| Perfil de canal | só API, só e-mail, multicanal, nunca interagiu |

Cuidados: abertura de e-mail quase não vale, porque o Gmail e o app de e-mail da Apple abrem sozinhos (#F405/#F410); o sinal é o clique. Contar dias diferentes com clique, não cliques brutos (#F416). Esperar uma janela antes de marcar "não clicou" (#F082). Descadastro, spam e bounce saem de tudo.

## 4. Planilha do evento (modelo Matheus do Excel)

| Aba | Conteúdo | Origem |
|---|---|---|
| `raw_*` (ocultas) | CSVs do n8n via IMPORTDATA | n8n |
| `CONFIG` | Custo por canal (API R$ 0,05; PB R$ 0,07), pesos, faixas, teto, meta de CTR (intervalos nomeados) | #F087, #F125 |
| `ENVIOS` | Uma linha por envio: canal, peça, enviados, entregues, pessoas que clicaram, CTR, custo, custo por clique, ranking | #F120, #F124, #F111 |
| `PESSOAS` | Score, faixa, cliques por canal, interage por API, último clique | #F114, #F123 |
| `NÃO CLICOU` | Escolhe o envio na lista suspensa e vê quem recebeu e não clicou (FILTRO + CONT.SE = 0) | #F117, #F153 |
| `COMPARATIVO` | API × e-mail × grupo: CTR (soma ÷ soma, nunca média de CTRs), custo, custo por clique, participação | #F118, #F086 |
| `PAINEL` | KPIs, funil enviados → entregues → cliques, semáforo, mapa de calor por hora, quente/morno/frio | #F181, #F182 |

Para não pesar: o n8n já entrega os totais por pessoa e por envio, e a planilha só soma e mostra. Fórmula escrita por Apps Script vai em inglês (`setFormula`); testar numa célula antes. As fórmulas prontas estão em `anexos/matheus-do-excel.md`, seção 4.

## 5. Riscos e travas

- **Respond to Webhook segura a conexão** até o fluxo acabar: o redirect responde primeiro e grava depois, ou o servidor trava no pico (#F336, #F191).
- **Robôs e prévia de link** do WhatsApp e scanners de e-mail geram clique falso no segundo do envio: descartar pelo navegador e por clique que chega em menos de alguns segundos após o envio (#F409, #F201).
- **LGPD**: na URL só vai o código curto, nunca telefone ou e-mail (#F215). A planilha recebe contagens no painel; lista nominal só na aba de trabalho, nunca no repositório. O CSV do IMPORTDATA leva token na URL.
- **Redirect 302**, nunca 301: o navegador guarda o 301 e os próximos cliques não chegam (#F205).
- **Domínio**: subdomínio neutro para o redirect (sem "n8n" no nome, #F134), fora de listas de bloqueio (#F438).
- **Pico**: n8n em modo fila com réplicas de webhook, fuso de São Paulo, limpeza de execuções, nada de atualizar o n8n na semana da live (#F135, #F137, #F141). Confirmar com a TI.
- **Limite do Sheets**: 60 gravações por minuto por usuário (#F302). O clique nunca é gravado direto na planilha.

## 6. Fases

| Fase | Entrega | Depende de |
|---|---|---|
| 1 | Cliques do Switchy por envio e canal no PAINEL (agregado), com foto por hora; clique do e-mail **por pessoa** pelo webhook do AC | Credencial `Switchy` (Header Auth `Api-Authorization`) no n8n; escolher a planilha do evento |
| 2 | Link por pessoa na API (redirect no n8n), entrega/lido/resposta por pessoa | Subdomínio para o redirect (TI) e template novo com botão de URL dinâmico aprovado como Utilidade |
| 3 | Pontuação, faixas, tags no AC, abas PESSOAS / NÃO CLICOU / COMPARATIVO, régua de quem não clicou | Fases 1 e 2 rodando num evento |
| 4 | Engajamento por pessoa nos grupos | Conferir a pontuação de lead do SendFlow ou decidir sobre a Evolution nos grupos |

## 7. A conferir antes de construir

- Se o Switchy repassa parâmetros da URL curta para o destino (permitiria `link-curto?p=<código>` sem domínio novo).
- Se a Infobip tem rastreio de clique próprio para WhatsApp (encurtador com relatório por mensagem); se tiver, a fase 2 pode dispensar o redirect.
- O que a pontuação de lead do SendFlow mede (mensagens, entrada e saída de grupo).
- Configuração do n8n do Grupo: modo fila, réplicas de webhook, fuso, limpeza, versão.
