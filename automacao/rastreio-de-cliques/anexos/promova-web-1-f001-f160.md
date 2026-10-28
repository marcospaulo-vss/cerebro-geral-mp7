---
tipo: mapa-de-curso
curso: formacao-promova-web
faixa: "#F001 a #F160 + notas 01, 02, 03 e dossiê"
atualizado: 2026-10-28
---

# Mapa Promova Web (parte 1): rastreio de clique por pessoa

**Objetivo do Marcos Paulo.** Saber quem clicou e quem não clicou, por pessoa, nos links enviados por três canais: e-mail (AC), WhatsApp API (Infobip) e grupos (SendFlow). Os links são curtos, da Switchy, e passam por um redirect no n8n (n8n.grupoparticipa.app.br), que grava o clique numa Data Table. Com isso se calcula uma pontuação (frio, morno, quente) e o resultado vai para o Google Sheets via IMPORTDATA.

**Base.** 160 transcrições lidas (#F001 a #F160), mais as notas 01, 02 e 03 e o dossiê. Nada do curso foi executado.

**Aviso de escopo.** De #F001 a #F153 o curso é quase todo instalação: VPS, Swarm, bancos, Typebot, Chatwoot, Evolution, Dify, n8n, Cal e Metabase. Só de #F154 a #F160 vêm os nodes do n8n.

O passo a passo de Webhook, Respond to Webhook com redirect e segurança de webhook está em **#F192 a #F203, fora desta faixa**. Ele aparece aqui só como referência do dossiê.

Nesta faixa **não aparecem**:
- UTM;
- link curto;
- clique falso por bot ou preview;
- LGPD aplicada a cliques.

Onde o item é sugestão minha, e não fala do professor, está marcado **[inferência]**.

---

## 1. Desenho recomendado (síntese do que as aulas sustentam)

```
Switchy (link curto, plano B) -> GET n8n /webhook/c/:canal?p=<id_pessoa>&l=<id_link>&t=<token>
   -> Respond to Webhook 302 IMEDIATO (antes de qualquer gravação)
   -> grava evento bruto (Data Table / Postgres)      [webhook só recebe; worker grava]
   -> dedup + filtro de bot -> pontuação -> tabela consolidada por pessoa
Schedule (a cada X min) -> gera CSV consolidado -> IMPORTDATA no Sheets / Metabase lê o Postgres
```

Regras de base que vêm das aulas:
- Responder antes de processar (#F071, #F110, #F138).
- Webhook é tiro único: se o 302 cair, o clique se perde (#F110, #F138).
- Normalizar logo na entrada (#F155, #F156).
- Payload enxuto (#F155).
- Versão congelada na semana do evento (#F141).

---

## 2. n8n: arquitetura, pico e configuração

| Item | Aula | Como aplicar no clique |
|---|---|---|
| Modo fila com três serviços: o editor não escala; o webhook recebe e escala (round-robin no Traefik); o worker executa. Redis no meio. | #F131, #F133, #F137, #F138 | Pedir à TI do Grupo, antes de live grande, a confirmação de que o n8n está em modo fila com pelo menos 2 réplicas de webhook (#F137). **[inferência]** Se o 302 sai do Respond to Webhook, a latência passa a ser webhook + Redis + worker. Por isso o redirect fica como primeiro passo. |
| "O worker pode cair, o webhook não." | #F138 | Se o webhook cair, o clique se perde. Por isso a Switchy fica na frente: se o n8n cair, você troca o destino do link curto e o lead chega na sala. |
| Respond to Webhook "afoga" o webhook se o worker estiver lento. Isole os endpoints pesados num serviço de webhook dedicado. | dossiê (#F335, #F336, fora da faixa) | O workflow de redirect deve ser um só, enxuto, separado dos fluxos pesados. |
| Concorrência do worker: padrão 10, conta por réplica. Ordem de escala: 1º recursos, 2º concorrência, 3º réplica. | #F138 | Subir a concorrência antes do disparo, nunca durante. |
| `update_config` start-first, paralelismo 1, rollback. Sem isso, o Docker derruba todas as réplicas de webhook juntas. | #F137 | Todo clique que chega nessa janela é perdido. Não mexer em recurso nem em versão no dia do disparo. |
| Ordem de update: editor (migrations), depois webhook, depois worker. Mesma imagem nos três. Versão fixa, nunca `latest`. | #F135, #F140, #F141 | Congelar o n8n na semana da live ("time que está ganhando não se mexe"). |
| `WEBHOOK_URL` com https e barra final. A URL de teste (`/webhook-test/`) só responde com o editor aberto. | #F135 | **[inferência]** Nos disparos, usar só a URL de produção, com o workflow ativo. Testar no número final 1203 (regra da casa). |
| Prune de execuções ligado (padrão 336 h). Salvar sucesso ou erro se configura por workflow. Payload máximo de 16 MB. Timeout padrão de 1 h. | #F135 | Cada clique é uma execução, e milhares delas incham o banco. No workflow de clique, salvar só erro. O clique já fica na Data Table. |
| `GENERIC_TIMEZONE=America/Sao_Paulo`. `$now` e `$today` seguem o fuso do workflow. | #F135, #F173 | Sem isso, o horário do clique desloca 3 h e quebra "clicou X min após o disparo" e "clicou hoje". Vale o mesmo no MySQL/Postgres (#F057). |
| Diagnostics desligado (LGPD), `/metrics` e Swagger desligados. | #F135 | Mantém dado de lead fora da telemetria do n8n e reduz a superfície exposta. |
| Subdomínio sem o nome do sistema, porque scanners procuram "n8n". | #F084, #F107, #F134 | `n8n.grupoparticipa.app.br` cai nessa regra. **[inferência]** Para o link de clique, usar um domínio neutro da marca (ex.: `clk.`), apontando para o webhook. |
| DNS antes do deploy, proxy Cloudflare desligado, conferir no MXToolbox. O Let's Encrypt pune 15 min por falha e 24 h depois de 4 ou 5 falhas. | #F060, #F069, #F077, #F134 | Criar o domínio de rastreio dias antes da live. |
| Encryption key única, imutável, guardada fora do servidor. O stack fica fora do Portainer. | #F043, #F135, #F146 | Sem ela, as credenciais de Sheets, Infobip e AC não voltam do backup. Guardar no `.env` ou cofre, nunca no git. |
| Licença: pode instalar e operar para cliente; não pode white label nem revender como SaaS. | #F132 | Data Tables e Variables não são discutidas no curso. Conferir no plano atual do n8n. |

## 3. Nodes para tratar o clique (#F154 a #F160)

| Item | Aula | Aplicação |
|---|---|---|
| Normalizar na entrada com Edit Fields (Set). Só sai o que foi mapeado. Tipar (string, número, booleano). Usar dot notation (`pessoa.email`, `clique.canal`). | #F155, #F156 | Payload único para os três canais: `pessoa.id`, `pessoa.email`, `pessoa.telefone`, `clique.canal`, `clique.link`, `clique.ts`, `evento.tag` (tag do evento na frente, regra da casa). |
| Payload grande custa banco: cada node grava o payload no Postgres em cada execução. | #F155 | No webhook de clique, descartar headers e query inúteis logo no primeiro Set. Guardar só o user-agent, para o filtro de bot. |
| Pin data: testar com payload fixado, sem gerar evento real. | #F156 | Fixar um clique de exemplo de cada canal e testar sem disparar nada. |
| Expressões de limpeza: `trim`, `toLowerCase`, `isEmail`, `isNumeric`, `replaceSpecialChars`, `$ifEmpty`, `split`, `extractDomain`. | #F168 a #F183 (nota 03) | E-mail: `trim` + `toLowerCase` + `isEmail`. Telefone: só dígitos e `isNumeric`. **[inferência]** DDI 55 e 9º dígito não são ensinados; criar regra própria (ex.: `55` + DDD + 9 dígitos) e usar o telefone normalizado como chave. |
| IF: `exists` é diferente de `is empty`. `equals` diferencia maiúscula, espaço e acento. `>` exclui o próprio valor (usar `>=`). Comparar data com data. | #F158 | Faixas de pontuação com `>=`. Comparar canal em minúsculas. |
| Exemplo do professor: lead com 50 pontos ou mais recebe pela API oficial; abaixo disso, vai por um canal mais barato. | #F158 | Lead score direto: quente vai para template Infobip; morno, para e-mail AC ou grupo; frio, para reativação ou exclusão. |
| IF para checar token no header (exemplo `X-Hotmart-Hottok`); se falhar, alerta. | #F158 | O webhook de clique e o endpoint de CSV exigem token. Quem chama sem token não grava nada, e alguém pode ter descoberto a URL. |
| Switch com saídas nomeadas, Fallback, Ignore Case e Less Strict. | #F159 | Um único webhook roteia por `:canal` (email, api, grupo), com fallback "origem desconhecida". Também separa frio, morno e quente. |
| Split Out: lista dentro do item vira N itens. | #F160 | O relatório de contatos do AC ou do SendFlow vira uma linha por pessoa, antes de cruzar com quem clicou. |
| Remove Duplicates por campo. Falha com tipos mistos (texto e null). | #F164 (nota 03) | Dedup por `pessoa.id + link` antes de pontuar. Aplicar `$ifEmpty` antes. |
| Loop Over Items (batch 1) + Wait. Um Wait sozinho roda uma vez por lote. Erro 429: "60 por minuto" pode estourar em 5 s, e a Hotmart bloqueou o IP do professor. | #F157, #F165 | Gravar e atualizar o Sheets e o AC em lote com espera. **[inferência]** Não escrever no Sheets a cada clique (cota de cerca de 60 por minuto, citada em #F296, fora da faixa). O Sheets lê o CSV consolidado. |
| Stop and Error para falha de regra de negócio. | #F166 | Clique sem `p` válido ou com token errado: parar com erro visível, sem gravar lixo. |
| NoOp como marcador de fluxo concluído. Nodes nomeados em camelCase. | #F156, #F167 | Organização dos workflows de rastreio. |

## 4. Onde guardar o clique: bancos, Redis e filas

| Item | Aula | Aplicação |
|---|---|---|
| Separar a VPS de app da VPS de banco. Banco é o "coração". Comunicação por rede privada. | #F005, #F017 | Um pico de cliques não pode derrubar o banco que guarda os cliques. Se a Data Table do n8n crescer muito, mover para um Postgres próprio. |
| Postgres 16, até 200 conexões. O PgBouncer, para muitas conexões, fica para o nível 2. Backup diário. | #F056 | Tabela `cliques` (pessoa, canal, link, ts, user-agent, evento) é a base do CSV e do Metabase. No pico, vigiar as conexões. |
| Redis: um por aplicação ou um índice por sistema. Sem append only, perde tudo no restart. Corrompe se faltar disco ou memória. | #F059, #F065, #F068, #F135 | **[inferência]** Usar para dedup temporário (chave pessoa+link com expiração), contador por link e cache do mapa código → destino. Nunca como registro definitivo. Não usar o mesmo índice da fila do n8n. |
| Redis INCR + Cron que zera; PUSH/POP para resumo do dia. | dossiê (#F252 a #F256, fora da faixa) | Contador de cliques por link por hora e resumo das 18h no WhatsApp. |
| Webhook é "uma tentativa"; a fila (RabbitMQ) bufferiza e é consumida no ritmo do n8n. Webhook e Rabbit globais desligados; configurar por instância e por evento. | #F061, #F110 | **[inferência]** Para picos muito grandes: o webhook só enfileira e responde o 302, e um consumidor grava. Sem RabbitMQ, a própria Data Table funciona como fila (status pendente/processado). |
| RabbitMQ: hostname fixo, cookie imutável, fora da máquina de banco. | #F061 | Só se a TI adotar fila. |
| SQS: barato, mas o n8n não tem gatilho nativo. | #F111 | Descartar para o n8n. |
| Acesso externo a banco só por IP liberado no firewall. Sem phpMyAdmin ou pgAdmin web, porque bots tentam login 24 h. | #F062 a #F064 | Looker Studio ou Metabase lendo o banco direto, com IP restrito. Alternativa ao IMPORTDATA quando a base crescer. |
| MinIO (S3) para arquivos. | #F060 | **[inferência]** Publicar o CSV consolidado como arquivo para o IMPORTDATA não acordar o webhook a cada recálculo do Sheets. Bucket nunca público com dado de lead (#F087, #F092). |

## 5. Infra para aguentar o pico (#F001 a #F055)

- **Dimensionamento:** mínimo de 2 vCPU e 4 GB; ideal 4 vCPU e 8 GB ou CPU dedicada. A compartilhada sofre com o vizinho (#F001, #F003, #F011).
- **Região US East** tem menos latência para o Brasil que a Europa (#F002, #F003, #F015). Cada redirect soma uma ida e volta à VPS (#F066).
- **Upgrade temporário** de CPU e RAM na semana da live, só "CPU and RAM", sem disco, porque disco não volta. Fica 5 a 10 min fora do ar e nunca se faz no dia do disparo (#F011, #F023).
- **Antes de mexer no redirect ou no n8n,** snapshot. O backup diário perde as horas do dia (#F009, #F010, #F021).
- **Desligar sempre com shutdown limpo.** Power cycle corrompe Postgres e Redis no meio do disparo (#F006, #F018).
- **Firewall de borda:** só 80 e 443 abertas ao mundo. Banco, Redis, Swarm e SSH ficam restritos (#F026 a #F030).
- **Limite de CPU e memória por serviço,** para o pico não travar o servidor; nunca acima de 80% da máquina (#F053, #F116). Durante o disparo, acompanhar o Stats do Portainer (#F057, #F122).
- **Um serviço por stack,** para escalar só o webhook no pico (#F044). Volumes: nada de log de clique em arquivo dentro do container (#F048).

## 6. Engajamento e lead scoring

| Item | Aula | Aplicação |
|---|---|---|
| Event Webhook do SendGrid: aberto, clicado, descadastro, spam, bounce, dropped, deferred. O professor sugere gravar "tal dia, tal hora, tal contato clicou no link 1". Não assinar "entregue" (volume absurdo). | #F082 | Equivalente no AC: webhooks de clique, abertura, bounce e descadastro para o n8n. Pontuar clique; não gravar "entregue" por pessoa. |
| Deferred/greylist: e-mail chega atrasado no lançamento. | #F082 | Dar uma janela (ex.: 24 h) antes de marcar "não clicou" ou frio. |
| Spam report e bounce: o contato vira inválido e sai das réguas. | #F082 | Status `invalido` exclui de toda régua e nunca entra como "frio, reenviar". |
| Mautic: até 50 mil contatos tranquilo, 1 GB a cada 20 mil. É "caminhão, não carro de corrida". `TRUSTED_PROXIES` atrás do Traefik. | #F074 a #F080 | Não serve para redirect em tempo real. Lição transferível: atrás de proxy, sem confiar no proxy, o IP gravado é o do proxy e não serve para filtrar bot. |
| Régua de pontos do Mautic: −1 ao enviar, +2 ao abrir, pontos por clique; acima de 40, contato humano. Webinar em 3 segmentos: inscritos, entraram (clique na sala), não entraram. Clique vale mais que abertura, porque robôs abrem e-mail. | dossiê (#F284, #F424, #F427, #F433, fora da faixa) | Modelo para a planilha. Faixas sugeridas **[inferência]**: frio = 0 cliques em 3 disparos; morno = 1 clique; quente = clique na sala, resposta na API ou entrada no grupo. |
| Evolution: eventos `messages.upsert` (enviada ou recebida), `messages.update` (entregue ou lida), `group-participants.update`. `CONTACTS` cadastra quem fala no grupo. | #F109, #F110, dossiê (#F402) | "Quem interage por API": leitura e resposta somam pontos. Na Infobip, o equivalente são os webhooks de status e de mensagem recebida. Na SendFlow, conferir se a API expõe entradas e saídas. Evolution por QR Code é não oficial (risco de ban); para envio, continuar na Infobip (#F107, #F112). |
| Chatwoot: mídia e anexos processados com até cerca de 1 min de atraso. | #F102 | Interação vinda do Chatwoot não é tempo real. |
| Typebot: o viewer público escala com réplicas e não tem fila. | #F085, #F088 | Útil para qualificar quem clicou (perguntas, depois webhook ao n8n). As aulas não ensinam variáveis por URL. |
| Dify: API recebe texto e devolve classificação; cache no Redis para perguntas repetidas; timeout do sandbox de 15 s. | #F119 a #F130 | Só para classificar o texto das respostas (dúvida, quer comprar, sair). Para pontuar clique, basta regra no n8n. Dify é pesado e instável (0.x). |
| Cal.com self-host: só webhook ao agendar. | #F143 | Agendamento de consultoria soma pontos de "quente". |

## 7. Painel: Metabase (#F149 a #F153)

- **O que é:** só lê dados e monta perguntas com parâmetros e dashboards. É multi-cliente, com permissão por cliente, e a interface está em português (#F149, #F152).
- **Não lê Sheets nem Data Table** **[inferência]**. O desenho que encaixa: o n8n grava os cliques num Postgres e o Metabase monta "quem clicou ou não por evento", "cliques por canal" e "faixa por pessoa", filtrando pela tag do evento.
- **Restrições:** não replica e gasta muita memória (1 CPU e 2 GB para começar). Exige Postgres e leva cerca de 1 min para subir (#F150 a #F152).
- **Armadilha:** atualização automática das consultas mais Postgres compartilhado com o n8n faz o painel disputar recurso com o webhook de clique. Usar banco separado ou réplica de leitura, ou desligar o auto-refresh no dia da live (#F150).
- **Atualizar** no máximo uma vez por mês, conferindo as migrations (#F153).

## 8. Armadilhas (com fonte)

1. **Webhook fora do ar = clique perdido e redirect quebrado** (#F110, #F138). Mitigação: Switchy na frente, 2 réplicas de webhook, `update_config` start-first (#F137), nada de update na semana do evento (#F141).
2. **Latência:**
   - 302 depois de gravar ou chamar API: o lead espera, e pode estourar o tempo (lição do Mautic, #F080).
   - VPS na Europa: mais latência (#F002, #F066).
   - Página de destino sem cache: trava no pico (#F071).
3. **Segurança:**
   - Webhook sem token aceita clique falso (#F082, #F158).
   - CSV do IMPORTDATA é URL pública: token longo obrigatório **[inferência]**.
   - Chaves separadas por sistema, revogáveis (#F081).
   - Nada de segredo no git (#F043, regra da casa).
4. **Privacidade/LGPD:**
   - As aulas só citam diagnostics desligado por LGPD/GDPR (#F135) e a GDPR da Hetzner (#F001).
   - **[inferência]** Não pôr e-mail ou telefone na URL do link: usar um ID opaco por pessoa.
   - Servidor nos EUA é transferência internacional; minimizar dados e definir retenção (expurgo citado em #F109).
   - Dado de lead fica no CRM e no AC, nunca no repositório (regra da casa).
5. **Clique falso de bot ou preview:**
   - **Não tratado nesta faixa.** O único apoio é a ideia "robôs abrem e-mail, clique vale mais" (#F427, fora da faixa).
   - **[inferência]** Descartar HEAD e user-agents de preview (WhatsApp, facebookexternalhit, Slackbot, scanners de e-mail como Safe Links/Proofpoint).
   - **[inferência]** Descartar cliques que chegam segundos depois do envio, em rajada no mesmo link; marcar como "suspeito", sem apagar.
   - **[inferência]** Contar a pessoa uma vez por link.
   - O IP real exige proxy confiável (#F076).
6. **Fuso horário** errado desloca o horário do clique em 3 h (#F057, #F135, #F173).
7. **Execuções incham o banco:** prune e não salvar sucesso no workflow de clique (#F135, #F155).
8. **Cota de API** (429, bloqueio de IP): lote com Wait (#F157).
9. **Redis sem persistência** perde contadores no restart (#F059, #F065).
10. **Tipos e comparação:** `equals` sensível a maiúscula e espaço, `>` contra `>=` nas faixas (#F158).

## 9. Próximos passos sugeridos

1. Ler a faixa **#F184 a #F219** (gatilhos, Webhook, Respond to Webhook com redirect, segurança e HTTP), que é a parte central do redirect. Nota 04 e mapa parte 2.
2. Confirmar com a TI do Grupo:
   - se o n8n está em modo fila, com quantas réplicas de webhook;
   - o fuso;
   - o prune;
   - a versão congelada;
   - se pode haver um subdomínio neutro de rastreio.
3. Montar o workflow mínimo: GET com `:canal`, `p` e `t`; 302 imediato; Set normalizador; filtro de token e bot; insert na Data Table; Schedule que gera o CSV consolidado com token.
