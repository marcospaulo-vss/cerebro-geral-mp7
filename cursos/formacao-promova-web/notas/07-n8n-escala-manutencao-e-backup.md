---
tipo: nota-de-curso
curso: formacao-promova-web
faixa: "#F331 a #F378"
atualizado: 2026-10-21
---

> Parte do [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp|dossiê de automações n8n + WhatsApp]]. Lida das transcrições automáticas: termos corrigidos, o que não tem fonte está marcado como duvidoso. As ideias aplicadas são sugestões, não falas do professor.

# Notas 07 — n8n: escala, manutenção, usuários, backup no GitHub e fundamentos (F331–F378)

Faixa lida por inteiro: #F331 a #F378 (48 aulas).

**Aviso sobre o "bloco final F366–F378":** ao contrário do esperado, não são "fluxos avançados". São o curso **Fundamentos do n8n (módulo básico)**, aulas 01 a 13 (visão geral, licença, instalação, painel, editor, exportar/importar, settings do workflow, motor v0/v1, JSON, dados fixados, mapeamento de nodes, loop, histórico de execuções). Os fluxos mais ricos da faixa estão em F355–F365 (backup/versionamento no GitHub) e F336/F337 (escala). Nesse bloco, o que importa são os alertas de arquitetura: multi-branch, loop e memória, pin data, timeout e observabilidade.

## 1. Resumo da faixa

A faixa tem três partes. Primeiro, **escalabilidade (F331–F338)**: o n8n em modo fila tem três serviços (editor, webhook, worker), com Postgres e Redis no meio. Ensina a escalar cada serviço com réplicas, concorrência, CPU/memória e rotas dedicadas no Traefik, e mostra a armadilha do Respond to Webhook.

Segunda, **manutenção e DevOps (F339–F354)**: estratégia de upgrade/downgrade, tags do Docker Hub, limpeza do banco (pruning), nível de log, causas típicas de falta de memória e três comandos de CLI que "salvam a pele" (ativar/desativar workflow, resetar usuários, `n8n audit`). Depois vem gestão de usuários (Owner/Member, SMTP, convite).

Terceira, **backup e versionamento no GitHub (F355–F365)**: dois workflows prontos (workflows e credenciais) exportam via CLI e só enviam ao GitHub o que mudou.

O bloco F366–F378 é o básico: licença, painel, exportar/importar, settings por workflow, motor de execução v1, JSON, pin data, expressões e nomes de nodes, loop com itens, e execuções/observabilidade.

## 2. Capacidades concretas

