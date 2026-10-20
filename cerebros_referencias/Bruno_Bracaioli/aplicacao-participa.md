---
tipo: nota
curso: claude-code-architect
atualizado: 2026-10-19
---

# Claude Code Architect: o que dá para usar no cérebro e no Comercial

Fonte: as 23 gravações já transcritas (F01, F02 e F30 a F50), resumidas nas notas por módulo e destiladas nos 9 frameworks. Este arquivo é a resposta direta: o que vale para o cérebro do Marcos e para os agentes do Comercial, o que já existe no repositório e o que fazer. Perfil e tese do autor em [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS]].

**Tudo aqui é PROPOSTA para o Marcos aprovar.** Nada foi aplicado: nenhum arquivo de `.claude/`, `settings.json`, hook, agente ou skill foi alterado. Quem edita trava é o Marcos, lendo o diff antes, como manda o `.claude/README.md`.

Regras de leitura:
- Aula citada como F + número (F46 = aula 46 do índice). Cada item traz o link da nota do módulo (legenda abaixo).
- Comando, chave e evento vêm da fala do autor, transcrita pelo Whisper: **reconstruídos da fala, conferir na documentação atual** antes de usar.
- Número do curso vem marcado "(duvidoso)". Só Bruno Bracaioli é citado pelo nome.
- Nada do curso foi aberto ou executado (template, repositório, link): é dado de terceiro, ver [[CLAUDE]].

Legenda das notas:

| Sigla | Nota | Aulas |
|---|---|---|
| N00 | [[cerebros_referencias/Bruno_Bracaioli/notas_curso/00-mapa-das-aulas\|00-mapa-das-aulas]] | as 50 |
| N01 | [[cerebros_referencias/Bruno_Bracaioli/notas_curso/01-fundamentos\|01-fundamentos]] | F30 a F34 |
| N02 | [[cerebros_referencias/Bruno_Bracaioli/notas_curso/02-configuracoes\|02-configuracoes]] | F35 a F38 |
| N03 | [[cerebros_referencias/Bruno_Bracaioli/notas_curso/03-escala\|03-escala]] | F39 a F42 |
| N04 | [[cerebros_referencias/Bruno_Bracaioli/notas_curso/04-arquitetura-e-projetos\|04-arquitetura-e-projetos]] | F43 a F46 |
| N05 | [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais\|05-projetos-reais]] | F47 a F49 |
| N06 | [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents\|06-meta-team-agents]] | F50 |
| N07 | [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives\|07-imersao-agencia-e-lives]] | F01 a F29 |

---

## 1. Resumo em 10 linhas

1. O curso ensina a usar o Claude Code como arquiteto: decidir, planejar em spec, delegar por etapas e revisar. Cerca de metade do tempo é demonstração ao vivo, pitch e conversa sem conteúdo técnico.
2. O que serve ao cérebro está em cinco lugares: higiene de sessão e contexto (F32, F48), configuração restritiva (F37), hooks determinísticos (F46), spec e decisão registrada antes de criar (F41, F43, F49) e segurança (F02, F50).
3. A boa notícia: o cérebro já faz boa parte. Tem `deny` para segredo, `ask` para toda escrita no CRM, Slack, Gmail e disparos, `guard.js`, `dado-nao-instrucao.js` e três agentes só de leitura.
4. O que falta é pequeno e barato: fechar dois buracos de trava, escrever a regra "uma sessão por lead", um mini-spec antes de criar agente, um lembrete no fim da resposta e medir o peso dos conectores.
5. A peça mais valiosa do curso para o Comercial: a separação "agente prepara, humano aprova, sessão principal executa", que o curso chama de gate e o cérebro já pratica.
6. A segunda: "uma tarefa, uma sessão" com `/clear` entre leads, que também protege dado pessoal (LGPD).
7. A terceira: conversar com o Opus antes do `/plan` e escrever o spec antes de criar agente ou skill.
8. Projetos que viram ferramenta real: agente de dossiê de escritório parceiro (só leitura), rotina da manhã (só leitura) e pasta de decisões.
9. Não serve: tudo que o autor afrouxa ao vivo (liberar `.env`, tirar o gate, liberar push, aprovação automática), a postura "dane-se a legislação", bot e disparo em massa de WhatsApp, APIs não oficiais.
10. Prioridade: primeiro conferir e fechar travas (custo zero), depois regras de sessão e de criação, depois os projetos.

