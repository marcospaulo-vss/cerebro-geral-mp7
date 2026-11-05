---
tipo: guia
atualizado: 2026-11-05
---

# Que cérebro usar em cada trabalho de automação

Voltar: [[automacao/CONTEXT]].

Esta nota diz qual cérebro abrir, o cuidado de cada tarefa e o que já saiu do papel. Para achar um passo pronto de servidor, n8n ou Mautic, use a [[cerebros_referencias/Luiz_Eduardo_Promovaweb/CONSULTA_RAPIDA|consulta rápida do Promovaweb]].

## Por tarefa

| Tarefa | Cérebro | Framework | Cuidado |
|---|---|---|---|
| Criar skill | Bruno | [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes#Passo a passo para criar uma skill\|03 Skills]] | A descrição diz quando não usar. Teste em sessão nova |
| Criar hook | Bruno | [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes#Passo a passo para criar um hook\|04 Hooks]] | Quem edita é o Marcos. Teste com JSON de exemplo antes de ligar |
| Criar MCP | Bruno | [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp#O que é: MCP\|05 MCP]] | Veja antes se há oficial ou CLI. Comece só com leitura |
| Criar agente | Bruno | [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp#Quando usar\|05 Agentes]] | Sequência fixa é workflow, não agente. Ferramenta mínima e modelo declarado |
| Escrever spec | Bruno | [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development#Passo a passo (o método que ele repete nos projetos de F49 e F50)\|06 Spec]] | Para agente ou skill, cinco linhas bastam. Critério de pronto vem antes do código |
| n8n que não perde dado | Promovaweb | [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq#2. As peças que garantem a entrega\|03 n8n]] | Error Workflow só avisa, não refaz. Sem RabbitMQ, a fila é Data Table ou aba com status |
| Stack de VPS | Promovaweb | [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/01-infraestrutura-vps-e-docker-swarm#5. A ordem de subir qualquer aplicação\|01 VPS]] · [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/02-stack-martech-open-source#3. SaaS ou self-host\|02 SaaS ou próprio]] | Decida o custo antes: são 12 ou 13 serviços para manter. Versões de 2024. Nada do curso se executa sem ler |
| Evolution e Chatwoot | Promovaweb | [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/04-whatsapp-evolution-typebot-chatwoot#6. Para o Marcos Paulo\|04 WhatsApp]] | QR Code é não oficial, e o [[cerebros_referencias/Bruno_Bracaioli/frameworks/10-mensageria-meta-e-whatsapp#O que é\|Bruno veta]]. Disparo em massa fica na Infobip |
| Mautic | Promovaweb | [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/05-mautic-automacao-de-marketing#7. Levando para o ActiveCampaign (conferência nossa, não do curso)\|05 Mautic no AC]] | A casa usa ActiveCampaign. Leve o padrão, não a ferramenta. Gravado em Mautic 3 e 4 |
| Classificar ou rotear sem gerar texto | Jev | [[cerebros_referencias/Jev_TypeSafe/frameworks/01-quando-usar-jev#Teste rápido (responda em ordem)\|01 Quando usar]] · [[cerebros_referencias/Jev_TypeSafe/frameworks/04-confianca-e-limiares#A política de três faixas\|04 Três faixas]] | Se regex resolve, use regex. Rende menos em português. A TypeSafe guarda os dados: nunca nome e telefone |
| Planilha | Matheus | [[cerebros_referencias/Matheus_do_Excel/CONSULTA_RAPIDA#Contar, somar e fazer média com critério\|Fórmulas]] · [[cerebros_referencias/Matheus_do_Excel/EXCEL_X_SHEETS#Funções\|Excel x Sheets]] · [[automacao/planilha-local/README#Uso\|ponte]] | O curso é de Excel; o Sheets foi conferido por nós. Aba que o [[mensageria/n8n-mensageria#Planilhas alimentadas pelo n8n\|n8n regrava]] não se edita à mão |
| Custo e sessão | Bruno | [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo#Passo a passo: higiene de sessão\|08 Sessão]] · [[cerebros_referencias/Bruno_Bracaioli/frameworks/01-arquitetura-e-fundamentos#Escolha de modelo\|01 Modelo]] | Grave notas antes de compactar. O marco de 200 mil tokens é fala dele (duvidoso) |

As regras "se isso, então aquilo" de cada um estão nas Decisões: [[cerebros_referencias/Bruno_Bracaioli/MAPA_MENTAL#Decisões|Bruno]], [[cerebros_referencias/Luiz_Eduardo_Promovaweb/MAPA_MENTAL#Decisões|Promovaweb]], [[cerebros_referencias/Jev_TypeSafe/MAPA_MENTAL#Decisões|Jev]] e [[cerebros_referencias/Matheus_do_Excel/MAPA_MENTAL#Decisões|Matheus]].

Tudo que envia, grava fora ou gasta passa antes pelo [[cerebros_referencias/Bruno_Bracaioli/frameworks/11-operacao-autonoma-e-gate-humano#Passo a passo: desenhar uma ação com gate humano|gate humano]].

## O que já está aplicado

Conferido no repositório e em `~/.claude/` em 05/11/2026. O n8n não foi aberto: o que vem dele está como registrado nas notas.

**Aplicado**

| Peça | Prova |
|---|---|
| Travas de segredo, CPF, celular e `empresa/` | `.claude/hooks/guard.js`, `.claude/settings.json` e `.claude/README.md` |
| Texto de terceiro tratado como dado | `.claude/hooks/dado-nao-instrucao.js` |
| Ponte de planilha | [[automacao/planilha-local/README]] |
| Fluxos e painéis no n8n: onboarding, painel de API, quem tocou em Sair, atualização da PB-CLAUDEMP7 | Registrados nas [[projetos/grupo-participa/elaine/atm-27-2026-10/notas\|notas do ATM da Elaine]] e nas [[projetos/grupo-participa/elaine/pb-2026-11/notas\|notas do PB]] |
| Cliques por peça, somados (Switchy, n8n e fórmula) | `projetos/grupo-participa/elaine/atm-27-2026-10/pecas/fonte/disparo/formulas_cliques.py` |
| Skills de mensageria e de estratégia | `.claude/skills/` e `~/.claude/skills/` |

**Em parte**

| Peça | O que falta |
|---|---|
| Permissão `ask` | Lista `mcp__claude_ai_Send_Flow__*` e `mcp__claude_ai_ActiveCampaign__*`. Os conectores de agora se chamam `mcp__sendflow__*`, `mcp__claude_ai_Sendflow__*` e `mcp__activecampaign__*`. Os nomes não batem, então a regra não se aplica a eles |
| Skills `arquiteto-*` | Seguem três, e a de hooks ainda roda `npx prettier` em `.md` |
| Atalho em `~/.claude/skills/` | Faltam `registrar-pessoa`, `registro-disparo-api` e as três `arquiteto-*` |
| [[automacao/diario\|Diário]] | Última linha é de 20/10; a ponte e o rastreio vieram depois sem registro |
| Sair e opt-out | Tabela por evento no ATM da Elaine; não há fluxo único |
| [[automacao/rastreio-de-cliques/README\|Rastreio de cliques]] | O cabeçalho diz "nada construído", mas o agregado já roda. Falta o clique por pessoa |

**Não aplicado**

- Agentes: `.claude/agents/` não existe. Sem `revisor-de-disparo`.
- `fechar-sessao`, hook Stop e `.claude/rules/`.
- "Não use" na descrição das skills: nenhuma tem.
- `ask` para `git push`, e proteção de `~/.config/` no `guard.js` e no `deny`. As chaves dos serviços moram lá.
- Jev: nenhuma chave, nenhum fluxo, nenhum teste.
- Alarme de falha do n8n: só desenho em [[mensageria/onboarding-whatsapp-n8n]].
- VPS própria, Evolution, Chatwoot e Mautic: só citados em notas de referência.

## As 5 próximas aplicações

A ordem é julgamento meu, sem medida: risco evitado primeiro, depois dinheiro e tempo. Cada passo que muda sistema real pede o ok do Marcos.

1. **Consertar as travas.** Hoje uma escrita no SendFlow ou no ActiveCampaign não tem regra `ask` que valha: depende do modo da sessão. Base: [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites#Passo a passo: revisão de segurança de um projeto|Bruno 09]].
   - **Próximo passo:** listar as ferramentas de escrita dos conectores atuais e montar o diff de `settings.json` e `guard.js`, com `git push` e `~/.config/`. O Marcos lê, cola e testa com JSON de exemplo.
2. **Alarme de falha no n8n.** Hoje o erro aparece no resultado, tarde. Base: [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp#F. Operação e segurança|F1 do dossiê]].
   - **Próximo passo:** criar um Error Workflow com aviso no celular, ligar num fluxo de teste que falha de propósito e, com o aviso chegando, ligar nos fluxos ativos do evento.
3. **Porteiro antes do disparo.** A lista e o envio são refeitos por projeto: `lista.py` e `envia.py` na Elaine, sete `envia-*` no PB. Base: [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp#B. Disparo que não perde lead nem queima número|B2 e B3 do dossiê]] e [[mensageria/fluxo-de-disparo#Modo simular e modo teste|modo simular]].
   - **Próximo passo:** comparar esses scripts e escrever a mini-spec no diário de uma peça única que para se o template não é Utilidade, se há inscrito na lista ou se o link não bate com o público, e mostra "receberiam: N".
4. **Agente `revisor-de-disparo`.** Quem escreve não aprova, e as [[mensageria/aplicacao-ladeira-erico#A casa decide|regras da casa]] são fáceis de conferir. Base: [[cerebros_referencias/Bruno_Bracaioli/modelo-bruno-x-cerebro-mp7#5.2 Agentes|modelo do Bruno]].
   - **Próximo passo:** criar `.claude/agents/revisor-de-disparo.md` só com leitura e testar em sessão nova em cinco peças antigas de `copy/api/`, com uma que traga "aula" de propósito.
5. **Jev em sombra nas respostas ao disparo.** É o primeiro caso do roteiro e não envia nada, então o erro não custa. Base: [[cerebros_referencias/Jev_TypeSafe/aplicacao-mp7#Como começar (roteiro de uma tarde)|roteiro do Jev]].
   - **Próximo passo:** montar, fora do repositório, de 100 a 200 respostas anonimizadas com o rótulo do Marcos, rodar sem agir e anotar acerto e custo por mil.

As demais pendências seguem em [[automacao/CONTEXT#Pendências|pendências da automação]], como `fechar-sessao` e juntar as `arquiteto-*`.