### Arquitetura em fila
- **Três papéis em modo fila**: editor, webhook e worker, ligados por Postgres + Redis. Cada serviço pode ficar em máquina ou provedor diferente (#F332).
- **Fluxo de uma requisição**: o node Webhook roda no container de webhook, grava a execução no Postgres e coloca o job no Redis. Do segundo node em diante, um worker puxa da fila e executa (#F332, #F333).
- **Cada node pode rodar em um worker diferente**, porque o n8n salva o estado a cada node (static data). Em tese, uma execução passa por workers em provedores diferentes (#F333).
- **Resiliência**: se o worker cai, o webhook continua recebendo, salva no banco e enfileira. Ao subir o worker, ele processa tudo o que ficou na fila. Foi demonstrado derrubando e subindo o worker (#F333).
- **Triggers que rodam no editor**: Schedule/Cron e triggers por stream (ex.: RabbitMQ Trigger) iniciam no editor e depois mandam o processamento ao worker. Por isso o editor nunca pode ser removido (#F332).

### Escalar webhooks
- **Réplicas do serviço de webhook** no stack (ex.: 5). O Swarm distribui as requisições entre os containers, inclusive em máquinas diferentes (#F334).
- **Serviço de webhook dedicado por rota**: duplicar o stack do webhook com outro nome de serviço e `PathPrefix` do endereço específico no Traefik. O webhook "pesado" (ping constante de sistemas, eventos de uma API de WhatsApp) fica isolado e o resto cai no webhook global (#F335). Dá para ter escala 1, 2, 3 etc., cada um com suas réplicas e limites. A regra é o mesmo nome em três lugares: serviço, router e service do Traefik.
- **Medir antes de escalar**: usar Stats do Portainer; agir perto de 70–80% de CPU ou memória. Primeiro aumentar CPU/memória do container, depois criar réplicas. Cada réplica parada custa cerca de 120 MB e 1% de CPU (#F334).
- **Linha de base sugerida para o webhook**: 1 CPU e 1 GB (#F334).

### Escalar workers
- **Concorrência do worker** (`--concurrency`, padrão 10): quantas execuções o worker processa em paralelo. A concorrência é por item da fila, não por workflow (#F337).
- **Método de ajuste**: dobrar a concorrência (10, 20, 40), olhar o consumo no Stats e subir CPU/memória na mesma proporção (10 = 1 GB, 20 = 2 CPU/2 GB, 40 = 4 CPU/4 GB). Anotar a regra por cliente em planilha (#F337).
- **Ordem recomendada**: primeiro concorrência, depois recursos, por último réplicas (#F337, #F338).
- **Escala vertical x horizontal**: vertical é mais concorrência/CPU/RAM no mesmo worker; horizontal é mais réplicas. Cada réplica multiplica a capacidade total (2 réplicas x 20 = 40) (#F338).
- **Casar com o RabbitMQ**: a concorrência do worker é o teto. Se o paralelismo configurado no RabbitMQ Trigger for 40 e o worker tiver 20, só 20 rodam. Regra do professor: concorrência do worker = o dobro do paralelismo do trigger, para sobrar slots para outros workflows (#F338).

### Respond to Webhook
- **Dois modos do Webhook**: responder imediatamente ("Workflow was started") ou responder só no fim, via node Respond to Webhook. No segundo, o container de webhook fica segurando a conexão até o worker terminar (#F336).
- **Consequência**: se o worker estiver parado ou lento, as conexões se acumulam e, ao atingir o limite do container (exemplo: 20), novas requisições são negadas. Isso derruba todos os outros webhooks (#F336).
- **Solução**: serviço dedicado + réplicas para os endpoints com Respond to Webhook. Aplicação típica: API no-code para front-ends (AppSmith, ToolJet, FlutterFlow) (#F336).

### Upgrade, versionamento e downgrade
- **Tags do Docker Hub**: `latest` (estável), versão fixa (1.25.1), `next` (pré-release, mesma build da próxima versão), `nightly` e branch master (sem garantia, nunca em produção), `ai-beta`. Só `latest` e releases oficiais têm imagem ARM; betas são só AMD (#F342).
- **semver**: mudou o último número (patch) → downgrade em geral seguro; mudou o do meio → atenção, ler release e "breaking changes"; mudou o primeiro → downgrade improvável (#F341).
- **Procedimento de update no Swarm**: trocar a tag da imagem no stack e dar Deploy/Update no Portainer. Ordem: **editor → worker → webhook** (o webhook por último porque é a porta de entrada; as migrations rodam no editor sem afetar o recebimento) (#F342).
- **Testar antes**: copiar o banco do cliente, subir a nova versão em ambiente de teste e só então atualizar (#F340, #F342).
- **Guardar o stack numa cópia local** e colar no Portainer, em vez de editar só lá (#F342).

### Limpeza e retenção
- **Padrões por variável de ambiente**: salvar execuções com erro (`all`/`none`), com sucesso (`all`/`none`), manuais (`true`/`false`) e progresso (`true`/`false`). O usuário ainda pode sobrescrever por workflow (#F343).
- **Data pruning automático**: habilitar o pruning, definir idade máxima em horas (padrão 336 h = 14 dias) e contagem máxima (padrão 10.000 execuções totais, o que vier primeiro). Apaga registros a cada 15 min e limpa campos pesados a cada 60 min (#F343). Reduzir banco, backup e carga.

### Log
- **`N8N_LOG_LEVEL`**: info (padrão), verbose (suficiente para depurar) e debug (último caso). Em verbose o log mostra quais workflows e triggers estão sendo ativados, o que revela qual workflow ou community node impede o boot (#F344). O log pode ser baixado (até 1000 linhas) para pedir ajuda.

### CLI (via console do container, usando `sh`, não `bash`)
- **Ativar/desativar um workflow**: `n8n update:workflow --id=<ID> --active=true|false`. Serve quando um trigger com problema impede o n8n de subir. Existe também a versão `--all` para desativar todos de uma vez, sem apagar nada (#F347).
- **Resetar usuários**: `n8n user-management:reset` apaga todos os usuários e devolve a tela de setup. Só usar quando houver um único usuário e nenhum SMTP (#F348).
- **Auditoria**: `n8n audit` (também disponível por API/node n8n) devolve JSON com configurações (community nodes, templates, telemetria, API), webhooks sem autenticação, ausência de filtro após o webhook e nodes de risco. Pode virar relatório de saúde recorrente (#F349).
- **Exportar workflows**: `n8n export:workflow --backup` gera um arquivo por workflow, sem limite de paginação ou timeout (a API do n8n sofre com 400–500 workflows) (#F355).
- **Exportar credenciais**: `n8n export:credentials --decrypted --backup`, em texto plano. A API pública não lista credenciais, só cria (#F355).

### Usuários e SMTP
- **Multiusuário isolado**: na versão gratuita cada usuário é um silo, com seus próprios workflows e credenciais, sem compartilhamento. Compartilhar exige licença Enterprise (#F350, #F354).
- **Papéis**: um único Owner (gerencia e convida) e vários Members (usam). O convite exige SMTP configurado (#F353, #F354).
- **SMTP**: configurar o modo de e-mail via variáveis de ambiente nos três serviços (editor, webhook, worker). Usar um provedor transacional (SendGrid, 100 envios/dia grátis) com a chave de API como senha, porta 587 com SSL. Provedores de VPS costumam bloquear SMTP e exigem chamado para liberar a porta (#F350–F352). Também habilita "esqueci a senha".

### Backup e versionamento no GitHub
- **Dois workflows prontos**: um para workflows e outro para credenciais. Ambos: Schedule → apagar a pasta local → `Execute Command` com o export → ler arquivos → converter binário em JSON → Loop Over Items → Wait de 2 s → consultar o arquivo no GitHub → criar se não existe; se existe, comparar a data e atualizar só se mudou (#F360–F362).
- **Resultado**: repositório privado com pastas `workflows/` e `credentials/`, histórico de commits por arquivo, "View code at this point", download do JSON da versão antiga ou copiar e colar (Ctrl+C / Ctrl+V) direto no editor para fazer rollback (#F362, #F364).
- **Frequência sugerida**: de hora em hora (ex.: minuto 3 para credenciais, minuto 15 para workflows) (#F361–F363).
- **Credencial do GitHub no n8n**: OAuth App registrado no GitHub (Client ID e Secret) e conectado pelo botão "Connect my account". Um app por cliente/instalação (#F358).
- **Boas práticas do repositório**: um repositório privado por instalação ou cliente, README inicial, nome com o nome do cliente (#F359).
- **Isto não substitui o backup completo** (usuários, configurações, banco). Faz os dois (#F365).

### Fundamentos (F366–F378)
- **Licença Sustainable Use**: pode instalar para clientes e cobrar instalação, workflows, consultoria, suporte e manutenção mensal. Não pode vender o acesso ao software, hospedar como SaaS cobrando pelo n8n, nem fazer white label (isso é do Enterprise). O programa de revenda é pausado (#F367).
- **Painel (Settings)**: usage (limite de workflows ativos exibido na tela da Community; o professor sugere ocultar para evitar confusão), personal (2FA, tema), API keys, e itens Enterprise (SSO, LDAP, log streaming, variáveis, ambientes, dashboard de workers). Community nodes em modo fila não instalam pelo painel, só pelo Docker (#F369).
- **Triggers**: Manual, Schedule, Webhook, App Event, Form (beta), Execute Workflow (chamado por outro), Chat Trigger (LangChain), E-mail IMAP, Error Trigger, mudança de arquivo. O resto dos nodes são "regulares" (#F370).
- **Exportar/importar**: download como JSON, Import from File/URL, copiar e colar entre instâncias, duplicar workflow, templates da comunidade. Bom para montar biblioteca de modelos (#F371).
- **Settings de cada workflow**: Error Workflow (fluxo que recebe o erro de outro), Timezone, salvar execuções com falha/sucesso/manuais, salvar progresso (obrigatório se o workflow usa o node Wait), timeout do workflow (o professor põe 10 min nos seus; padrão 1 h) (#F372).
- **Motor de execução v0 x v1**: v1 executa ramo por ramo (um braço inteiro, depois o outro) e cada node só enxerga os anteriores da própria sequência; v0 (legacy) vai de cima para baixo em camadas e será removido (#F373).
- **JSON**: objetos, arrays, nulos, booleanos; o n8n expõe o JSON cru (sem camada em cima). Tabela, schema e JSON como visões (#F374).
- **Pin data**: o lápis no node (colar um JSON de exemplo, ex.: payload de webhook) ou o pino (congelar a saída de um node). Só vale em desenvolvimento, e em produção é ignorado. Economiza chamadas pagas de API (OpenAI, validação de e-mail) e a criação de leads de teste (#F375).
- **Expressões**: `$json` aponta para o node imediatamente anterior; nodes mais atrás se referenciam pelo nome. Daí a regra de nomear bem os nodes (camelCase, sem acento nem espaço) (#F376).
- **Loop por itens**: cada node roda uma vez por item; N itens em um node significam N voltas e N itens na memória de cada node seguinte (#F377).
- **Execuções**: aba Executions por workflow e All Executions global, filtro por workflow e status, retry de execução com falha, atualização em tempo real (#F378).

## 3. Padrões e boas práticas do professor

- **Escale com métrica, não por impulso**: observar CPU/memória; ordem concorrência → recursos → réplicas; anotar a relação por cliente (#F334, #F337).
- **Isole o que é pesado**: webhooks de alto volume ou com Respond to Webhook ganham serviço próprio, para que um problema não derrube os outros (#F335, #F336).
- **Upgrade só por motivo**: bug crítico ou recurso desejado. "Time que está ganhando não se mexe." Homologar uma versão por cliente, testar em cópia do banco e só suportar a versão homologada (#F340, #F342).
- **Venda a manutenção**: cobrar horas de update e teste, ou contrato de recorrência. Versionamento no GitHub e auditoria também viram item pago (#F340, #F356, #F361, #F349).
- **Guardar só o necessário**: erro sempre; sucesso só nas primeiras 1–2 semanas; depois desligar. Workflow que roda a cada segundo não salva sucesso (#F343, #F372).
- **Quebre workflows grandes**: sub-workflows (Execute Workflow), 200 itens por vez em vez de 10 mil, SplitInBatches, paginação, limite em consultas. Evitar workflows de 50 nodes (#F345, #F377).
- **Evitar o node Code/Function** quando Set, Rename Keys ou Filter resolvem; ele é o maior comedor de memória (#F345).
- **Desenvolvimento pesa mais que produção**: execuções manuais copiam dados ao navegador; o editor roda parte no browser. Um workflow que trava no editor pode rodar bem em produção (#F345, #F377).
- **Uma tarefa por workflow**: evitar multi-branch no mesmo fluxo, porque um erro num ramo interrompe os demais. Prefira vários workflows (#F376).
- **Nomes claros** de workflow (sem pastas ainda) e de nodes (#F369, #F376).
- **Timeout** em todo workflow (10 min no exemplo) para evitar loop infinito e consumo de memória (#F372).
- **Observabilidade**: abrir os principais workflows todo dia e procurar a bolinha vermelha; manual eu vejo na hora, automático eu preciso acompanhar (#F378). Monitorar também os workflows de backup uma ou duas vezes por semana, pois APIs expiram (#F363).
- **Segurança**: repositório de backup sempre privado; um OAuth App por cliente; auditoria para cobrir webhook sem autenticação e sem filtro (#F349, #F359).
- **Log verbose** ao pedir ajuda ou quando o n8n não sobe (#F344).
- **Aumentar memória** primeiro, é o problema mais comum e o mais fácil de resolver; limite de payload padrão de 16 MB (#F345).
- **Versão do Docker**: SMTP, log, pruning e timezone são variáveis de ambiente nos três serviços (editor, webhook e worker) (#F343, #F351).

## 4. Ideias aplicadas ao Marcos Paulo

1. **Webhook dedicado para o pico da live.** Gatilho: início da live com muitas notificações de webhook (inscrição, entrada na sala, compra). Passos: criar um serviço de webhook separado (prefixo de rota) com 3–5 réplicas só para a live e deixar o webhook global para o restante. Resultado: o pico da live não derruba o recebimento de leads do dia a dia. (#F335)
2. **Concorrência alta no worker durante disparos.** Gatilho: janela de disparo (18h30/19h30). Passos: subir a concorrência do worker (ex.: 10 → 40) e o limite de CPU/RAM na mesma proporção; voltar ao normal depois. Resultado: a fila de envios (Infobip, e-mail) esvazia mais rápido sem comprar outra máquina. (#F337, #F338)
3. **Resposta síncrona isolada para o CRM/planilha.** Gatilho: uma página ou um painel chama um endpoint do n8n que responde dados (contagem de leads, status). Passos: usar Respond to Webhook em serviço dedicado, nunca no webhook global. Resultado: a API de consulta não prende as conexões que recebem leads. (#F336)
4. **Alerta de falha em disparo (Error Workflow).** Gatilho: qualquer workflow de lançamento falha. Passos: configurar um Error Workflow global que envia mensagem ao WhatsApp do Marcos Paulo com o nome do workflow e o erro. Resultado: saber na hora que um template da Infobip ou a ponte com o ActiveCampaign quebrou. (#F372, #F378)
5. **Backup versionado dos workflows de lançamento.** Gatilho: Schedule de hora em hora. Passos: instalar os dois workflows de backup, repositório privado `backup-n8n-<cliente>` e só enviar o que mudou. Resultado: voltar uma versão de um fluxo da live em um clique e ter o histórico de quem mexeu. (#F360–F364)
6. **Pacote "saúde da instalação" como serviço.** Gatilho: toda semana. Passos: chamar o `n8n audit` (ou a API) → montar relatório com webhooks sem autenticação e configurações → enviar por e-mail ao cliente (Grupo Participa). Resultado: item de recorrência vendável. (#F349)
7. **Webhooks com autenticação e filtro.** Gatilho: cada webhook novo (Hotmart, Infobip, SendFlow, CRM). Passos: header de autenticação + node Filter validando campos obrigatórios antes de qualquer ação. Resultado: passa na auditoria e evita lixo entrando no CRM. (#F349, #F376)
8. **Pin data para economizar nos testes.** Gatilho: montar um fluxo novo com OpenAI ou validação de contato. Passos: rodar uma vez, fixar a saída e o payload do webhook de exemplo, e desenvolver o resto sem novas chamadas. Resultado: menos custo de tokens/API e testes sem criar lead real. (#F375)
9. **Um workflow por tarefa no pós-live.** Gatilho: lead entra na lista. Passos: workflow A cria o contato no ActiveCampaign, workflow B grava na planilha/CRM, workflow C envia a mensagem de boas-vindas (via API). Resultado: se o C falhar, A e B já aconteceram e o retry é isolado. (#F376, #F377)
10. **Lotes e fila para disparos grandes.** Gatilho: lista com milhares de contatos. Passos: Loop Over Items em lotes (ex.: 200), Wait entre lotes, cada lote como execução separada via sub-workflow. Resultado: respeita limites de taxa da API e uma falha não perde o resto. (#F345, #F377)
11. **Painel diário de execuções.** Gatilho: abertura do dia. Passos: filtro "failed" em All Executions + Retry nas falhas dos fluxos de lançamento; opcionalmente um fluxo que lista execuções com erro pela API e resume. Resultado: rotina de 5 minutos que garante que nada parou em silêncio. (#F378)
12. **Biblioteca de templates exportados.** Gatilho: novo lançamento ou cliente. Passos: exportar JSON dos fluxos prontos (captação, boas-vindas, lembrete 1h antes, replay) e importar na instalação nova. Resultado: lançamento novo sai em horas. (#F371)
13. **Timeout em fluxos de live.** Gatilho: qualquer workflow publicado. Passos: definir timeout de 5–10 min para fluxos que normalmente rodam em segundos. Resultado: loops infinitos não consomem o worker na hora do pico. (#F372)
14. **Fuso horário por workflow.** Gatilho: agendamentos para um público de outro fuso. Passos: definir o timezone do workflow separado do padrão da instalação. Resultado: lembretes saem na hora certa no fuso do aluno. (#F372)

## 5. Limites e pegadinhas

- **Respond to Webhook é o "campeão de afogamento"**: segura a conexão até o worker terminar; sem worker ou com fluxo lento, trava o webhook e rejeita novas requisições (#F336).
- **Escalar custa recurso**: cada réplica soma ~120 MB e 1% de CPU parada; duas réplicas de 1 CPU podem gastar mais que uma de 2 CPU (#F334, #F337).
- **Concorrência do worker vale por réplica** e sobrepõe o paralelismo do trigger (#F337, #F338).
- **Sem multiusuário compartilhado** na versão gratuita; cada usuário tem seu silo. Convite exige SMTP, e provedores de VPS bloqueiam SMTP (porta 587 exige liberação) (#F350, #F351).
- **`user-management:reset` apaga todos os usuários**; use só com um usuário e sem SMTP (#F348).
- **No container n8n não há `bash`**; use `sh` (#F346).
- **Downgrade não é garantido**: confiável apenas em patch; mudou o minor ou major, pode não voltar (#F341). Atualizar na ordem editor → worker → webhook (#F342).
- **Betas e nightly não são para produção**; imagens ARM só nas versões oficiais (#F342).
- **Migrations demoram**: atualize primeiro o editor, porque o worker e o webhook fora do ar afetam o cliente (#F342).
- **Limpeza**: pruning por idade e por contagem (o que vier primeiro); com 10 mil execuções por dia, o histórico de 14 dias nunca se completa. Valor muito pequeno (ex.: 100) tira a amostra de depuração (#F343).
- **Node Wait exige "salvar progresso" ligado**, senão o workflow não retoma (#F343, #F372).
- **Memória**: JSON grande (limite padrão de 16 MB), binários, workflows enormes, node Code/Function e execução manual aumentam o consumo (#F345).
- **Credenciais exportadas em texto plano**: o repositório tem que ser privado e o acesso restrito; a API do GitHub OAuth pode expirar se ficar sem uso (60 dias a 1 ano, segundo a aula; fonte do prazo duvidosa) (#F358, #F361).
- **Backup de workflow não é backup completo** (não cobre usuários e configurações) (#F365).
- **Execução de 2 s de espera por item** nos fluxos de backup para não estourar a taxa da API do GitHub (#F361).
- **Multi-branch**: um erro em um ramo para os outros; o loop padrão do n8n também para tudo se um item falhar (#F376, #F377).
- **Editor x produção**: o editor divide o processamento com o navegador; fluxo que roda no teste pode falhar no servidor fraco, e o contrário também (#F377).
- **Fluxos sem trigger ativável**: o node Manual não permite publicar o workflow em produção (#F378).
- **Licença**: não revender o n8n como SaaS nem fazer white label; cobrar serviço, não o software. A revenda Cloud existe, mas está pausada (#F367).
- **Pastas de workflows ainda não existiam** na gravação (versão 1.29); a aula pede nomes claros (#F369). Pode ter mudado.
- **(duvidoso)** Afirmações do tipo "o Activepieces não é tão flexível na escala" e "motor v0 será removido" são opiniões/previsões do professor, sem fonte (#F332, #F373).
