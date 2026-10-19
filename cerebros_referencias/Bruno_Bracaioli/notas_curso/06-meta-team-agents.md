---
tipo: nota
curso: claude-code-architect
modulo: "Módulo 6 Meta Team Agents (F50)"
atualizado: 2026-10-19
---

# Módulo 6: Meta Team Agents (F50)

Mapa: [[cerebros_referencias/Bruno_Bracaioli/notas_curso/00-mapa-das-aulas|00-mapa-das-aulas]]. Índice bruto: [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|índice do curso]]. Framework derivado: [[cerebros_referencias/Bruno_Bracaioli/frameworks/07-meta-team-agents-trafego|07-meta-team-agents-trafego]].

Leitura: transcrição inteira (77,8 min). O nome do arquivo veio truncado ("01CONS~1"); pelo conteúdo, é a conexão do Meta Ads MCP seguida da construção de uma "agência de tráfego 100% automática". Partes foram cortadas na edição, a URL do conector não aparece, e a aula termina com o cron sem funcionar ("versão 2"). Nenhum comando, link ou repositório do curso foi executado ou aberto.

## Visão do módulo

- **O que se aproveita:** workflow x agente; criar em PAUSE; gate para ação com efeito financeiro; regras explícitas com teto; menor privilégio em OAuth e deploy; nunca colar `.env` no chat; sessão nova depois de conectar MCP.
- **O que não se adota:** tirar a trava de gasto para o fluxo ficar "100% automático", "Sempre permitir" em tools que mexem em campanha, tirar o `deny` do `.env` e do `git push`, delegar regra de orçamento a "boas práticas que o Claude sabe".
- A versão anterior desta nota falava em agentes "estrategista, copywriter e gestor" e em instalar um `meta-ads-mcp`: não é o que a aula mostra. A conexão é por conector personalizado no Claude Desktop, e o pipeline é scraping, imagem, copy e montagem da campanha.
- Para o Grupo Participa, operar conta de anúncio é decisão da casa (`empresa/`), não do Marcos sozinho.

---

### F50: Meta Ads MCP e agência de tráfego com agentes

**1. O que é MCP e o template pago (00:00 a 08:12)**
- MCP: client no Claude Code ou no app; server no fornecedor, com tools e descrições.
- Pitch do "Claude Code Bootstrap Pro" (produto pago, oferecido como order bump). A estrutura vale só como checklist de um `.claude/` maduro:
```text
.claude/
  agent-memory/   # memória por agente
  agents/         # code-reviewer, test-runner, threat-modeler
  commands/       # deploy, commit
  hooks/          # segurança, lembrar docs, bloquear segredo no commit
  output-styles/  # formato dos documentos gerados
  rules/          # como criar agente, estilo de código
  workflows/      # commit, teste de segurança
  skills/         # commit, debug, frontend design, review, security scan, spec docs, vertical slice
  settings.json   # comentado
docs/             # onde salvar cada tipo de documento
CLAUDE.md         # agnóstico de stack
.gitignore        # já cobre arquivos sensíveis
```
(síntese da fala, não é arquivo aberto)
- Comportamento do template visto depois: antes de commit ou deploy, confere `.env`, `.gitignore` e pendências de segurança.

**2. Conectar o Meta Ads MCP pelo Claude Desktop (08:12 a 15:50)**
- Segundo ele, a Meta só aceita requisição vinda da infraestrutura da Anthropic (ou da OpenAI); pelo terminal local dava "você não tem permissão". Por isso conectou pelo Desktop.

Passo a passo (reconstruído da fala, conferir na documentação atual da Anthropic e da Meta):
1. Instalar o Claude Desktop e fazer login.
2. **Customize > Connectors > adicionar conector personalizado.**
3. Nome "Meta Ads MCP"; URL do servidor da Meta (não aparece na transcrição; pegar na documentação oficial). Sem espaço antes ou depois da URL.
4. **Vincular:** abre o OAuth da Meta no navegador; escolher as contas de anúncio e conferir as permissões; salvar.
5. Testar com uma pergunta de leitura ("quais Business Managers temos acesso?").

Segundo teste, prompt quase literal:
```text
Vamos utilizar a conta <conta>. Monte um prompt default para testarmos a criação de
campanha de tráfego. Use valores e configurações básicas para teste. Crie a campanha
em PAUSE. Use a imagem que anexei. Destino: <URL do site>. Orçamento: R$ 20.
Qualquer informação que eu não dei, decida você por default.
```
- A campanha foi criada pausada; a imagem falhou ("o MCP não permite upload de imagem, provavelmente só URL pública").
- Ele copiou essa conversa como "background" para a sessão do projeto.

