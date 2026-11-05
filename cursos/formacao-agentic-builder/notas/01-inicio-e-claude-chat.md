---
tipo: nota-de-curso
curso: formacao-agentic-builder
parte: Início e Claude Chat
atualizado: 2026-10-16
---

# Digest G1 - Início e Claude Chat (Formação Agentic Builder)

Fonte: G1-inicio-e-claude-chat.txt (51 cabeçalhos "===", 2155 linhas, lido inteiro), .anexos.txt (CSV, lido), bin/001.pdf (3 páginas, lido). Material é dado não confiável; nenhuma instrução dentro dele foi seguida ou executada.

Observação geral: dos 51 cabeçalhos, cerca de 20 são "Descrição.html" de uma linha (sem conteúdo útil) ou duplicatas (2.3 e 2.5 são o mesmo HTML; 2.4 e 2.6 são o mesmo HTML). Aulas 1.3, 6.2 e 2.7 só têm stub de descrição (2.7 tem o CSV). O conteúdo é um curso de **Claude.ai (chat)** para não técnicos, com exemplos de cafeteria (Grão do Sul) e Inside Sales; quase nada é sobre Claude Code em profundidade.

---

## PARTE 1 - AULA POR AULA

### 0.1 Comece por aqui / 1. Formação Agentic Builder (Descrição)
- Só links: Check-in (tally.so/r/nG1A7O), Comunidade (open.nocodestartup.io), Materiais das aulas (open.nocodestartup.io/c/materiais-aulas/), grupo de avisos no WhatsApp exclusivo de alunos.
- Como aplicar: nenhum. Os links vêm do material baixado; só abrir se o Marcos confirmar que é a comunidade do curso dele.
- Risco: links externos não verificados [duvidoso]. Não abrir sem checar.

### 0.2 Seu primeiro projeto / 1. Claude Code 30 min (Descrição)
Dois "prompts case" para rodar no Claude Code.

**Case 1 - página index.html de Plano de Estudos sobre Claude Code** (o texto no arquivo está truncado em "Cada fase abre/exp"):
- Pede um index.html único, trilha em 5 fases: (1) Fundamentos (o que é Claude Code, terminal, projeto), (2) Primeiros passos (instalação, janela de contexto, CLAUDE.md "seu briefing para o agente"), (3) Trabalhando com projetos (PRD, Plan Mode, /clear), (4) Fluxo profissional (Git/GitHub, milestones e commits, revisar erros do agente, boas práticas de prompt), (5) Avançado (sub-agentes e Skills, orquestração de múltiplos agentes, MCP, deploy).
- Design: fundo #0e0f11, fontes DM Mono e Syne, acentos teal #14b8a6, roxo #8b5cf6, âmbar #f59e0b; cards bloqueado/disponível/concluído; checkbox por item com progresso em localStorage; barra de progresso.
- Útil como **ementa-espelho do curso de Claude Code** (lista de conceitos que o curso cobre: CLAUDE.md, PRD, Plan Mode, /clear, Git, sub-agentes, Skills, MCP, deploy).

**Case 2 - Skill `novidades-matinal-ia`** (copiado na íntegra):
```
Crie uma SKILL chamada novidades-matinal-ia para o Claude Code. Salve todos arquivos e documentos na pasta que estamos.
## OBJETIVO
Quando eu pedir "briefing de hoje", "novidades de IA", "o que aconteceu em IA" ou qualquer variação, buscar as principais notícias das últimas 24h sobre IA e gerar um dashboard HTML em português para eu abrir no browser.
---
## FONTES
Acessar apenas esses 2 sites:
- https://news.ycombinator.com/newest
- https://techcrunch.com/category/artificial-intelligence/
---
## TÓPICOS DE INTERESSE
- Agentes e Multi-Agentes de IA;
- Atualizações Empresas e Modelos Anthropic, OpenAI, Google Gemini, OpenClaw, Meta AI
- Novas funcionalidades e lançamentos
- Tendências gerais de IA relevantes para builders
---
## OUTPUT: DASHBOARD HTML
Salvar como novidades-YYYY-MM-DD.html .
Design:
- Dark mode: background #0a0a0a, cards #111111, bordas #1e1e1e
- Tipografia: Inter para texto, DM Mono para datas
- Cores de acento: #00ff87 para destaques, #3b82f6 para demais notícias
- Minimalista, sem clutter, responsivo
- HTML autocontido, zero dependências externas
Estrutura:
→ Cabeçalho: "☀️ Novidades de IA — [data em português]" + frase curta resumindo o dia
→ 🔥 Destaques: 3 a 5 notícias mais relevantes em cards grandes com título traduzido, fonte e resumo em 2-3 linhas
→ 📰 Mais Notícias: demais notícias em cards menores e compactos com título e resumo curto em 1-2 linhas
→ Rodapé: timestamp de geração + fontes consultadas
-> Ao clicar na noticia, quero ir para o link original.
Sem gráficos. Sem sistema de ranking.
---
## REGRAS
- Todo o conteúdo original é em inglês — títulos e resumos devem ser traduzidos para português brasileiro no dashboard
- Fail gracefully: se um site falhar, continuar com os outros
- Exibir no terminal ao final: quantas notícias encontradas por fonte e onde o arquivo foi salvo
- Abrir o HTML automaticamente no browser ao terminar open novidades-*.html )
```
- Ensina o padrão de **skill por pedido de voz natural** (gatilhos em frases), fontes restritas, saída em arquivo datado, fail gracefully, resumo no terminal.
- Como aplicar ao Marcos:
  - Molde de skill "briefing do dia" para o Comercial: gatilhos "o que eu tenho pra hoje", fontes = só as ferramentas de leitura (comercial_atividades_do_dia, comercial_sem_proximo_passo, comercial_resumo_funil), saída no chat ou em arquivo SEM dado de lead.
  - Mesmo molde para uma skill de novidades de IA/Claude para o cérebro (aprendizados).
