---
tipo: sistema
atualizado: 2026-12-18
status: Avisos no Slack NO AR desde 18/12; agendador, nova tentativa e saldo construídos e DESLIGADOS (ligar só depois do teste com 1203 e Arthur)
---

# Mensageria 2027 · automações da área 8 (Execução)

Pedido do Marcos Paulo em 18/12/2026 ("por que você já não cria isso?"). Regras em [[mensageria/areas/08-execucao]]. Tudo no n8n da casa (n8n.grupoparticipa.app.br), projeto pessoal do Marcos, fluxos novos e separados: nenhum fluxo existente (vigia, casar, roteador do 7946, painel do HT34, Tela) foi tocado.

## Fluxos

| Fluxo | ID | Gatilho | O que faz |
|---|---|---|---|
| [mensageria 2027] Agendador de API | `n4icZeH1TEEuK7yp` | a cada 1 min | Pega a próxima linha `AGENDADO` de `msg_agenda_api` cujo `envio_em` já chegou, marca `ENVIANDO`, lê a lista na planilha, aplica as travas, envia em lotes e grava o resultado |
| [mensageria 2027] Nova tentativa única | `NeGWiGnsHO3HVt1h` | a cada 10 min | Para envios `ENVIADO` há mais de 30 min (e menos de 40 h) sem `retentativa`, lê o log da Infobip de cada lote e reenvia **uma vez** só para quem falhou por erro técnico; grava `FEITA: n de m` ou `NADA A REENVIAR` |
| [mensageria 2027] Saldo da Infobip | `9Xphl4cBEaE2tLc6` | a cada 30 min | Lê `GET /account/1/balance`; abaixo de R$ 3.000 grava alerta em `msg_alertas` (no máximo 1 a cada 6 h). Testado em 18/12: saldo R$ 7.994,35, sem alerta |

## Data Tables (projeto do Marcos)

| Tabela | ID | Para quê |
|---|---|---|
| `msg_agenda_api` | `dcIr0texCKAmTPL7` | uma linha por envio de API agendado |
| `msg_descadastro` | `3lsra9ta7PaOw4wy` | lista única de quem pediu SAIR (todas as casas): telefone, email, casa_origem, data, origem |
| `msg_enviados` | `U5EzpIea69bqQbFa` | quem já recebeu cada peça (chave `tag|template|telefone`): ninguém recebe a mesma peça duas vezes |
| `msg_janela24h` | `mBngckSECxdNns0w` | último contato de cada número (para a janela de 24 h); ainda não alimentada |
| `msg_alertas` | `T20GebK6P8jaYneP` | alertas para o #mensageria-vigia (tipo, texto, marcar_marcos, enviado, quando) |

### Como agendar um envio (linha em `msg_agenda_api`)

| Coluna | Exemplo | Observação |
|---|---|---|
| codigo | `ht35-api-07` | vira o bulkId (`ht35-api-07-l1`, `-l2`…; reenvio `-r1`) |
| casa | `marcio` / `elaine` / `diamante` | |
| projeto, tag | `holding-total-2027-01`, `ht35` | |
| template, idioma | `ht35_cpl1_u1`, `pt_BR` | só template aprovado em Utilidade (Marketing só com ordem do Marcos) |
| remetente | número completo do remetente da casa | |
| lista_ref | `<id da planilha>|<Aba!A2:A>` | 1ª coluna = telefone; lida pela Ponte (`op: ler`) |
| envio_em | `2027-01-08T19:27:00-03:00` | minuto múltiplo de 3 ou 7 |
| status | `AGENDADO` | o fluxo muda para ENVIANDO → ENVIADO ou PARADO |
| lote_tamanho | `1000` | |
| header_url, placeholders_json, botoes_json | URL da imagem; `["Maria"]`; JSON de botões da Infobip | opcionais |
| criado_por | quem agendou | métrica de dono |

## Travas do agendador (na ordem)

1. Telefone normalizado (DDI 55) e duplicados da lista removidos.
2. Tira quem está em `msg_descadastro`.
3. Tira quem já recebeu a mesma tag + template (`msg_enviados`).
4. Janela de 24 h: **por ora só conta** (`sessao_24h`); esses números ainda recebem o template. Falta o texto de sessão e alimentar `msg_janela24h`.
5. Lotes de 1.000 em sequência (2 s entre lotes). Se o **1º lote** voltar sem aceite ou com mais de 20% `REJECTED`, para e marca `PARADO` com o motivo; quem já recebeu no 1º lote entra em `msg_enviados`.
6. Lista vazia depois das travas: `PARADO` com o número de removidos.

Erros que **não** recebem nova tentativa (regra da Meta, não técnica): ecossistema/frequência (131049), número sem WhatsApp (131026), janela (131047), template ou parâmetro inválido, bloqueio, opt-out. Lista no nó "Falhas técnicas". O log da Infobip devolve até ~1.000 por consulta; com lote de 1.000 alguns podem ficar de fora da nova tentativa.