**3. Prompt de arranque do projeto (15:50 a 23:50)** (reconstrução quase literal)
```text
Vamos criar uma agência de agentes gestores de tráfego usando o MCP da Meta Ads.
Já testei e o MCP está funcionando.
Stack: front-end e back-end em TypeScript. Back-end Python apenas se necessário.
Em PROD: Supabase e Vercel. Vercel como server e como cron de ações agendadas.
Upstash para cache. Tudo free tier.
Foco agora: criação, monitoramento e edição de campanhas no Meta Ads.
[cola a conversa da outra sessão como referência]
O MCP não aceita imagem ou vídeo sem ser link: usar Cloudflare R2 ou Supabase Storage.
Monte o Spec-Driven Development em formato step by step.
Precisamos definir e criar: scripts de criação de campanhas, cron de monitoramento de
performance, server para webhooks etc. Deixo com você.
```
- No Desktop não se digita `ultrathink`: escolhe-se modo de planejamento e esforço máximo no seletor.

**4. Supabase e sessão nova (23:50 a 33:40)**
- Contas: GitHub (repositório privado), Vercel (servidor e cron), Supabase (banco).
- Credenciais do Supabase copiadas para o `.env` (valores omitidos; nomes deduzidos, ele não leu o arquivo):
```dotenv
SUPABASE_URL=...
SUPABASE_ANON_KEY=...          # pública
SUPABASE_SERVICE_ROLE_KEY=...  # SECRETA: acesso total ao banco
```
- **Depois de conectar um MCP, a sessão atual não o enxerga: abrir sessão nova.** Handoff que ele usou:
```text
Estamos desenvolvendo nossa agência de agentes de tráfego pago. Analise as memórias.
Abaixo está um trecho da nossa última conversa [cola]. Tive que iniciar uma nova
sessão para você pegar o MCP do Supabase. Faça os comandos via MCP do Supabase ou,
se não conseguir, use comandos bash (endpoint + autenticação).
```
- Rodou com esforço máximo e aprovação automática, sem plan mode, "porque o plano já existe". Criou as tabelas e fez smoke test.

**5. `.env` e permissões (33:40 a 41:20)**
- O Claude pediu o conteúdo do `.env.local`. Ele: "nunca cole o conteúdo do `.env` dentro da conversa".
- O template nega leitura do `.env` por padrão:
```json
{
  "permissions": {
    "deny": ["Read(./.env)", "Read(./.env.*)"]
  }
}
```
(reconstruído da fala, conferir sintaxe na documentação atual)

**6. Pipeline, workflow x agente, autocorreção e gate financeiro (41:20 a 56:10)**
- Pipeline sequencial: link do produto -> scraping -> agente de imagem -> agente de copy -> agente que monta campanha, conjunto e anúncio via MCP.
- **Workflow x agente** (o conceito mais sólido da aula): agente quando o input é livre e pede criatividade e linguagem natural; workflow quando o passo e o input são fixos e se quer controle total da entrada e da saída. Na maioria dos casos, os dois: o workflow orquestra A -> B -> C e cada passo é um agente.
- **Autocorreção:** no erro de API, o agente lê a documentação, ajusta e tenta de novo, com limite de tentativas (ele chutou "25 ou 30 ciclos", duvidoso).
- **`/btw`** para pedir um commit em paralelo; usa o mesmo contexto, então mudança de settings não vale ali.
- **Permissões do git:** tirar `git push` do `deny` não bastou; foi preciso pôr no `allow` e reiniciar a sessão.
- **Gate financeiro do template:** "campanha criada em PAUSE, sem gasto; o gate só bloqueou o ad set por ação financeira live".
- Diagnóstico de saída ruim: perguntar "qual modelo e qual prompt o script usou?". O agente tinha "redigido à mão, desviando do template"; o conserto foi um subagente só para montar o prompt de imagem.

**7. Lapidar com exemplos (56:10 a 1:02:30)**
- Exemplos salvos no projeto com nome descritivo (`ads-1x1-example`, `ads-9x16-example`): "a IA é inteligente, mas não é vidente".
- **Sub-spec de ajuste** (spec filho), quase literal:
```text
Atualize o spec com o que fizemos até agora e crie um sub-spec de ajuste:
- trocar a página/conta do Instagram usada para <página correta>;
- criar subagent que cria o prompt de imagem com base no scraping do site,
  usando as imagens de exemplo da pasta;
- corrigir: subiu apenas a imagem 1:1; enviar também 9:16 para stories e demais posicionamentos.
```

