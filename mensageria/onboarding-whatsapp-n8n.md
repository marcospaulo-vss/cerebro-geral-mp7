---
tipo: projeto-de-automacao
dominio: mensageria
dono: Marcos Paulo
status: rascunho
atualizado: 2026-10-21
---

# Onboarding de inscrito pelo WhatsApp, todo no n8n

Volta para [[mensageria/CONTEXT]]. Base técnica: [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp|dossiê do curso Promova Web]]. Regras da Meta e preços: [[mensageria/dossie-whatsapp-meta-unnichat]].

**A ideia:** o lead se inscreve na página e cai no ActiveCampaign. O AC chama um webhook do n8n, e o n8n conduz a jornada inteira no WhatsApp, passo a passo, conforme o lead clica nos botões ou responde. O n8n é o "cérebro" e guarda em que passo cada pessoa está. O envio sai pela API oficial: Infobip, que já está pronta, ou direto pela Meta (Cloud API).

---

## 1. A peça que move tudo: a janela de 24h

- **Fora da janela**, só sai **template** aprovado (Utility, R$ 0,035; Marketing, R$ 0,32).
- **Quando o lead clica num botão ou responde, abre uma janela de 24h.** Dentro dela dá para mandar **mensagem livre**, sem aprovação: texto, imagem, botões de resposta, lista de opções e botão de link. Desde 1º/10/2026 a mensagem livre custa R$ 0,035 (a mesma tarifa de Utility), e há provavelmente 1.000 grátis por mês por número, a confirmar.
- **Consequência para o desenho:** o primeiro contato é um template com botão. **Cada clique renova a janela**, e daí em diante a jornada é conversa livre e interativa. O n8n só volta a usar template quando a janela fecha (sem clique ou resposta há 24h).

> "Jornada de 4 horas em aberto", no pedido, foi lido como a janela de 24h. Se for outro prazo (um tempo de espera entre passos), ele vira só um parâmetro do agendador (seção 3).

---

## 2. A jornada (exemplo para uma live)

| Passo | Gatilho | O que o n8n faz | Janela |
|---|---|---|---|
| **0. Entrada** | Webhook do AC (automação "inscreveu na página" com ação "webhook") | Valida o segredo, normaliza o telefone, deduplica, grava o lead com estado `inscrito` e responde 200 na hora | – |
| **1. Boas-vindas** | Logo após o passo 0 | **Template Utility** "Sua inscrição na reunião de 21/10 às 19h30 está confirmada" com botões **[Quero entrar no grupo]** **[Sair]** | template |
| **2. Grupo** | Clique em "Quero entrar no grupo" | Mensagem livre com **botão de link** para o grupo, por um link rastreado do próprio n8n (seção 4). Estado `link_grupo` | aberta |
| **3. Coleta** | Logo após o passo 2 (ou depois que ele entra no grupo) | "Para eu te mandar o material certo: você é…" **[Advogado] [Contador] [Outro]**. A resposta vai para um campo do AC. Pode haver uma 2ª pergunta (já atua com holding? sim ou não) | aberta |
| **4. Confirmação de grupo** | Agendador a cada 5 min consulta o SendFlow ("esse telefone está no grupo?") | Se entrou: estado `no_grupo` e tag no AC. Se não entrou em 2h e a janela ainda está aberta: lembrete livre com o link. Se a janela fechou: entra na régua de recuperação (template "Entre no grupo", que já existe) | aberta ou template |
| **5. Aquecimento** | Agendador por data e hora do evento | Mensagem da pauta ou material conforme a resposta do passo 3. Se a janela está aberta, vai livre; se fechou, vai template | conforme |
| **6. Lembretes** | "Falta 1 hora" e "ao vivo", pela hora do evento (ou pelo evento no Google Agenda: "iniciado") | Template com o link da sala para inscritos. Quem não clicou recebe a 2ª chance | template |
| **7. No grupo** | Mesma hora dos lembretes | Mensagens do evento **no grupo** pelo SendFlow (o "ao vivo agora", a pauta, o link). O n8n chama a API do SendFlow, que é quem fala com os grupos | – |
| **8. Pós-evento** | Agendador ao fim do evento + clique no link da sala | Separa em **entrou** e **não entrou**: replay para quem não entrou, oferta ou próximo passo para quem entrou | template |
| **Sempre** | Botão **Sair** ou palavra "SAIR" | Tag de supressão no AC, estado `saiu`, nada mais é enviado. Resposta única "Pronto, você não vai mais receber" | – |