---

## 2. Top 15 (prioridade x esforço)

Legenda: P = prioridade (1 a 5), E = esforço (1 baixo a 5 alto).

| # | Proposta | P | E | Aula | Framework |
|--:|---|:-:|:-:|---|---|
| 1 | Conferir se as travas valem nos terminais dos agentes | 5 | 1 | F37, F47 | 02, 09 |
| 2 | Fechar o buraco do `Bash` lendo `.env` | 5 | 2 | F37, F46 | 04, 09 |
| 3 | Revogar o token colado no chat e pôr limite de gasto nas chaves | 5 | 2 | F01, F02, F49 | 09 |
| 4 | Uma sessão por lead ou por tarefa | 5 | 1 | F32, F48 | 08 |
| 5 | Mini-spec antes de criar ou alterar agente ou skill | 4 | 1 | F41, F49, F50 | 06 |
| 6 | Lembrete no fim da resposta (hook `Stop`) | 4 | 2 | F42, F46, F49 | 04 |
| 7 | Modelo por agente e `opusplan` nas sessões de construção | 4 | 1 | F34, F47 | 01, 08 |
| 8 | Medir com `/context` e enxugar conectores | 4 | 2 | F48 | 08 |
| 9 | `git push` em `ask` | 3 | 1 | F37, F50 | 09 |
| 10 | Lembrete de atualizar o mapa dos agentes após editar agente ou skill | 3 | 2 | F42, F46 | 04 |
| 11 | Pasta de decisões (ADR curto) | 3 | 1 | F43 | 06 |
| 12 | Rotina da manhã só de leitura | 3 | 3 | F33, F50 | 05, 07 |
| 13 | Agente de dossiê de escritório parceiro, só leitura | 3 | 4 | F44, F49 | 05 |
| 14 | Skill de auditoria de skill, hook ou MCP de terceiro | 3 | 3 | F40, F44, F49 | 09 |
| 15 | Corrigir o caminho da skill `registrar-pessoa` | 2 | 1 | F38 | 03 |

### 2.1 Conferir se as travas valem nos terminais dos agentes (F37, F47)
- **O que o Bruno ensina.** Settings e hooks só valem para a sessão que os carrega; mudança vale em sessão nova.
- **O que já existe.** O `.claude/README.md` avisa: "agentes em outro perfil (`~/.claude-pessoal`) usam as configurações daquele perfil". Os três terminais abrem com `claude --agent <nome>` nesse perfil ([[arquivo/comercial/agentes]]).
- **Proposta.** Num terminal de agente, rodar `/permissions` e `/hooks` e ver se aparecem o `deny`, o `ask` e os dois hooks do projeto. Registrar o resultado em [[arquivo/comercial/aprendizados]]. Se não aparecerem, decidir entre copiar as regras para o perfil ou aceitar o risco (os agentes já não têm tool de escrita).
- **Aprofundar.** [[cerebros_referencias/Bruno_Bracaioli/frameworks/02-configuracoes-e-settings]], N02, N05.

### 2.2 Fechar o buraco do `Bash` lendo `.env` (F37, F46)
- **O que o Bruno ensina.** `deny` de leitura não cobre um comando de shell que leia o arquivo; hook cobre.
- **O que já existe.** `deny` para `Read`, `Edit` e `Write` em `.env`, `.env.local`, `.env.production`, `.pem` e `.key`. O `guard.js` não olha `Bash` lendo segredo.
- **Proposta (rascunho, testar antes com JSON de exemplo, como no `.claude/README.md`).** Acrescentar ao `guard.js` uma regra 4:

```js
// 4. Bash não lê arquivo de segredo (.env e variações, menos .env.exemplo; .pem; .key)
if (tool === 'Bash') {
  const leSegredo = /(^|[\s;&|])(cat|head|tail|less|more|grep|rg|sed|awk|strings|source|\.)\s[^;&|]*(\.env(?!\.exemplo)(\.\w+)?|\.pem|\.key)\b/;
  if (leSegredo.test(comando)) bloquear('comando de shell lendo arquivo de segredo. Credencial fica no .env e o Claude não lê.');
}
```
  E ampliar o `deny` para `.env.*` (hoje só três variações estão listadas).