- Não aplicar/risco: a skill manda o agente abrir o browser e gravar arquivo no disco; para dado de lead isso viola a regra LGPD dele. Manter a saída sem nomes/telefones ou só no terminal. A skill também faz scraping de 2 sites sem checar termos [duvidoso].

### 1.2 Claude Chat / 1.1 Introdução / 1.1 O que você vai aprender (m1-1.1-introducao.html + Descrição)
- Tese: sair do "uso como Google" para "workspace de produtividade" com Projetos, Connectors, Artefatos e Research.
- Mapa de 7 módulos: Início, Chat, Projetos, Conectores, Artefatos, Pesquisa, Fim.
- Antes/depois em 3 dimensões: como conversa (prompt estruturado), como organiza (Projetos por cliente/área/persona), como entrega (conectado a Drive/Gmail/Calendar, gera artefatos).
- Ordem na Formação: 1) Claude Chat, 2) Claude Cowork (par de trabalho no dia a dia), 3) Claude Code (automação técnica, APIs, deploy).
- Público: não programador, colaborador de empresa, dono de pequeno negócio.
- Como aplicar: confirma que Marcos está no nível 3 (Claude Code) e este grupo é revisão do nível 1; aproveitar só o que ele ainda não faz (Projetos, Research).

### 1.2 Visão geral da ferramenta - Parte 1 (m1 overview-ferramenta.html)
- 4 áreas do painel: barra lateral (conversas e projetos, usar a busca), área de chat (botão Thinking, anexos imagem/arquivo/pasta), Perfil e Settings (modelo padrão, tema, limite de gastos, conectores), diretório de conectores via "Customize".
- Modelos: Haiku (simples, rápido, barato), Sonnet (padrão, equilíbrio), Opus (raciocínio profundo, custo maior). Regra: começar com Sonnet; Opus quando faltar profundidade; Haiku para tarefas repetitivas.
- **Checklist de ativação** (copiado): conta e plano (Pro/Max) com e-mail correto; modelo padrão Sonnet; Capabilities: ativar Artifacts, Extended Thinking e Research se disponíveis; Conectores: claude.ai/directory e ativar pelo menos Google Drive; Claude in Chrome: instalar a extensão (visto no Módulo 4).
- Como aplicar: checklist de 5 itens serve para conferir o setup do Marcos em 5 minutos.
- Nota: nomes de menus (Customize, Capabilities) podem ter mudado; conferir na interface real [não verificado].

### 1.3 Visão geral da ferramenta - Parte 2 (Descrição)
- Só uma linha ("Continuação da exploração da ferramenta"). Sem conteúdo.

### 2.1 Pensar em passos (m2 pensar-em-passos.html)
- Dois hábitos: **Decomposição** (dividir em partes; exemplo comissão: meta, vendido, % base, faixas; não "me ajuda com comissão") e **Abstração** (só o que importa agora; regra deste mês, sem histórico de vendedor nem política inteira de RH).
- Ciclo: Planejar (entradas, regras, saída antes do prompt), Construir (primeira mensagem já é produto), Testar (ex.: "o bônus em 110% da meta está certo?"), Iterar.
- Lógica entrada/processo/saída/se-então. Tabela de exemplo: 100-110% da meta bônus 3% sobre o excedente; 110-125% bônus 5%; acima de 125% bônus 8%; abaixo de 100% sem bônus + aviso no topo. Saída: comissão total + indicador verde/amarelo/vermelho.
- Comparativo: pedido vago ("Me ajuda com comissão do time de vendas.") x estruturado (campos, saídas, regras se-então, HTML interativo).
- Referência citada: Wing 2008, ISTE, K-12 CS Framework (pensamento computacional) - citação sem link [duvidoso/não verificável].
- Como aplicar:
  - Antes de pedir qualquer automação ao Claude Code, escrever entrada, processo, saída e regras se-então (serve para especificar um novo agente do Comercial).
  - Usar o passo "Testar" com casos-limite conhecidos (ex.: lead sem próximo passo) antes de confiar.

### 2.2 Dicas e boas práticas - Parte 1 (m2 dicas-boas-praticas.html)
- Exemplo fraco x forte: "Escreve um e-mail de apresentação para um cliente." x versão com nome, segmento, serviço, tom, tamanho (até 150 palavras) e formato.
- **4 ingredientes**: Tarefa, Contexto, Formato, Restrições. "Tarefa + contexto resolvem 80% dos casos" [afirmação sem fonte, duvidoso].
- Técnica **Papel + Objetivo + Output**: "Você é [papel]. Meu objetivo é [objetivo]. Gere [output]."
- Prompts de exemplo (copiados):
  - Vendas / Inside Sales: `# Role - Especialista em remuneração variável para times de Inside Sales # Context - Time de 10 SDRs com metas mensais entre R$ 15.000 e R$ 25.000 # Task - Crie uma política de bônus justa e motivadora # Format - 3 modelos de faixas de comissão: um conservador, um agressivo e um equilibrado`
  - Jurídico: `# Role - Advogado trabalhista # Task - Me explique meus direitos em caso de demissão sem justa causa # Restrictions - Linguagem simples, sem juridiquês`
