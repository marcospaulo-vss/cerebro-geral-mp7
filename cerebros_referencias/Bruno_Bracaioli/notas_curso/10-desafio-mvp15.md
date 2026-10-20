---
tipo: nota
curso: claude-code-architect
modulo: "Desafio MVP15 (F29)"
atualizado: 2026-10-20
---

# Desafio MVP15 (F29)

Voltar: [[cerebros_referencias/Bruno_Bracaioli/notas_curso/00-mapa-das-aulas|00-mapa-das-aulas]] · [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives|07 Lives]] (F02 lançou o desafio) · [[cerebros_referencias/Bruno_Bracaioli/notas_curso/09-imersao-agencia-partes-1-a-3|09 Imersão]] · [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|índice do curso]].

Frameworks ligados: [[cerebros_referencias/Bruno_Bracaioli/frameworks/01-arquitetura-e-fundamentos|01 Arquitetura]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp|05 Multi-agents e MCP]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development|06 SDD]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/07-meta-team-agents-trafego|07 Meta Team Agents]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo|08 Sessão]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites|09 Segurança]].

Estado em 2026-10-20: a gravação foi lida por relatório. Nada foi executado. Nomes de alunos omitidos.

## Visão

- Gravação avulsa do módulo "04. Desafio MVP15". É a 2a live do desafio; a 1a foi a call de abertura em que ele foi decidido (F01 + F02, ver [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives|07]]). Não continua a imersão.
- Cerca de 82 minutos, transcrição limpa (sem os laços das imersões). Uns 25 minutos são conversa informal sem conteúdo (política, energéticos, seguro de moto).
- Live de mentoria em grupo, sem código ao vivo. A parte técnica é feita num quadro desenhado.

---

### F29: Live MVP15 16/05

**O que ensina**

*Regras do desafio e validação (0:00 a 11:30)*
- Tirar uma ideia da cabeça e lançar em 15 dias um **MVP comercializável**, com apoio por WhatsApp e lives. Critério de vitória: produto funcional "com cara de produto comercializável".
- **Validar a demanda antes da tecnologia:** "não basta ela funcionar, ela tem que resolver algum B.O."

*Engenharia reversa de um produto (3:58 a 8:30)*
- Um aluno quer reproduzir um produto que promete criar público de anúncio a partir de conversas do WhatsApp. A reconstrução do autor (dedução dele, não documentação):
  1. o cliente vincula o número de WhatsApp a um CRM ou painel do fornecedor;
  2. a plataforma puxa as últimas conversas pela API;
  3. o usuário marca no CRM as conversas boas (venda fechada);
  4. o sistema usa o identificador do número para montar um público personalizado e um lookalike no gerenciador de anúncios;
  5. a IA lê as conversas para entender o negócio e cria campanhas; com o tempo, as marcações de venda ensinam qual perfil buscar.
- **Ponto técnico:** marcar etiqueta no app do WhatsApp **não emite webhook**. Por isso a qualificação tem de ser feita no CRM, não no app.
- Exige app da Meta aprovado. Para ele, o vídeo original "deixou meio mágico para vender".

*Ideias por nicho (18:00 a 25:20)*
- Ele cita o mercado jurídico como de "muita oportunidade", mas não entra em projeto que não entende; o caminho é perguntar as dores a quem é do ramo.
- Produtos de oportunidade: IA treinada em provas antigas de um concurso, IA para matemática do Enem. Liberar grátis para umas 10 pessoas, colher retorno, transformar aprovados em caso.
- "Produto bom nasce de resolver algo para você e ver que é dor de mais gente."

*Meta Tech Provider e acesso Advanced (31:00 a 42:10)*
- Passo a passo para operar contas de clientes: conta de desenvolvedor na Meta, criar o app, inscrever nas APIs (Marketing, Instagram, Messenger, WhatsApp).
- Na tela de permissões, o nível Standard só funciona para a própria conta; o **acesso Advanced** é o que deixa qualquer cliente conectar a conta (OAuth "conectar conta").
- Para obter: pedir por permissão, escrever a justificativa de uso, gravar a tela do app usando a função e criar acesso para o avaliador da Meta testar.

*n8n x servidor próprio (42:50 a 50:20)*
- Integrar com a Meta exige app autenticado (token) e um servidor com URL para enviar e receber requisições.
- O n8n "te empresta um pedaço do servidor dele com uma capinha bonita": é compartilhado, cai, tem limite de requisições e impõe o formato dele. Serve para começar e testar com poucos usuários; vira gargalo ao escalar.
- Servidor próprio escrito com Claude Code dá personalização dentro do que a API permite e domínio sobre os dados.

