---
tipo: nota
curso: claude-code-architect
tema: agência de tráfego com agentes e Meta Ads MCP, conector no Desktop, campanha em pausa, gate financeiro, pipeline, cron e sessão do Claude, regras com teto, deploy
atualizado: 2026-10-19
---

# 07. Meta Team Agents: agência de tráfego com agentes

O projeto bônus do curso: uma "agência de tráfego 100% automática" que cria, monitora e edita campanhas no Meta Ads por agentes. A promessa de "100% automática" é marketing (duvidoso); a aula termina com o cron sem funcionar ("provavelmente vai ter uma versão 2"). O que vale é o desenho e as travas. Onde está o resto:

- Princípio geral de trava em ação com efeito real, limite de gasto e menor privilégio: [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]].
- Workflow x agente e autocorreção com teto: [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp]].
- Prompt de arranque e sub-spec de ajuste: [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development]].

## O que é

- **Meta Ads MCP oficial, com restrição de origem (F02, F50).** Segundo ele, a Meta só aceitava requisição vinda da infraestrutura da Anthropic ou da OpenAI. Pelo terminal local, bloqueava. Por isso a conexão inicial é feita no Claude Desktop ou no claude.ai, como conector personalizado. No fim de F50, depois da conexão pelo Desktop, o MCP funcionou também pela CLI (um teste só, duvidoso). Conferir na documentação atual da Meta.
- **Caminho oficial x "gambiarra" (F02).** Oficial: virar tech provider da Meta (app aprovado para o uso). Atalho dele: uma VM com sessão do Claude autorizada na própria conta, disparada por script, "como se fosse eu". Ele mesmo chama de gambiarra. Existem também APIs "contrabandeadas" (não oficiais), que quebram a cada bloqueio.
- **Pipeline (F50):**

```text
1. comando com o link do produto ou site
2. scraping do site
3. agente gerador de imagem (API de imagem da OpenAI)
4. agente de copy do anúncio (a partir do scraping)
5. agente que monta campanha, conjunto e anúncio e "ativa" no Meta Ads via MCP
```

  O workflow garante a ordem; cada passo é um agente.
- **Criar em PAUSE e gate financeiro (F50).** O teste cria a campanha pausada, com orçamento baixo. O template dele tem uma trava que bloqueia criar ou ativar o que gasta dinheiro "live" sem autorização ("o gate só bloqueou o ad set por ação financeira live"). Ele pretendia tirar a trava para o fluxo rodar sozinho: é o ponto de maior risco da aula (ver "conselhos a não adotar" em 09).
- **Cron x MCP (F50).** O Claude registrou num ADR: o MCP só funciona dentro de uma sessão do Claude, então um cron na Vercel não chama o MCP. Três caminhos: (A) cron chamando a Graph API direto, sem MCP; (B) agendar o próprio Claude Code, que precisa estar instalado e logado numa máquina; (C) variação. Ele escolheu B.
- **Sessão persistente para rotina (resposta do Claude na tela, F50):** retomar uma sessão fixa por id; prompt caching com TTL estendido de 1 hora para baratear execuções repetidas; frequência menor ("a cada 15 min não precisa, pode ser a cada três dias"); monitor da última execução com alerta após duas falhas seguidas. Ponto frágil: a CLI logada com login de assinatura numa VM expira e ninguém renova; para produção, o próprio Claude indicou API key ou Agent SDK.
- **Regras de otimização com teto (F50).** Exemplo dele: "CTR bom há 3 dias, pode aumentar o orçamento em 30%; o padrão é aumentar no máximo 30%". Os limiares de CPC e CTR que ele cita, ele mesmo diz "não lembro" (duvidoso). A alternativa "baseie-se nas melhores práticas que o Claude sabe" tira do humano a responsabilidade pelo gasto.

## Passo a passo (reconstruído da fala, conferir na documentação atual da Anthropic e da Meta)

**Conectar o Meta Ads MCP no Claude Desktop (F50):**