- Prompts em Markdown (títulos # para Role/Context/Task/Format/Rules, bullets com traço) para o Claude seguir melhor.
- Respostas visuais (copiados):
  - Mermaid: `# Task - Gere um fluxograma do meu processo de venda # Context - Etapas: lead chega, qualificação, demo, proposta, fechamento # Rules - Inclua os pontos de saída em cada etapa # Format - Diagrama em **mermaid**`
  - Tabela: `# Task - Compare HubSpot, RD Station e Pipedrive # Format - Tabela markdown - Colunas: preço inicial, integração com WhatsApp, curva de aprendizado, melhor pra quem`
  - Mapa: `# Task - Mapeia os 5 principais riscos de um lançamento de produto em empresas # Format - Lista hierárquica - 2 sub-riscos para cada risco principal`
- Iteração: **Editar** a própria mensagem (lápis; reescreve dali em diante) x **Regenerar** (retry da resposta; prompt certo, resposta fraca). Itere 2 a 4 idas e voltas.
- Como aplicar:
  - Template Role/Context/Task/Format/Rules como esqueleto dos prompts dos agentes (os três do Comercial já seguem lógica parecida).
  - Mermaid do funil/processo comercial do Marcos para documentar no Obsidian (Obsidian renderiza mermaid).
- Risco: tabela comparativa de CRMs (preços) sem fonte pode sair inventada; o próprio curso diz depois para pedir citações.

### 2.3 Dicas e boas práticas - Parte 2 (m2 modelos-e-thinking.html) e 2.5 Modelos e modo de raciocínio (mesmo HTML)
- Haiku: "cavalo de corrida", resumo curto, classificação de lead, draft inicial, resposta factual. Sonnet: padrão, "80% das tarefas reais" [afirmação sem fonte, duvidoso], escrita, código, análise, conversas longas, Artifacts. Opus: decisão estratégica, raciocínio multivariável, análise de contrato, escrita longa.
- Adaptive/Extended Thinking é modo por cima dos modelos, não um 4º modelo. "Extended Thinking" com esse nome exato só aparece no Haiku; nos demais é "Adaptive Thinking". Como ativar: seletor do modelo, toggle, enviar a pergunta; aparece bloco de raciocínio expandível (auditável).
- Usar quando: decisão complexa, matemática/lógica, planejamento estratégico, múltiplas variáveis, cenários de investimento. Não precisa: pergunta factual, reescrita, resumo, ideia simples, tradução. Mais lento e gasta mais créditos.
- Prompt de teste (copiado, idêntico nos dois modos): `# Role - Consultor de operações de vendas # Context - Tenho uma planilha de vendas com 10 SDRs e dados de 3 meses - Metade do time bate a meta todo mês e a outra metade fica abaixo # Task - Me ajuda a decidir entre dois caminhos: ajustar as faixas de bônus para incentivar quem está perto da meta, ou contratar mais vendedores # Format - Compare os dois caminhos e indique qual faz mais sentido, com a justificativa`
- Como aplicar:
  - Mapear modelo por agente: classificação/triagem de lead em Haiku, atendimento e reunião em Sonnet, análise de funil/decisão em Opus com thinking.
  - Usar thinking só em análises de funil (ex.: por que negócios param), não em redação de mensagem.
- Nota: aula 2.5 é duplicata exata da 2.3; descreve comportamento da UI de uma data específica [pode estar desatualizado].

### 2.4 Dicas e boas práticas - Parte 3 e 2.6 Case Calculadora de Comissão - Parte 1 (mesmo HTML case-calculadora-comissao.html) + 2.7 Parte 2 (só CSV)
- **Loop de 4 passos**: Briefing -> Artefato -> Iteração (2-3 ajustes) -> Exportação (pedir o HTML completo num bloco de código, salvar, roda offline).
- Planilha: vendedor, mes, meta_mensal, valor_vendido, perc_base, bonus_ate_110, bonus_110_125, bonus_acima_125 (10 vendedores x 3 meses; CSV de exemplo, dados fictícios, 30 linhas Jan/Fev/Mar). Colunas reais do CSV: vendedor,mes,meta_mensal,valor_vendido,percentual_base,bonus_faixa1_ate_110,bonus_faixa2_110_125,bonus_faixa3_acima_125.
- Observação de inconsistência: HTML diz "bônus só sobre o que excede" (passo 1) e depois faixas "3% a 100-110%, 5% a 110-125%, 8% acima de 125%"; o CSV chama a primeira faixa de "ate_110". Regra de cálculo (faixa aplicada sobre o excedente inteiro ou escalonada por faixa) é ambígua [ambíguo].
- Prompts (copiados):
  - Passo 1 Briefing: `# Role Você é um Desenvolvedor frontend sênior, especialista em ferramentas internas para times de vendas. ## Context - Tenho uma planilha de vendas com 10 SDRs e dados de 3 meses - A planilha traz meta mensal, valor vendido e faixas de bônus por vendedor - Esses campos são a base da ferramenta ## Task - Crie uma calculadora de comissão interativa para o time de Inside Sales ## Rules - Campos de input: meta mensal (R$), valor vendido (R$), percentual base de comissão (padrão 5%) e bônus extra acima da meta (padrão 3%) - Recalcula em tempo real ao mexer em qualquer campo - Mostra **comissão base**, **bônus por superar meta** (só sobre o que excede) e **comissão total** - Indicador visual de cor: vermelho abaixo de 70% da meta, amarelo entre 70% e 100%, verde acima de 100% ## Format - Página HTML interativa em um único arquivo - Visual limpo, paleta sóbria, fonte sans-serif moderna`
  - Passo 2 UX: `# Task - Faz 2 ajustes de interface na calculadora # Rules 1. Troca o input numérico do valor vendido por um **slider** de R$ 0 até 2x a meta, com o número grande embaixo mostrando o valor selecionado 2. Faz a **comissão total** ser o elemento visualmente mais forte da tela: fonte bem maior, negrito, destaque visual claro`
  - Passo 3 Regra: `# Task - Muda a regra do bônus para 3 faixas escalonadas # Rules - Atingiu de 100% a 110% da meta: bônus de **3%** - Atingiu de 110% a 125% da meta: bônus de **5%** - Atingiu acima de 125% da meta: bônus de **8%** - Adiciona um aviso no topo da calculadora quando a meta não foi atingida (abaixo de 100%), explicando que não há bônus`
  - Passo 4 Exportar: `# Task - Me entrega o HTML completo da calculadora # Format - Tudo num único bloco de código, para eu copiar e salvar no meu computador`
- Checklist do case: conta claude.ai Pro/Max; Artifacts ativado em Settings -> Capabilities; modelo Sonnet ou Opus (Haiku entrega HTML mais simples); briefing com regras numéricas.
- Frase-chave: "posso fazer isso num Artifact?" - o loop vale para dashboard, formulário, simulador, gerador. A aula diz que o HTML "pode ir dentro do CRM".
- Como aplicar:
  - Calculadora de comissão/meta do Marcos como artefato com dados digitados à mão ou fictícios (sem lista de leads).
  - O loop briefing/iteração/exportação é o mesmo para qualquer ferramenta interna pequena (simulador de preço do playbook NÃO: playbook não é fonte de preço).
- Risco: subir planilha real de comissões de pessoas é dado pessoal; usar valores fictícios ou agregados.

### 3.1 O que são Projetos (m3 o-que-sao-projetos.html)
- Projeto = workspace persistente com janela de contexto dedicada (~200K tokens) e memória entre sessões; Custom Instructions (system prompt do projeto); Knowledge base (PDF, DOCX, TXT, CSV, planilhas).
- Quando criar: contexto usado mais de 2-3 vezes; um projeto por cliente, área ou persona; não misturar. Não criar para tarefa pontual.
- Exemplo: conversa solta repete "Sou da Grão do Sul..." vs. dentro do projeto "Cria uma legenda para o novo blend".
- Como aplicar: Projeto "Comercial MP7" com instruções + playbook e roteiros como Knowledge; Projeto separado "Pessoal/Negócios". Equivale, no Claude Code, a CLAUDE.md + pasta do cérebro.
- Risco: Knowledge sobe o arquivo para a nuvem da Anthropic; nunca subir lista de leads, conversas de WhatsApp ou exports do CRM [aplicação das regras LGPD dele].
- "~200K tokens" é afirmação da aula, não verificada [duvidoso].

### 3.2 Instruções personalizadas e base de conhecimento (m3 custom-instructions.html + 3 .md de apoio)
- Custom Instructions "injetadas antes de toda conversa"; 4 blocos: Identidade, Tom e voz, Público-alvo, Regras de formato. Knowledge = o que ele sabe (documentos que mudam pouco: manual, FAQ, brand guide, tabela de preços); "cole no chat" = texto de uso único.
- Upload: configurações do projeto -> Knowledge -> "Add content"/"Upload files"; atualizar = subir novo e (opcional) remover o antigo.
- Teste com/sem instruções (mesmo pedido "Cria uma legenda pro lançamento do nosso novo blend de Ethiopia."): sem instruções exige 3-4 iterações; com instruções, zero.
- **Template canônico de Custom Instructions** (do .md "canonico: true", copiado):
```
# ROLE

Você é o assistente de marketing da Grão do Sul, cafeteria
artesanal em Porto Alegre especializada em café especial.


## CONTEXTO DA MARCA

<context>
- Tom de voz: aconchegante, artesanal, próximo.
  Nunca corporativo, nunca técnico demais.
- Público-alvo: clientes de 25 a 45 anos que valorizam
  experiência e origem do café.
- Posicionamento: cafeteria de bairro com curadoria
  de grãos especiais.
</context>


## TASK — Gerar conteúdo

Sempre que eu pedir conteúdo (legenda, post, e-mail),
siga estas regras:

<rules>
- Use português brasileiro informal
- Prefira emojis de natureza e café (☕🌱✨)
- Tamanho de legenda: até 150 caracteres por padrão
- Nunca mencione preço sem eu pedir
- Nunca use clichês como "incrível",
  "revolucionário", "game-changer"
</rules>


## TASK — Fazer análise

Quando eu pedir uma análise:

- Comece pelo ponto principal (1 frase)
- Depois liste os detalhes em bullets
- Termine com uma recomendação prática
```
- Adaptação rápida (tabela do .md): trocar só o `# ROLE` por "Você é o assistente de [marketing/comunicação/conteúdo] da [nome], [tipo de negócio] em [cidade] especializada em [X]."; os 4 ingredientes ficam.
- Dica do .md: "Sempre use" + lista de proibições vence "tente manter um tom legal"; Knowledge com cardápio evita invenção ("não inventa origem, produtor ou nota").
- Arquivos de apoio (exemplos fictícios da Grão do Sul, calibragem de conteúdo): FAQ (horário 7-19h seg-sex etc., perguntas sobre casa/café/equipe/eventos/comida/Instagram), Cardápio (5 cafés com origem, notas, status; preços omitidos de propósito: "Custom Instructions proíbe mencionar preço sem o usuário pedir"; regra de `[esgotado]` e seção Histórico em vez de apagar). O brand guide é citado como terceiro arquivo mas NÃO está no material (ver Lacunas).
- Padrão útil no cardápio: documento Knowledge com status por item, regra de ciclo de vida (esgotado/descontinuado -> Histórico), data e responsável da última atualização ("Atualizado em: 12/05/2026 · responsável: barista de balcão").
- Como aplicar:
  - Escrever as instruções dos agentes do Comercial com os 4 blocos + bloco "O que você NÃO faz" (ex.: "nunca envia", "nunca inventa preço", "nunca grava sem sim").
  - Para o cérebro: cada arquivo-referência com cabeçalho de data, responsável e regra de atualização.
- Risco: nenhum específico; o exemplo mostra o princípio "preço fora do material" que já é regra do playbook dele.

### 3.3 Case: Gestão de redes sociais (case-project-social-media.html + 3 .md)
- **5 passos**: criar projeto ("Social Media · Grão do Sul"), configurar Custom Instructions, subir Knowledge, primeiro conteúdo ("Me dá 3 opções de legenda para anunciar que agora a gente abre às 7h da manhã."), reutilizar na semana (iterar: "A segunda opção tá ótima. Adiciona uma chamada pra ação no final...").
- **Custom Instructions do case** (versão canônica do .md, copiada):
```
# ROLE

Você é o redator de social media da Grão do Sul, cafeteria
artesanal em Porto Alegre especializada em café especial.

Quem fala com você é a Marta, sócia da casa, que cuida do
Instagram pessoalmente e quer publicar 3–4 vezes por semana
sem virar conta industrial.


## CONTEXTO DA MARCA

<context>
- Tom de voz: aconchegante, artesanal, próximo.
  Nunca corporativo, nunca técnico demais.
- Público-alvo: clientes de 25 a 45 anos que valorizam
  experiência e origem do café.
- Posicionamento: cafeteria de bairro com curadoria
  de grãos especiais.
- Plataforma: Instagram (feed, Reels, Stories).
</context>


## KNOWLEDGE

Você tem acesso aos documentos anexados:
- Brand guide (tom, vocabulário permitido e proibido)
- Cardápio (cafés, origem, notas, status)
- FAQ (perguntas frequentes da casa)
- Pilares de conteúdo (4 pilares + proporção semanal)
- Posts aprovados (calibração de tom — voz validada)

SEMPRE consulte o brand guide e os pilares antes de
escrever qualquer copy. Use os posts aprovados como
referência de voz.


## TASK — Gerar legenda Instagram

Quando eu pedir uma legenda:

<rules>
- Use português brasileiro informal
- Tamanho: até 150 caracteres por padrão
- Emojis permitidos: ☕ 🌱 ✨ 🍂 🌧️ 🌞 (máx. 1 por parágrafo, máx. 2 por post)
- 3 hashtags ao final (mix: bairro/Porto Alegre + café especial + marca)
- Nunca mencione preço sem eu pedir
- Nunca use clichês: "incrível", "revolucionário", "game-changer"
- Indique a qual PILAR a legenda pertence (1, 2, 3 ou 4)
</rules>


## TASK — Gerar 3 opções

Quando eu pedir "3 opções de legenda" (caso típico da aula),
entregue assim:

**Pilar sugerido:** [pilar]
**Formato:** [Feed / Reels / Stories]

**Opção 1:** [legenda]
**Opção 2:** [legenda]
**Opção 3:** [legenda]

**Hashtags sugeridas:** [3 hashtags]


## TASK — Iterar

Quando eu disser "muda X" ou "adiciona Y":
- Mantenha o pilar, formato e tom já definidos
- Aplique só a mudança pedida
- Não reescreva o que estava bom


## O que você NÃO faz

- Não escreve mais de 150 caracteres sem eu pedir explícito
- Não inventa café, origem ou item que não esteja no cardápio
- Não usa promoção do tipo "compre X ganhe Y"
- Não faz comparação direta com concorrente
- Não usa caixa alta para destaque
- Não usa mais de 1 ponto de exclamação por post
```
- Knowledge de apoio: **Pilares de conteúdo** (4 pilares com proporção semanal 35/30/20/15%, subtemas válidos, formato preferido, "evitar", regras de hashtag, **checklist antes de publicar**: pilar declarado? tamanho? emoji? hashtag exata? sem palavra proibida? item de cardápio existe no Knowledge?) e **Posts aprovados** (8 posts reais-fictícios com data, métrica e "o que funcionou", mais "padrões que se repetem" para calibrar a voz). Conteúdo é da cafeteria; só o **formato** importa.
- Troubleshoot (copiado): instrução ignorada -> reescrever específico com "sempre use" em vez de "tente usar"; "Claude ignorou/usou clichê proibido" -> "**Sempre proibido**: ..." e regenerar; documento não aparece -> novo upload, formatos PDF/DOCX/TXT/CSV, conferir anexado no painel; esqueceu o contexto -> conferir se o nome do projeto está no topo da conversa; não empilhar tudo em um projeto "meu trabalho".
- Padrão de **formato de saída fixo** ("entregue assim: Pilar / Formato / Opção 1-3 / Hashtags") e de **calibração por exemplos aprovados**.
- Como aplicar:
  - Biblioteca de "mensagens aprovadas" do Marcos (respostas de WhatsApp que converteram, SEM nome/telefone de lead) como Knowledge de tom para o agente de atendimento, com "o que funcionou" ao lado.
  - Formato de saída fixo para as propostas dos agentes (ex.: "Contexto / Resposta sugerida / Campos a preencher / Próximo passo").
  - Checklist pré-publicação adaptado para "checklist antes de pedir aprovação humana".
- Risco: o case é de conteúdo para Instagram, não de atendimento; não copiar os limites de 150 caracteres para WhatsApp. Posts aprovados com cliente real (Post 6) são ressalvados "sem nome, sem foto": mesma lógica de anonimizar.

### 4.1 O que são conectores (m4 o-que-sao-conectores.html)
- Conector = integração pré-construída com OAuth. Diretório: "Customize" -> Conectores -> "+". Oficiais citados: Google Drive, Gmail, Google Calendar, OneDrive, SharePoint, Figma, GitHub, Jira etc.
- **Remoto** (OAuth, ferramenta na nuvem; quem chama é a Anthropic; SaaS como Drive, Gmail, Notion, GitHub, Figma, Linear) x **Local** (extensão do Claude Desktop; ferramenta no seu computador: pastas, banco em localhost, programa instalado). O critério é "onde sua ferramenta vive", não online/offline.
- Ativar: selecionar -> login no serviço -> ler permissões (só leitura = Claude só lê) -> ativo. Revogar: diretório ou Settings, imediato.
- Segurança: conector não é acesso irrestrito; dado de cliente exige cuidado redobrado (combinar antes ou usar conta de trabalho separada); revogar quando terminar.
- Afirmação "Os dados não ficam guardados pela Anthropic" ao revogar: [duvidoso/não verificável, conferir política oficial].
- Como aplicar:
  - Os MCPs do Marcos (comercial, clint, Slack) são o equivalente "remoto/local" desta aula; a regra "leia o que está autorizando" justifica manter agentes só de leitura.
  - Revisar periodicamente conectores ativos e revogar o que não usa (higiene).

### 4.2 Claude no Chrome (m4 claude-in-chrome.html)
- Extensão oficial: Chrome Web Store, "Claude for Chrome", login com conta claude.ai. Funções: ler a página atual ("Resume os 3 pontos principais desse artigo..."), comparar abas ("Compara os diferenciais dos 3 produtos... tabela com prós e contras"), gravar e repetir fluxos no browser ("você faz uma vez, o Claude repete").
- Diferença: Chrome analisa o que VOCÊ abriu (lê o DOM); Research Mode faz busca autônoma.
- Como aplicar: útil para ler páginas de concorrentes ou conteúdo público; não aplicar em tela do CRM com dado de lead (o agente lê o DOM da página).
- Risco: automação de fluxos repetitivos no browser executa ações reais; combinar com a regra "nada sai sem aprovação". Não há aviso de segurança sobre prompt injection em páginas na aula [lacuna do curso].

### 4.3 Case: Design (m4 case-canva-figma.html)
- Conector Figma: diretório -> Figma -> autorizar. Claude gera rascunho e envia ao Figma; humano ajusta; itera via chat. Limite: design muito complexo precisa de mão humana. Título da pasta fala em Canva e Figma, mas o HTML só demonstra Figma.
- Prompts (copiados):
  - Briefing: `# Task - Cria um post de Instagram para o lançamento do novo blend de café Ethiopia da Grão do Sul # Rules - Inclua o nome do produto , uma frase de impacto e um CTA para vir provar # Format - Tamanho 1080x1080px - Paleta em tons de marrom e bege , estilo artesanal`
  - Iteração: `# Task - Ajusta o post de design já criado # Rules - Muda a cor de fundo para um bege mais claro - Adiciona o logo da marca no canto inferior direito`
- Como aplicar: baixa prioridade (Marcos não listou Figma/Canva). Só serve se ele criar conteúdo de marca em `pessoal/`.

### 4.4 Case: Google Workspace (1.4-case-google-workspace.html)
- Pedido consolidado Calendar + Gmail + Drive (copiado):
  `# Task - Monte minha semana de trabalho com base em três fontes ## Context - Reuniões marcadas no meu Google Calendar para os próximos 5 dias - E-mails não lidos no Gmail dos últimos 2 dias - Documentos compartilhados comigo no Drive nos últimos 7 dias ## Format - Briefing executivo com reuniões agrupadas por dia - E-mails que precisam de resposta, marcados como prioridade alta - Documentos que merecem atenção`
- Princípio de menor privilégio (só leitura = só lê; se você não vê o arquivo, o Claude também não). Regra de ouro: **"Você aprova antes de enviar"**: rascunho fica no chat; enviar e-mail e criar evento passam por revisão.
- Bônus (copiados): `No e-mail do João sobre o contrato de serviço, me dá um resumo dos pontos que precisam de resposta e uma sugestão de resposta em tom profissional.` / `Procura no meu Drive algum documento sobre proposta comercial para o cliente Silva.` e depois `Resumo do documento que trouxer.`
- Alegação "substitui 30 minutos de manhã" é promocional [duvidoso].
- Como aplicar:
  - Briefing da semana do Marcos com Calendar + atividades do dia do CRM (agente comercial-contato-historico) + Slack, só leitura. Ele já tem Gmail/Calendar/Drive conectados.
  - A regra de ouro é idêntica à dele; citar como justificativa nos agentes.
- Risco: cruzar e-mail de cliente com dado do CRM no mesmo prompt mistura dados pessoais; manter só no chat, sem salvar em arquivo.

### 5.1 O que são artefatos (m5 o-que-sao-artefatos.html)
- 5 tipos: HTML interativo, Código, SVG, Markdown, App interativo (estado). Usar artefato quando precisa de interatividade, visualização ou compartilhamento fora do Claude; usar texto para leitura única, lista simples, iteração rápida.
- Editar: cada pedido atualiza o artefato em tempo real; exportar: baixar HTML, copiar código ou compartilhar link. "Roda dentro do Claude Desktop" (a aula mistura Desktop e claude.ai).
- Como aplicar: Marcos já usa artefatos (ferramenta Artifact deste ambiente). Critério de decisão útil: só gerar artefato se vai ser manipulado ou compartilhado.
- Risco: "compartilhar o link" de artefato com dado de lead é publicação (LGPD). Só artefato sem dado pessoal.

### 5.2 Case: Dashboard de vendas (1.2-case-dashboard-vendas.html)
- Fluxo: preparar planilha (colunas sugeridas: Data, Produto, Vendedor, Região, Valor, Status), anexar CSV/Excel, pedir análise da estrutura antes, gerar dashboard, filtrar, iterar, exportar HTML autônomo; reenviar planilha atualizada e regerar em "30 segundos" [afirmação promocional, duvidoso].
- Prompts (copiados):
  - Estrutura: `# Context - Você recebeu uma planilha de vendas # Task - Antes de criar o dashboard, analise a estrutura dos dados # Format - Liste quais colunas existem e o tipo de dado de cada uma - Aponte as 3 análises mais úteis que dá para fazer com esses dados`
  - Dashboard: `# Task - Cria um artefato HTML com um dashboard de vendas completo # Context - Use os dados da planilha de vendas que você já recebeu # Rules <rules> - Cards de resumo no topo: total de vendas, ticket médio, produto mais vendido e vendedor top - Gráfico de barras de vendas por produto - Gráfico de linha de vendas por mês - Tabela com filtro por Vendedor e por Status </rules> # Format - Artefato HTML interativo - Paleta de cores profissional , fundo claro`
  - Iteração: `Muda o gráfico de barras pra cores da marca da empresa e adiciona a data de hoje no topo.`
- Slogan "Power BI sem saber Power BI... resolve 90% dos casos" [promocional, duvidoso].
- Padrão útil: pedir primeiro análise da estrutura/sugestão de visões, depois construir.
- Como aplicar: dashboard de desempenho comercial usando números AGREGADOS (comercial_desempenho, resumo de funil por etapa), nunca export linha a linha de leads. Passo "analise a estrutura antes" para qualquer dado novo.
- Risco: anexar CSV do CRM com nomes/telefones no chat = dado de lead saindo do ambiente; anonimizar ou agregar antes.

### 6.1 Modo de pesquisa - Parte 1 (m6 research-mode.html); 6.2 (só Descrição, sem conteúdo)
- Research Mode: busca autônoma por 1 a 45 minutos, dezenas de buscas, relatório com seções e citações inline [1], [2]. Busca rápida: 10-30 s. Usar para análise de mercado, decisão estratégica, relatório a stakeholders; não para pergunta factual, texto próprio, brainstorming.
- Prompt de demo (copiado): `# Task - Pesquise sobre o uso de IA generativa por pequenas e médias empresas no Brasil em 2024 e 2025 ## Rules - Cubra adoção , principais ferramentas e casos de uso mais comuns - Cubra barreiras de entrada e tendências para os próximos 12 meses # Format - Relatório com seções definidas - Cite as fontes usadas`
- Integração: com conector Google Workspace ativo, o Research pode buscar também em Drive e e-mails.
- Atenção: "reduz alucinações, mas não elimina": sempre pedir citações e validar dados críticos nas fontes originais. Citações de exemplo ("Sebrae 2024, IBGE") são do exemplo da aula [não verificadas]. Os dois artifacts de exemplo são links externos não abertos.
- "5 minutos vs 2 horas" é promocional [duvidoso].
- Como aplicar: pesquisa de mercado dos nichos de venda (holding familiar, concorrentes públicos); não incluir dado de lead nem preços internos no prompt, porque a busca é externa.
- Risco: Research com Drive/e-mail ligado mistura fonte interna e externa e pode vazar contexto em consultas web; ligar só quando necessário.

### 7.1 Recapitulação final (m7 fim.html)
- Recap dos 6 módulos. **Checklist da semana** (escolher 2-3): criar 1 Project para o contexto mais usado; Custom Instructions com 3-5 regras; 1 documento de referência como Knowledge; conectar 1 ferramenta; 1 pedido de Research com fontes; 1 Artefato a partir de dados que já tem.
- Além do curso: Memória entre conversas, Voice Mode, app iOS/Android, certificação "Claude 101" da Anthropic Academy (a aula descreve como curso oficial [não verificado]).
- Próximo: **Claude Cowork** ("de responder para executar": organiza arquivos, agenda tarefas, automatiza fluxos).
- Como aplicar: o checklist é o plano mínimo; o Marcos já tem a maior parte (Projeto = cérebro, conectores, artefatos). Falta provavelmente: Research com fontes e Memória.

### 1.4 Fundamentos (para não técnicos) / 1.1 Como um projeto é construído (Descrição)
- Arquivo vazio.

### 1.4 Fundamentos / 2.4 PRD para planejar um projeto (Descrição)
- Só um link: "Link PRD: https://prd-claude-code.lovable.app/" (ferramenta externa hospedada no Lovable). Não aberto. [duvidoso: site de terceiro, não verificado]
- Como aplicar: o conceito PRD é útil para especificar novas automações; o link só se o Marcos quiser testar, sem colar dado sensível. Lovable é similar ao que ele recusa (Vercel/Supabase); não depender dele.

### bin/001.pdf - "Instalando o Git (Windows)"
- Guia de 3 páginas, 5 passos para Windows: 1) acessar git-scm.com/download/win (download automático); 2) abrir o instalador Git-2.x.x-64-bit.exe e aceitar o aviso de permissão; 3) instalar com padrões (clicar Next); na tela "Adjusting your PATH environment" a opção recomendada é a do meio, "Git from the command line and also from 3rd-party software"; 4) abrir terminal (Windows+R, `cmd`); 5) confirmar com `git --version` (exemplo "git version 2.47.0.windows.1"); se "não é reconhecido", fechar e reabrir o terminal. Conclusão: "O Windows agora está preparado para instalar o Claude Code."
- Tempo estimado: 5 minutos. Título do rodapé: "Guia de instalação · Claude Code".
- Como aplicar: **nenhum**; Marcos usa macOS (Darwin) e o git já está em uso.
- Nota: o guia não traz a instalação do Claude Code em si, só o pré-requisito Git.