- **Aprofundar.** [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes]], N02, N04.

### 2.3 Revogar o token colado no chat e pôr limite de gasto nas chaves (F01, F02, F49)
- **O que o Bruno ensina.** Token que apareceu em sessão se rotaciona. Toda chave paga tem limite e alerta, num canal visto até em viagem (caso de chave roubada com prejuízo alto em dois dias, valor duvidoso).
- **O que já existe.** Pendência aberta em [[arquivo/comercial/diario]]: "revogar depois o token que foi colado no chat". As chaves ficam no `.env` e nos conectores.
- **Proposta.** Fechar a pendência agora. Para cada chave paga usada pelos scripts da raiz (transcrição) e pela [[mensageria/CONTEXT]], conferir no painel do provedor se há limite de gasto e alerta, e para onde o alerta vai. Não anotar valor de chave em lugar nenhum.
- **Aprofundar.** [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]], N07, N05.

### 2.4 Uma sessão por lead ou por tarefa (F32, F48)
- **O que o Bruno ensina.** `/clear` a cada tarefa nova; `/compact` só dentro da mesma tarefa; plano e execução em sessões separadas.
- **O que já existe.** Nenhuma regra escrita sobre sessão.
- **Proposta.** Uma linha em [[arquivo/comercial/regras-comuns]], seção "Como os agentes trabalham": "Uma sessão por lead. Terminou um atendimento, `/clear` antes do próximo; nunca `/compact` entre leads." Motivo duplo: custo e não misturar dado de duas pessoas.
- **Aprofundar.** [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo]], N01, N05.

### 2.5 Mini-spec antes de criar ou alterar agente ou skill (F41, F49, F50)
- **O que o Bruno ensina.** Conversar com o Opus, deixar o Claude levantar riscos e perguntas, o humano decidir o que é de negócio, só então `/plan` e spec. Ajuste depois vira sub-spec. O template dele tem uma pasta de regras "como criar agente".
- **O que já existe.** O `CLAUDE.md` diz "se faço algo três vezes, vira skill", mas não diz como criar. [[arquivo/comercial/agentes]] descreve os três agentes.
- **Proposta.** Uma seção "Como criar ou mudar um agente" em [[arquivo/comercial/agentes]] com o modelo abaixo (modelo completo na seção 3.4), e uma seção "Ajustes" no fim de cada `.claude/agents/comercial-*.md` para registrar o que mudou e por quê.
- **Aprofundar.** [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development]], N03, N05, N06.

### 2.6 Lembrete no fim da resposta, hook `Stop` (F42, F46, F49)
- **O que o Bruno ensina.** Hook que lembra de atualizar a documentação, para compensar o cansaço. Ele mesmo descartou o lembrete a cada ferramenta (enche o contexto).
- **O que já existe.** Nenhum hook de fim de resposta. O registro de aprendizado é manual.
- **Proposta.** Hook `Stop` com uma frase: "Houve aprendizado de venda? Proponha a linha para `comercial/aprendizados.md`. Fato novo de pessoa? Use registrar-pessoa. Nada de dado de lead." Conferir na documentação atual: para o lembrete chegar ao Claude no `Stop`, o hook precisa pedir que ele continue uma vez (há campo que evita laço); a alternativa mais simples é um aviso só para o Marcos.
- **Aprofundar.** [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes]], N03, N04, N05.

### 2.7 Modelo por agente e `opusplan` nas sessões de construção (F34, F47)
- **O que o Bruno ensina.** Sonnet como padrão, Haiku para consulta rápida, Opus para planejar; `opusplan` junta os dois.
- **O que já existe.** Nenhum `.claude/agents/comercial-*.md` tem `model:`; herdam o modelo da sessão.
- **Proposta.** `comercial-contato-historico`: `model: haiku` (consulta e resumo; testar se o resumo não perde qualidade, senão `sonnet`). `comercial-atendimento`: `model: sonnet` (tom e objeção). `comercial-reuniao`: `model: sonnet`, Opus só por pedido em negociação difícil. Nas sessões de criar ou ajustar agente, `/model opusplan`. Conferir os valores aceitos em `model:` na documentação atual.
- **Aprofundar.** [[cerebros_referencias/Bruno_Bracaioli/frameworks/01-arquitetura-e-fundamentos]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo]], N01, N05.