## Como ligar

1. Testar: uma linha com a lista só com o 1203 e o Arthur, `envio_em` no passado, e executar o agendador à mão no n8n; conferir a linha, `msg_enviados` e o celular. Depois a nova tentativa.
2. Ativar os três fluxos no n8n (publicar).
3. Só então tirar o agendamento de API do Mac (launchd) para os eventos novos.

## Avisos no Slack

Fluxo `[mensageria 2027] Avisos no Slack` (`STlp6b4dveqhBNee`), **ativo desde 18/12/2026**, a cada 5 min. Só lê e posta: não envia nada para lead e não grava nas planilhas. Posta no Slack próprio do Marcos (#mensageria-vigia, `C0CTVPYK5QD`) pela credencial "Slack · Vigia da Mensageria", sempre marcando `<@U0CU2UTK42V>`.

**Leitura (uma rodada serve aos três níveis):** pela credencial "Ponte planilhas", 1 leitura por aba por rodada: HT34 API, GRUPO, E-MAIL e VIGIA (situação dos números do SendFlow) e SEM-07 GRUPO, ou seja 5 leituras a cada 5 min. Também lê `msg_alertas` com `enviado=false`. A lista de projetos fica no nó "Pedidos de leitura" (cópia de `automacao/vigia-envios/projetos.json`): projeto novo entra lá. O fluxo usa o que o vigia já gravou nas planilhas (STATUS, ENVIADOS, CUSTO (R$), ID NA FERRAMENTA, VIGIA), então não consulta SendFlow, Infobip nem AC.

| Nível | Quando posta | O que entra |
|---|---|---|
| 🔴 Alerta | na rodada em que aparece | linha que virou NÃO ENVIADO ou ENVIADO EM PARTE (últimos 3 dias); linha AGENDADO/PROGRAMADO mais de 15 min depois da hora (até 24 h) e sem `ID NA FERRAMENTA`; template MARKETING (coluna VIGIA diz "template MARKETING"); número do SendFlow que mudou de CONECTADO para desconectado/banido (e quando volta); erro de leitura da Ponte (no máximo 1 a cada 2 h); linhas de `msg_alertas` (depois de postar, marca `enviado=true`). Tudo numa mensagem só por rodada, até 10 linhas |
| 🟢 Resumo | uma vez por meia hora, só se houve linha nova em ENVIADO | por projeto: quantos envios, por canal, pessoas (ENVIADOS), custo (CUSTO (R$)) e, se a aba tiver coluna AUTOR/RESPONSÁVEL/ENVIADO POR, quem enviou. A linha entra no resumo 10 min depois de virar ENVIADO, para dar tempo de o vigia gravar os números |
| 📊 Fechamento | primeira rodada depois das 21h (Brasília) | por projeto: envios do dia por canal, pessoas, custo do dia, agendados que não saíram, não enviados, ainda agendados; total e alertas do dia |

**Não repete:** cada alerta tem uma chave (aba, data, hora, peça, público e status) guardada no staticData do fluxo por 10 dias. Na primeira rodada de produção ele só memoriza o que já estava aberto (11 alertas antigos em 18/12) e não posta nada. Execução manual (teste) não grava estado e posta uma única mensagem marcada 🧪 TESTE.

**Limites:** o resumo e o fechamento dependem do vigia (`hQ4PQP5N82xVDPCU`) ter gravado a linha: se o vigia parar, o aviso de "vigia parado" continua sendo o da aba VIGIA. Ainda não há coluna de autor nas planilhas, então "quem enviou" só aparece quando essa coluna existir. Envio feito fora da planilha (sem linha) não é visto por este fluxo.

**Como desligar:** no n8n, abrir o fluxo e despublicar (Unpublish), ou pela API `POST /workflows/STlp6b4dveqhBNee/deactivate`. Para zerar a memória (voltar a fazer a rodada silenciosa), apagar o staticData do fluxo.

## O que falta

- **Slack:** feito em 18/12 (ver Avisos no Slack). Falta: alerta de envio sem linha na planilha e cota do AC acima de 80%; coluna de autor nas planilhas.
- **SAIR do roteador do 7946** (`UqwFBJ6egNldPnZy`, ao vivo no HT34): depois do evento, acrescentar um nó que grava em `msg_descadastro` quando a resposta for SAIR. Também levar os descadastros já existentes (AC, Unnichat, planilhas) para a tabela.
- **Janela de 24 h:** o mesmo roteador grava em `msg_janela24h` (telefone, remetente, ultima_msg) a cada mensagem recebida; depois, mensagem de sessão (texto livre) no lugar do template para esses números.
- **Live chat da Infobip:** não construído (projeto à parte, área 9.6).
- **Vigia:** ligar a planilha do evento a esta agenda (linha da planilha ↔ linha da agenda) para o vigia conferir.