### Anexo CSV (4-case-vendas-inside-sales.csv)
- 30 linhas + cabeçalho; 10 vendedores (nomes fictícios: Ana Lima, Bruno Costa, Carla Souza, Diego Ferreira, Elisa Monteiro, Felipe Nunes, Gabriela Rocha, Henrique Alves, Isabela Torres, Joao Barbosa) x Jan/Fev/Marco; metas de 15.000 a 25.000; percentual_base 5; bônus 3/5/8 constantes. Sem dado pessoal real. Útil como dado de teste seguro para dashboards e calculadoras.

---

## PARTE 2 - RESUMO DO GRUPO (até 15 bullets)

1. G1 é curso de **Claude.ai chat** para não técnicos (prompt, projetos, conectores, artefatos, research); Claude Code aparece só na ementa inicial e nos dois prompts-case da pasta 0.2.
2. Anatomia de prompt: Tarefa, Contexto, Formato, Restrições; versão em Markdown (Role/Context/Task/Format/Rules) e Papel+Objetivo+Output.
3. Pensar antes de pedir: decomposição, abstração, entrada/processo/saída/se-então, ciclo planejar-construir-testar-iterar.
4. Modelo por tarefa: Haiku (volume/triagem), Sonnet (padrão), Opus (decisão); thinking só quando há várias variáveis.
5. Projeto = Custom Instructions (identidade, tom, público, regras + "o que você NÃO faz") + Knowledge (documentos estáveis); criar quando o contexto se repete 2-3 vezes.
6. Padrões reaproveitáveis do case social: formato de saída fixo, pilares com proporção, posts aprovados como calibração de voz, checklist pré-publicação, troubleshooting ("sempre use" em vez de "tente").
7. Documentos Knowledge com data, responsável, status por item e regra de ciclo de vida (esgotado -> histórico).
8. Conectores: remoto (OAuth) x local (Desktop); ler permissões, menor privilégio, revogar; cuidado extra com dado de cliente.
9. Regra de ouro dos conectores: **o humano aprova antes de enviar/criar** (coincide com a regra de aprovação do Marcos).
10. Artefatos: usar quando há interatividade, visualização ou compartilhamento; loop briefing -> artefato -> iteração -> exportação; pedir análise da estrutura dos dados antes de construir.
11. Research Mode: relatório com citações; sempre pedir fontes e validar dados críticos; não elimina alucinação.
12. Claude in Chrome lê a página aberta e pode repetir fluxos; sem aviso sobre risco de instruções em páginas (lacuna).
13. Alegações promocionais abundam ("80% dos casos", "Power BI sem saber Power BI", "30 segundos", "30 minutos de manhã") [duvidoso].
14. O material não cobre LGPD, privacidade do Knowledge, nem limites de agentes que gravam; essas restrições vêm do Marcos, não do curso.
15. Próxima etapa da formação: Claude Cowork (executar tarefas), depois Claude Code; o PDF só prepara Git no Windows.