### 2.8 Medir com `/context` e enxugar conectores (F48)
- **O que o Bruno ensina.** O `/context` mostra o peso fixo (ferramentas, agentes, memória, skills, MCPs) antes de qualquer mensagem. Manter só o necessário.
- **O que já existe.** A conta tem muitos conectores (CRM em dois caminhos, Clint, Slack, ClickUp, Gmail, Agenda, Drive, planilhas, documentos e outros). Ninguém mediu o peso.
- **Proposta.** Rodar `/context` numa sessão vazia na raiz do cérebro e num terminal de agente; anotar o total em [[arquivo/comercial/aprendizados]]; listar conectores que não são do dia a dia do Comercial e avaliar desligá-los por projeto. O `CLAUDE.md` da raiz (cerca de 4 KB) está enxuto: manter assim.
- **Aprofundar.** [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo]], N05.

### 2.9 `git push` em `ask` (F37, F50)
- **O que o Bruno ensina.** Bloquear push é a melhor prática (ele mesmo diz, ao tirar o bloqueio).
- **O que já existe.** Force push está em `deny`; push comum passa sem pergunta.
- **Proposta.** Acrescentar `Bash(git push*)` ao `ask`. O Marcos confirma cada envio ao GitHub; o `guard.js` e o `.gitignore` continuam barrando segredo.
- **Aprofundar.** [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]], N02, N06.

### 2.10 Lembrete de atualizar o mapa dos agentes (F42, F46)
- **O que o Bruno ensina.** Depois de editar, verificar se a documentação precisa mudar.
- **O que já existe.** [[arquivo/comercial/agentes]] lista ferramentas de cada agente; pode ficar desatualizado se o `tools:` mudar.
- **Proposta.** PostToolUse com matcher estreito (Edit ou Write em `.claude/agents/comercial-*` ou `.claude/skills/`): "Confira se [[arquivo/comercial/agentes]] e [[arquivo/comercial/aprendizados]] precisam de ajuste. Só proponha; dado de lead fica no CRM."
- **Aprofundar.** [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes]], N03, N04.

### 2.11 Pasta de decisões (F43)
- **O que o Bruno ensina.** ADR: um Markdown por decisão, com contexto, alternativas e consequências.
- **O que já existe.** Seção "Decisões" em [[arquivo/comercial/diario]] (agentes só de leitura, CRM como fonte da verdade, commits só neste repo).
- **Proposta.** Manter no diário enquanto forem poucas. Quando passar de umas dez, criar `comercial/decisoes/` com um arquivo curto por decisão e deixar no diário só o link. Modelo na seção 3.5.
- **Aprofundar.** [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development]], N04.

### 2.12 Rotina da manhã só de leitura (F33, F50)
- **O que o Bruno ensina.** Cowork resumindo e-mails toda manhã; cron que chama o Claude agendado; monitor da última execução e alerta após duas falhas.
- **O que já existe.** O `comercial-contato-historico` responde "o que eu tenho para hoje" sob demanda. Não há rotina agendada.
- **Proposta.** Spec na seção 3.2. Começar sob demanda (o Marcos pede ao abrir o dia) e só agendar depois de duas semanas de uso.
- **Aprofundar.** [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp]], [[cerebros_referencias/Bruno_Bracaioli/frameworks/07-meta-team-agents-trafego]], N01, N06.

### 2.13 Agente de dossiê de escritório parceiro, só leitura (F44, F49)
- **O que o Bruno ensina.** Dossiê de empresa por especialistas em paralelo e um compilador; redundância entre agentes; V1 sem LinkedIn, só busca pública.
- **O que já existe.** O `comercial-reuniao` monta briefing a partir do CRM, sem pesquisa na web.
- **Proposta.** Spec na seção 3.1.
- **Aprofundar.** [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp]], N04, N05.