```text
1. Claude Desktop > Customize > Connectors > adicionar conector personalizado
2. Nome: "Meta Ads MCP". URL: a do servidor oficial da Meta (não aparece na gravação;
   pegar na documentação da Meta). Sem espaço antes ou depois da URL.
3. Vincular: abre o OAuth da Meta. Escolher SÓ a conta de anúncio necessária e conferir as
   permissões (catálogo de contas, estatísticas). Salvar.
4. Em cada tool: "sempre permitir" só nas de leitura. Escrita fica com aprovação.
5. Teste de leitura: "quais Business Managers temos acesso?"
```

**Teste de criação (prompt quase literal, F50):**

```text
Vamos utilizar a conta <conta>. Monte um prompt default para testarmos a criação de
campanha de tráfego. Use valores e configurações básicas para teste. Crie a campanha
em PAUSE. Use a imagem que anexei. Destino: <URL>. Orçamento: <valor baixo>.
Qualquer informação que eu não dei, decida você por default.
```

Resultado: campanha criada pausada; a imagem falhou porque o MCP aceitava só URL pública. Solução dele: guardar imagem e vídeo em bucket (Cloudflare R2 ou Supabase Storage) e passar o link.

**Infra do projeto (F50):** três contas (GitHub, Vercel, Supabase). Supabase: copiar URL e chaves para o `.env` (a `service_role` é secreta e ignora as regras do banco). MCP do Supabase: colar a URL na conversa e abrir sessão nova para carregar. Repo no GitHub **privado**. Vercel: importar do GitHub dando acesso **só ao repo do projeto**; colar as variáveis no painel e marcar as sigilosas como sensíveis.

## Quando usar

- Leitura de desempenho (insights) por MCP para relatório e alerta: uso razoável.
- Rascunho de campanha em PAUSE para revisão do gestor humano: uso razoável.
- Criar, ativar ou mexer em orçamento sem humano: não, salvo regra escrita, teto, conta de teste e trava ligada.

## Erros comuns

- "Sempre permitir" em tool que cria campanha ou mexe em orçamento: é dinheiro real.
- Conectar todas as contas de anúncio no OAuth (ele tinha dezenas, de clientes).
- Loop de autocorreção sobre tool que cria anúncio: gasto e campanhas duplicadas.
- Deixar o Claude definir a regra de orçamento "pelas melhores práticas".
- Login de assinatura numa VM como base de produção.
- Campanha automática sem olhar política de anúncios (categorias especiais, alegações, uso de imagem de pessoa).

## Uso no cérebro do Marcos / Comercial

- O Marcos não cria campanha; o tráfego é da casa. Nada deste framework é para aplicar direto.
- **Leitura cruzada (ideia para a casa, não para ele sozinho):** um conector Meta só de insights permitiria responder "de que campanha vem o lead que fecha" cruzando com o CRM. Decisão de `empresa/`, não do cérebro pessoal.
- **O espelho no Comercial é o "gate de envio":** o que gasta dinheiro no tráfego equivale, no Comercial, ao que fala com o lead ou muda o CRM. Já existe: `ask` no `.claude/settings.json` para envio de WhatsApp, mover etapa, criar negócio e demais escritas, e agentes só de leitura.
- **Regra explícita com teto** vale para qualquer automação que age: ação permitida, limite e condição. Exemplo no Comercial: "follow-up só sugerido; no máximo 1 por dia por lead; fora da janela de 24 h, só template aprovado" (conferir com o playbook do CRM e [[comercial/regras-comuns]]).
- **Rotina agendada só de leitura** (caminho B dele, com alerta de falha) é a base da ideia de rotina diária em [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa]].
- Dor citada por alunos: advogado e contador não sabem atrair cliente. Pode virar argumento, mas só depois de conferido no playbook (`comercial_playbook_buscar`).

## Origem por aula

- F02 (Meta Ads MCP com restrição de origem, gambiarra headless, tech provider, API não oficial): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
- F44 (o projeto bônus no mapa dos 5 projetos): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/04-arquitetura-e-projetos]]
- F50 (conector, teste em PAUSE, pipeline, gate financeiro, cron, Supabase, Vercel, regras com teto): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents]]
- Aulas da Imersão AgêncIA sobre Meta e Google Ads (F09, F14 a F17) ainda sem transcrição: [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