**Regra de botões:** o n8n reconhece o clique pelo **ID do botão** (payload), nunca pela palavra. Uma autoresposta com "detalhes" já recebeu o link do grupo por engano (ver [[mensageria/n8n-mensageria]]).

---

## 3. Como montar no n8n (5 fluxos, um por tarefa)

O curso insiste em **um fluxo por tarefa**: se um falha, os outros seguem (#F376). E em **guardar o estado fora da execução** (#F275), para não depender de Waits de dias.

**Fluxo 1 · Entrada (webhook do AC)**
1. Webhook POST com **segredo no cabeçalho**. Responde 200 imediatamente (#F193, #F194, #F203).
2. Set: só nome, e-mail, telefone, origem e evento (#F156). O AC manda em formato de formulário (`contact[phone]`...). Confirmar no primeiro teste com **pin data** (#F194).
3. Telefone em 55 + DDD + número (regras em [[mensageria/telefone-e-publico]]). Inválido vai para Stop and Error com motivo (#F166).
4. **Dedupe** por telefone + evento. Se já existe, não manda de novo.
5. Grava o lead na **tabela de estado** (Data Table do n8n, Google Sheets ou banco): `telefone, evento, estado, ultimo_clique, perfil, no_grupo, saiu`.
6. Envia o **template do passo 1** pelo HTTP Request, com "never error", e roteia pelo código: 2xx grava; 429 espera e repete; 401 desliga e avisa (#F274).

**Fluxo 2 · Respostas (webhook de mensagens recebidas)**
1. Recebe **cada clique e cada resposta**:
   - Na Infobip, pela assinatura `INBOUND_MESSAGE` apontando para o n8n.
   - Na Meta direta, pelo webhook do app. A Meta faz primeiro um **GET de verificação** (devolve o `hub.challenge`) e depois manda tudo por POST. O curso cita esse caso como a única exceção da regra "um gatilho por fluxo" (#F196). Validar a assinatura `X-Hub-Signature-256`.
2. Atualiza `ultimo_clique = agora`, porque a janela de 24h foi renovada.
3. **Switch pelo ID do botão** (#F159): `QUERO_GRUPO` vai para o passo 2, `PERFIL_ADV`, `PERFIL_CONT` e `PERFIL_OUTRO` vão para o passo 3, e `SAIR` faz o opt-out. Fallback: texto livre segue para a triagem por palavra exata ou fica para um humano.
4. Cada ramo envia a mensagem interativa seguinte e grava o novo estado.

**Fluxo 3 · Agendador da jornada (Schedule a cada 5 min)**
- Lê na tabela quem tem passo vencido (ex.: `link_grupo` há mais de 2h e `no_grupo = não`).
- Decide **livre ou template**: `agora - ultimo_clique < 24h` vai livre; caso contrário, template.
- Envia em **lotes com Wait** entre itens (#F157, #F165) e marca o novo estado.
- Por que agendador e não Wait por lead: sobrevive à atualização do n8n, dá para ver e corrigir na tabela e não deixa milhares de execuções paradas.

**Fluxo 4 · Grupo (SendFlow)**
- Confere a entrada no grupo pelo telefone (a API do SendFlow procura o participante) e marca `no_grupo`.
- Nas horas do evento, manda as mensagens do grupo pela API do SendFlow, com o envio agendado (`scheduledTo`).

**Fluxo 5 · Status e erros**
- **Status da mensagem** (enviada, entregue, lida, falha, cobrada ou não) vai para a planilha de controle do evento, por envio e por passo. Isso alimenta a skill `registro-disparo-api`.
- **Error Workflow** global avisa no seu WhatsApp o fluxo e o link da execução (#F272).

---

## 4. Coleta de dados (o que dá para medir)

| Dado | De onde vem | Para que serve |
|---|---|---|
| Perfil (advogado, contador...), já atua com holding | Botões dos passos 3 e 3b | Segmentar a copy e o pós-live; vai para campo do AC |
| Clicou no link do grupo | **Link rastreado do n8n**: webhook GET `/g/:evento?t=<id>` que **redireciona na hora** e grava o clique em segundo plano (#F202) | Saber quem tentou entrar, por canal |
| Entrou no grupo | SendFlow (participante) | Recuperação só de quem não entrou |
| Entrou na sala | Mesmo link rastreado, apontando para o Zoom | Segmentos "entrou" e "não entrou" de verdade (hoje não se sabe) |
| Entregue, lido, falha, custo | Status da Infobip ou da Meta | Custo real por passo, funil por passo, higiene da base |
| Tempo até o clique | `ultimo_clique - envio` | Qual horário e qual copy puxam resposta |
| Saiu | Botão Sair | Supressão e taxa de saída por passo (sinal de risco do número) |

**Formulário dentro do WhatsApp (WhatsApp Flows):** a Meta permite telas de formulário no próprio chat, com nome, profissão e campos de escolha num envio só. Isso substitui as 2 ou 3 perguntas por botão. **O curso não ensina** e precisa de configuração própria na Meta. Fica como evolução.

---

## 5. Infobip ou Meta direta?

| | Infobip (hoje) | Meta direta (Cloud API) |
|---|---|---|
| Pronto agora | Sim: números, WABA e 700+ templates já aprovados | Precisa de app na Meta, número registrado e token. O número sai da Infobip |
| Recebe clique e resposta | `INBOUND_MESSAGE` vai para o n8n | Webhook do app vai para o n8n |
| Mensagem interativa livre | Sim, por rota própria | Sim |
| Agendamento | **Ignora o `sendAt`**: o agendamento tem que ser do n8n (este desenho já faz isso) | Não tem agendamento: é o n8n |
| Custo | Tarifa da Meta + a da Infobip | Só a tarifa da Meta |

**Recomendação:** montar primeiro **pela Infobip**, porque nada muda nos números. Toda a lógica fica no n8n, e trocar para a Meta direta depois é trocar só o node HTTP de envio e o webhook de entrada. "Sem ferramenta, só a Meta" é o passo 2, e é uma decisão de conta (onde mora o número).

---

## 6. O que vem do curso e o que não vem

**Vem do curso (método do n8n):** webhook com segredo e resposta imediata, normalização, Switch por botão, HTTP com roteamento por erro, Loop + Wait, agendador com estado em tabela, link rastreado com redirect, Error Workflow, um fluxo por tarefa, pin data para testar, timeout, n8n em fila para o pico. Detalhe e aulas em [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp]].

**O curso NÃO cobre:**
- A Cloud API da Meta diretamente: formato dos templates por API, mensagens interativas, payload do webhook. O curso só usa a API oficial **por dentro da Evolution** (#F112, #F383).
- O webhook do ActiveCampaign, os Flows do WhatsApp, a Infobip e o SendFlow.

Esses pedaços saem da documentação de cada um e das notas desta pasta, não do curso.

**Alternativa que o curso ensina:** pôr a **Evolution API na frente da Cloud API**. Ela recebe o único webhook que a Meta permite e redistribui para o n8n, o Chatwoot e o Typebot (#F383). Só compensa se você também quiser atendimento humano no Chatwoot. Para este onboarding, é peça a mais.

---

## 7. O que falta decidir antes de montar

1. **Onde roda:** num projeto com edição no n8n do Grupo Participa (a sua chave hoje só lê) ou num n8n seu.
2. **Tabela de estado:** Data Table do n8n (mais simples) ou Google Sheets (você já usa, mas tem cota de 60 operações por minuto).
3. **Copy dos passos** e **templates novos**: boas-vindas com os botões "Quero entrar no grupo" e "Sair", e o passo de reabertura de janela. Submeter como Utility ([[mensageria/template-utility]]).
4. **Teste e trava** como em [[mensageria/fluxo-de-disparo]]: o modo teste só manda para o seu número, a jornada inteira é percorrida clicando em cada botão, e só depois vale para inscrito real.