*DevSecOps em degraus (50:20 a 1:12)*
- Dev = Claude Code. Sec = autenticação, banco, criptografia, onde guardar segredos (Secret Manager), com o OWASP Top 10 como referência. Ops = infraestrutura (ele prefere serverless: "paga só o que usa, desliga quando não usa").
- Escala em degraus:
  1. servidor + banco;
  2. **cache** (guarda leituras por 5, 15 ou 60 minutos e corta requisições);
  3. duplicar servidores com balanceador de carga;
  4. um banco de escrita e réplicas de leitura em várias regiões (80% leitura, 20% escrita).
- **"Sempre uma única fonte da verdade"** para escrita: com bancos de escrita em várias regiões, um usuário que muda de região veria dados divergentes.
- **"Tripé do MVP":** Supabase (banco), Vercel (servidor), Upstash (cache); Fly.io quando precisa de VM. Docker para o ambiente de desenvolvimento ser igual ao de produção; CI/CD depois. Com o MCP do Supabase, o Claude cria as tabelas.
- Método de estudo dele: visão geral primeiro, mesmo sem entender tudo. "O Claude Code é seu melhor conselheiro e engenheiro; basta entender a arquitetura para responder bem às perguntas dele."

*Remote Control e fatiar o trabalho (1:12 a 1:21)*
- Um aluno recebeu SMS do agente pedindo para instalar dependências. O autor prefere o **`/remote-control`** nativo (gera um link, acompanha pelo app do Claude), com um túnel mantido por ping para não cair. Telegram como canal "cai muito".
- Um aluno aprendeu que pedir "o dashboard inteiro" quebra e que pedir **por seção** funciona. "Sempre a gente consegue microfracionar algo complexo em pequenas tarefas."

**Números (duvidoso):** prêmio do desafio ("550 reais", um mês do plano Max); "aprovação da Meta não é difícil".

**Para o Marcos**
- **Qualificação no CRM, não em etiqueta do WhatsApp.** O que se marca no app não dispara nada; tag, etapa e campos do negócio no CRM (pelo MCP `comercial`, com confirmação) é que alimentam régua, automação e relatório. Registrar em `comercial/aprendizados.md`.
- **Fonte única da verdade:** para leads e vendas, o CRM é a única base de escrita; planilha de disparos, ActiveCampaign e notas do cérebro são leitura ou derivados. Serve para decidir onde corrigir quando há divergência (ex.: planilha de leads da live x CRM). É a mesma regra do CLAUDE.md: "cada fato mora em um lugar só".
- **Fatiar por seção:** HTML de e-mail no ActiveCampaign, artes da mensageria e réguas pedidos por bloco (cabeçalho, corpo, botão, rodapé), não "a peça inteira".
- **Validar a dor antes de construir** qualquer agente ou automação do Comercial: qual dor do SDR ou do closer, quantas vezes por semana. Casa com "três vezes vira skill" e com o MVP de 15 dias proposto em [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives|07]] (F02).
- **`/remote-control`** só para acompanhar pelo celular uma tarefa longa (relatório de funil, processamento de curso), com as permissões `ask` mantidas.
- **Público de compradores (lookalike):** ideia válida para o marketing do Grupo Participa, mas pelo time de tráfego, com base legal LGPD e pela ferramenta oficial da Meta (que faz o hash). Nunca exportando lista pelo Claude.
- n8n x código próprio, Tech Provider, cache e réplicas: contexto para conversar com o time técnico, não tarefa do Marcos.
- Advogado como mercado "com oportunidade" é argumento de conteúdo (IA para escritórios), não ação imediata.

**Não adotar**
- **Puxar conversas de WhatsApp de clientes para a IA ou montar público com o identificador do número sem base legal:** dado pessoal de lead e cliente. No cérebro, conversa fica no CRM.
- **Responder pelo celular a pedido de instalação ou comando do agente** (SMS, Telegram) sem ver o contexto: aprovação às cegas.
- **Túnel sempre ativo com ping** numa sessão com acesso ao CRM e ao Gmail: aumenta a superfície de exposição; não deixar aberto sem necessidade.
- **Servidor próprio de disparo sem equipe para manter** (segredos, OWASP, logs): para o Comercial, não criar por conta própria.
- **Beta grátis que vira "case"** em serviço jurídico e patrimonial: depoimento exige cuidado com sigilo e regras da OAB.
- A conversa sobre superfaturar nota para político: o próprio autor diz que era piada e que recusou; nada se aproveita.

Fonte: [transcrição F29](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F29_31.md)