### 2.14 Skill de auditoria de terceiro (F40, F44, F49)
- **O que o Bruno ensina.** Projeto "auditor de repositório"; "sandbox não é negociável"; MCP só de fonte confiável.
- **O que já existe.** O passo 3 de "Como mudar" no `.claude/README.md` (conferir autoria, README, `SKILL.md`, issues; nada de `npx @latest` ou `curl | bash`) e a regra de não executar nada de curso.
- **Proposta.** Quando acontecer a terceira auditoria, virar skill `auditar-terceiro`: lê tudo sem executar, lista chamadas de rede, leitura de `.env` ou de chave SSH, comandos de instalação, hooks e permissões pedidas, e devolve "instalar / não instalar / instalar com ajuste".
- **Aprofundar.** [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]], N03, N04, N05.

### 2.15 Corrigir o caminho da skill `registrar-pessoa` (F38)
- **O que o Bruno ensina.** A skill aponta para a fonte única; descrição e corpo coerentes.
- **O que já existe.** O corpo de `.claude/skills/registrar-pessoa/SKILL.md` fala em `pessoal/pessoas/`, que não existe; o `CLAUDE.md` e o repo usam `pessoas/` na raiz.
- **Proposta.** Trocar o caminho no corpo da skill para `pessoas/`.
- **Aprofundar.** [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes]], N02.

---

## 3. Ideias de projeto (rascunhos para aprovação)

### 3.1 Agente `comercial-dossie` (só leitura)
```text
Intenção:      antes da reunião com escritório de advocacia ou contabilidade parceiro,
               montar um retrato da EMPRESA a partir de fonte pública.
Comportamento: especialistas em paralelo -> (1) site e áreas de atuação, (2) dados públicos
               da empresa, (3) se já fala de holding ou sucessão, (4) presença digital;
               um compilador junta e sugere abordagem consultando o playbook do CRM.
Contrato:      busca e leitura na web, playbook do CRM (leitura). Nenhuma tool de escrita.
Nunca:         perfil de pessoa física (sócios só pelo nome público da empresa), LinkedIn
               por scraping, arquivo gravado no repo.
Saída:         texto na conversa. O que for útil vira nota no CRM pela sessão principal,
               com o ok do Marcos.
Verificar:     testar com três escritórios públicos que não são leads.
```

### 3.2 Rotina da manhã (só leitura)
```text
Intenção:      o Marcos abrir o dia sabendo o que está parado.
Passos:        atividades do dia e atrasadas -> negócios sem próximo passo (os 5 mais parados,
               com dias na etapa) -> resumo curto com contagens.
Ferramentas:   comercial_atividades_do_dia, comercial_sem_proximo_passo, comercial_resumo_funil.
Entrega:       fase 1, sob demanda na sessão ("o que eu tenho para hoje");
               fase 2, agendada, decidir onde entrega (postar no Slack é escrita e hoje
               pede confirmação; rotina agendada não tem quem confirme).
Alerta:        se falhar duas vezes seguidas, avisar.
Nunca:         escrever no CRM, enviar mensagem, gravar nome de lead em arquivo.
```

### 3.3 Travas novas no `settings.json` (diff proposto, não aplicado)
```json
{
  "permissions": {
    "deny": ["Read(**/.env.*)", "Edit(**/.env.*)", "Write(**/.env.*)"],
    "ask":  ["Bash(git push*)"]
  },
  "hooks": {
    "Stop": [
      { "hooks": [{ "type": "command", "command": "node \"$CLAUDE_PROJECT_DIR/.claude/hooks/lembrete-fim.js\"", "timeout": 5 }] }
    ]
  }
}
```
(reconstruído da fala e do settings atual, conferir na documentação atual; o `deny` de `.env.*` precisa deixar `.env.exemplo` legível se ele for usado como modelo)

### 3.4 Mini-spec de agente ou skill
```markdown
## Spec: <nome>
- Intenção: (uma frase: que dor resolve)
- Aciona quando o Marcos diz: "...", "..."
- Lê: (tools e arquivos)
- Propõe: (o que devolve)
- Nunca: (grava, envia, inventa preço, guarda dado de lead)
- Modelo: haiku | sonnet | opus
- Como testar sem lead real:
```