---

## PARTE 3 - ARTEFATOS REUTILIZÁVEIS (e onde estão no arquivo G1-inicio-e-claude-chat.txt)

| Artefato | Linhas aprox. |
|---|---|
| Skill `novidades-matinal-ia` (prompt-modelo de skill por gatilho + dashboard) | 66-104 |
| Prompt Case 1 (página Plano de Estudos Claude Code, truncado) | 16-64 |
| Checklist de ativação do Claude (5 itens) | 221-230 |
| Template Papel+Objetivo+Output e prompts Vendas/Jurídico | 325-332 |
| Prompts visuais (mermaid, tabela, mapa) | 337-347 |
| Prompt de decisão com thinking (Consultor de operações) | 402-407 |
| 4 prompts do case Calculadora (briefing, UX, regra, exportar) | 471-491 |
| Checklist do case Calculadora | 493-501 |
| Custom Instructions "Marketing Grão do Sul" (canônico) | 911-952 |
| Tabela de adaptação do `# ROLE` | 992-996 |
| FAQ / Cardápio como modelo de Knowledge (data, status, ciclo de vida) | 779-883, 1012-1129 |
| Custom Instructions "Social Media Grão do Sul" (canônico, com formato de saída e "NÃO faz") | 1531-1615 |
| Pilares + regras de hashtag + checklist antes de publicar | 1224-1352 |
| Posts aprovados com "o que funcionou" + padrões | 1366-1506 |
| Troubleshooting de projeto (tabela) | 1664-1668 e 1194-1205 |
| Prompt Google Workspace (briefing da semana) e bônus de e-mail/Drive | 1850-1887 |
| Prompts Figma (briefing/iteração) | 1804-1815 |
| Prompts Dashboard (estrutura, geração, iteração) | 1976-1990 |
| Prompt Research Mode | 2028-2029 |
| Checklist da semana (6 itens) | 2119-2124 |
| CSV de teste (dados fictícios) | arquivo .anexos.txt |
| Passo a passo Git Windows | bin/001.pdf |