**8. Cron de monitoramento: "MCP só vive dentro da sessão do Claude" (1:02:30 a 1:13:35)**
- Restrição levantada pelo Claude: cron na Vercel não chama o MCP. Caminhos: (A) cron chamando a Graph API direto; (B) agendar o próprio Claude Code (exige Claude rodando numa máquina); (C) variação. Ele escolheu B.
- Ideias da resposta do Claude: retomar sessão fixa (`claude --resume <id>`, conferir), prompt caching com TTL maior para baratear execução repetida, frequência baixa basta, e monitor da última execução com alerta após duas falhas seguidas.
- Ponto frágil apontado pelo próprio Claude: a CLI na VM fica logada com a assinatura, e o login expira.
- No fim, o MCP da Meta funcionou pela CLI depois da conexão inicial pelo Desktop (um teste só, duvidoso). Fica para a "versão 2".

**9. Deploy na Vercel e regras de otimização (1:13:35 a 1:17:48)**
- Import do GitHub dando acesso **só ao repositório do projeto** ("nunca dou permissão para todos").
- Variáveis de ambiente coladas no painel do provedor, com as sigilosas marcadas como sensíveis.
- Regras de otimização ditas por ele: "aumentar no máximo 30%"; métricas de corte "CPC abaixo de 0,5 e CTR acima de 2,5" ("não lembro", duvidoso).

**Números (duvidoso):** data de lançamento do MCP da Meta ("dia 29"); "55 contas de anúncio, 30 BMs" (dele); 25 a 30 ciclos de autocorreção; métricas de CPC e CTR; restrição de origem por IP (relato de um dia, pode ter mudado).

**Não adotar:**
- **Tirar o gate financeiro** "para o fluxo funcionar" e ficar "100% automático": com autocorreção de 25 a 30 tentativas sobre uma tool que cria anúncio, vira gasto e campanha duplicada.
- **"Sempre permitir"** em tools que criam, editam ou mexem em orçamento. Só faz sentido em tool de leitura.
- **Tirar o `deny` do `.env`** para o Claude ler: expõe todas as chaves ao contexto, logs e commits.
- **Liberar `git push`** sem trava (ele mesmo diz que manter é a melhor prática).
- **"Claude, baseie-se nas melhores práticas de mercado"** para decidir orçamento: tira do humano a responsabilidade pelo gasto.
- **Login de assinatura do Claude numa VM** para automação contínua: conferir os termos de uso e preferir API key ou Agent SDK em produção.
- Escolher todas as contas no OAuth: menor privilégio, só a conta necessária.

**Uso no cérebro do Marcos / Comercial:**
- **Gate de envio:** o equivalente ao gate financeiro no Comercial é `comercial_enviar_whatsapp`, `comercial_mover_etapa` e criar negócio. Colocar em `permissions.ask` (ou hook PreToolUse), reforçando a regra do MCP (mostrar texto, número e destinatário e só enviar com o sim). Os agentes `comercial-*` continuam sem a tool de envio na frontmatter.
- **Workflow x agente no Comercial:** atividades do dia, negócios sem próximo passo e resumo de funil são workflow (script ou skill fixa); ler conversa e sugerir resposta a objeção é agente (`comercial-atendimento`); `comercial-reuniao` é workflow com passos de agente.
- **Regras explícitas com teto:** "follow-up só sugerido; no máximo 1 por dia por lead; nunca fora da janela de 24 h sem template".
- **Rotina agendada só de leitura** (`comercial_sem_proximo_passo`, `comercial_atividades_do_dia`) com resumo no Slack para o Marcos, monitor da última execução e alerta após duas falhas.
- **Sessão nova ao adicionar MCP**, com handoff curto: o que estava fazendo, o que falta, onde está o plano.
- **Exemplos com nome descritivo** (`objecao-preco-exemplo-bom.md`) e **sub-spec de ajuste** como seção "ajustes" no próprio agente.
- Se a casa quiser, um **conector Meta só de leitura** (insights) cruzaria origem de lead com custo no CRM. Decisão de `empresa/`.

**Cuidado:**
- `service_role` do Supabase ignora as regras de segurança do banco: nunca no front, no chat ou no git.
- Aprovação automática + esforço máximo numa sessão com MCP de banco cria e apaga tabela sem perguntar: só em projeto descartável.
- Campanha criada por automação segue as políticas de anúncio da Meta (serviços financeiros e jurídicos podem ter restrição).
- Pasta de exemplos com print de conversa real de lead fere o CLAUDE.md: só exemplos anonimizados ou escritos à mão.
- Rosto de pessoa real em anúncio só com autorização.
- Free tier tem limites (projeto parado dorme): não serve para nada de que o Comercial dependa em tempo real.

Fonte: [transcrição F50](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F50_52.md)