### 3.5 Decisão curta (ADR)
```markdown
# <número>. <decisão>
- Data:
- Contexto:
- Decisão:
- Alternativas e por que não:
- Consequências:
- Origem: [[arquivo/comercial/diario]]
```

### 3.6 Outras ideias, menor prioridade
- **Workflow x agente no Comercial:** atividades do dia, sem próximo passo e resumo de funil são consultas fixas (podem virar skill curta); objeção é agente; reunião é workflow com passo de agente.
- **Regra com teto para follow-up:** "só sugerido; no máximo 1 por dia por lead; fora da janela de 24 h, só template". Conferir com o playbook do CRM antes de escrever em [[arquivo/comercial/regras-comuns]].
- **Carrossel de holding em `conteudo/`:** skill que pesquisa a pauta, gera o JSON dos slides, lê cores e fontes de `marca/` (hoje vazia) e grava versão por tema. Depende de `marca/` existir e de revisão jurídica do texto.
- **Comparador de concorrentes em `negocios/`:** ofertas públicas de holding de outros escritórios e cursos, para alimentar objeções. Sem inventar preço; fonte em cada linha.
- **Roteiro de manutenção quando o CRM mudar:** ler o que mudou, ver que agentes dependem, planejar, aprovar, editar, registrar com data. Na terceira vez, skill `revisar-mudanca-crm`.
- **MVP de 15 dias:** escolher uma das ideias acima, com check-in semanal de uma linha em [[arquivo/comercial/aprendizados]].

---

## 4. Não serve / cuidado

- **Postura "dane-se a legislação" (F02).** Dado de cliente de holding é pessoal e sensível. Vale [[arquivo/comercial/regras-comuns]] e a LGPD inteira.
- **Afrouxar trava ao vivo (F49, F50):** liberar `.env`, tirar o gate financeiro, liberar push, apagar hook, "sempre permitir" em escrita, aprovação automática com MCP de banco. Lista completa em [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]].
- **Bot de IA e disparo em massa no WhatsApp (F02, F30).** Risco de banimento e de LGPD. No Comercial: uma mensagem por vez, com confirmação.
- **API não oficial e scraping (F02, F44, F49).** WhatsApp, Instagram, LinkedIn: fora.
- **Agente autônomo de canal no Mac do cérebro (F01, F02).** Nunca.
- **Agent Teams experimental e memória automática (F39, F47, F48).** Não ligar por enquanto: agente efêmero não passa pela revisão de tools, e memória automática pode gravar dado de lead fora do CRM.
- **`/init` no cérebro (F48).** Reescreveria o `CLAUDE.md` curado.
- **Template e "starter pack" do curso (F44, F50).** Repositório de terceiro e produto à venda; só como checklist, nunca clonado ou executado sem auditoria.
- **`/rewind` não desfaz o que saiu da máquina (F48).** Mensagem enviada, nota gravada no CRM e post no Slack ficam.
- **Números do autor** (faturamento, alunos, prejuízo de caso, janelas de contexto, versões de modelo): duvidosos.

---

## 5. Lacunas

- **27 de 50 gravações sem transcrição:** F03 a F29 (aulão de fundamentos, lives, Imersão AgêncIA com MCP do zero, multi-agents, Meta e Google Ads, e a live do Desafio MVP15). Os temas "criar MCP personalizado" e "Google Ads" ainda não entraram nos frameworks. Atualizar este arquivo quando forem lidas.
- **Configurações reconstruídas da fala.** Nenhuma aula mostra settings, hook, skill ou agente completo legível na transcrição. Chaves incertas: flag de Agent Teams, memória automática, "auto dream", prefixo `&`, "limite de custo por contexto". Tudo marcado para conferir.
- **Alegações não verificadas:** desligar telemetria tira o contexto de 1 milhão; modo automático só com Opus; restrição de origem do MCP da Meta.
- **Conteúdo que não aparece na gravação:** `.mcp.json`, o hook de documentação pronto, a URL do conector Meta, o quinto projeto de F49, o comando de instalação do Node.
- **Títulos truncados:** F43, F45 e F50 vieram com nome curto do arquivo; títulos inferidos pelo conteúdo.
- **Estado do repositório lido em 19/10/2026.** Se as travas ou os agentes mudarem, a coluna "o que já existe" precisa ser revista.