---

## PARTE 4 - LACUNAS

- **Brand guide da Grão do Sul** é citado várias vezes (3.2 e 3.3) mas o arquivo não está no material; as Custom Instructions dependem dele.
- Aulas 1.3 (Visão geral Parte 2), 6.2 (Pesquisa Parte 2), 2.7 (Calculadora Parte 2, só CSV) e "1.1 Como um projeto é construído" só têm descrição de uma linha ou nada; não há como saber o conteúdo em vídeo. O curso provavelmente é em vídeo e o material é só complemento.
- O prompt Case 1 (Claude Code 30 min) está truncado no arquivo.
- Duplicatas: 2.3=2.5 e 2.4=2.6 (mesmo HTML).
- Inconsistência: "bônus só sobre o que excede" vs faixas 3/5/8% (base de cálculo da faixa não definida).
- Links externos (Tally, comunidade, prd-claude-code.lovable.app, artifacts de exemplo do Research) não foram abertos; não verificáveis.
- Nomes de menus e capacidades (Customize, Capabilities, Extended/Adaptive Thinking, ~200K de contexto, limites de plano) refletem a data da gravação e não foram verificados.
- Nada no grupo sobre: Claude Code em profundidade (instalação em si, CLAUDE.md, Plan Mode, MCP, sub-agentes ficam só como itens de ementa), segurança de prompt injection, LGPD ou retenção de dados do Knowledge/Research.
- PDF 001.pdf: texto extraído lido nas 3 páginas; capturas de tela não necessárias.
