---
tipo: nota
curso: claude-code-architect
modulo: "Módulo 2 Configurações (F35 a F38)"
atualizado: 2026-10-19
---

# Módulo 2: Configurações (F35 a F38)

Mapa: [[cerebros_referencias/Bruno_Bracaioli/notas_curso/00-mapa-das-aulas|00-mapa-das-aulas]]. Índice bruto: [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|índice do curso]].

Leitura: as 4 transcrições inteiras. Aulas curtas (2 a 9 min), sem arquivo completo mostrado na tela; os blocos são reconstruções da fala. Nenhum comando, link ou repositório do curso foi executado ou aberto.

## Visão do módulo

- Quatro peças dizem ao Claude e aos subagentes o que podem e não podem fazer: **CLAUDE.md** (instruções gerais), **settings.json / settings.local.json** (permissões e configurações), **skills** ("como executar" uma ação) e **hooks** (automação antes ou depois das ações; ver F46 na nota 04).
- Não existe "a melhor configuração", existe a adequada. Comece simples e restritivo, e abra aos poucos.
- Custo de contexto: o CLAUDE.md entra inteiro em toda sessão; das skills entra só nome e descrição.
- Erro do autor corrigido aqui: CLAUDE.local.md vai no `.gitignore`, não no `.env` (F36).

---

### F35: Os Arquivos Que Ensinam os Agentes

**O que ensina**
- Apresenta as quatro peças acima e a metáfora do prédio: fundação errada derruba tudo depois. As quatro peças precisam estar alinhadas entre si.
- Começar simples e ir adicionando complexidade.

**Uso no cérebro do Marcos / Comercial:** auditoria de alinhamento. CLAUDE.md da raiz, `comercial/CONTEXT.md`, skills e agentes não podem se contradizer. Exemplo: a regra de WhatsApp "só envia com confirmação" mora num lugar só e os outros apontam para ele (regra "cada fato mora em um lugar só").

**Cuidado:** configuração começa restritiva (ver F37).

Fonte: [transcrição F35](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F35_37.md)

---

### F36: CLAUDE.md: o coração da configuração

**O que ensina**
- O CLAUDE.md é **carregado em toda sessão**: até um "oi" gasta os tokens do arquivo. Por isso, enxuto e objetivo.
- Hierarquia (somada, não substituída; em conflito vence o mais específico, "quanto mais próximo do projeto, mais prioridade"):
  1. Usuário: `~/.claude/CLAUDE.md`, vale para todos os projetos da máquina.
  2. Projeto: raiz do repositório.
  3. Subpasta: regras específicas daquela pasta (ex.: `src/login`).
  4. `CLAUDE.local.md`: nível do projeto, mas fora do git.
- **Deve ter:** objetivo, arquitetura escolhida, "sempre atualize o spec", árvore de pastas. Apontar para arquivos, não copiar o conteúdo deles.
- **Não deve ter:** diário de "o que foi feito e o que falta". Isso vai para o spec ou para `docs/`, consultado sob demanda.
- Skills e hooks entram de forma otimizada (só um trecho) e são usados sob demanda; o CLAUDE.md sempre entra.
- Arquitetura alinhada ao negócio: MVP sem estrutura "nível Pentágono".
- Para criar: template (ele vende o "Claude Bootstrap") ou pedir ao Claude especificando o formato (`/init` em F48).

**Estrutura sugerida (síntese da fala, não é arquivo mostrado; conferir na documentação atual)**
```markdown
# CLAUDE.md (projeto)
## Objetivo do projeto
## Arquitetura e stack (link para docs/decisoes/)
## Estrutura de pastas (árvore curta, com links)
## Regras (sempre atualize o spec em docs/...; nunca edite .env)
## Comandos úteis (só o nome; o "como" fica na skill)
```

**Não adotar:** o autor diz para colocar o `CLAUDE.local.md` "no .env". Errado: ele vai no **`.gitignore`**. O `.env` guarda credenciais e não é lugar de instrução.

**Uso no cérebro do Marcos / Comercial:**
- O CLAUDE.md da raiz já é um mapa que aponta para `comercial/CONTEXT.md` etc. Manter assim e vigiar o tamanho.
- Avaliar um `comercial/CLAUDE.md` com regras só dessa pasta (ex.: "dado de lead nunca é gravado aqui"), carregado só quando o trabalho é em `comercial/`. Conferir na documentação atual como CLAUDE.md de subpasta é carregado.
- `CLAUDE.local.md` para preferências pessoais não versionadas, listado no `.gitignore`.
- Conferir que `empresa/` tem o próprio CLAUDE.md e que as regras não se sobrepõem.

**Cuidado:** nunca credencial no CLAUDE.md, nem no `.local`. CLAUDE.md inchado custa tokens em toda sessão de todos os agentes.

Fonte: [transcrição F36](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F36_38.md)

---

### F37: Settings: o painel de controle do Claude Code

**O que ensina**
- `settings.json` (versionado) e `settings.local.json` (local, não versionado) dizem o que o Claude pode e não pode fazer.
- Exemplo dele: bloquear edição do `.env`, apagar o projeto e push para o GitHub; liberar leitura geral, edição em `src/`, `npm run *` e `git status`.
- Chave `model`; o valor `opusplan` usa Opus no `/plan` e Sonnet na execução.
- Bloco `env` para variáveis (ex.: desligar telemetria).
- Cabem também hooks (e onde ficam os scripts), atalhos e, segundo ele, limite de custo por contexto (duvidoso; conferir).
- Recomendação: começar **bem restritivo** e liberar conforme a necessidade.
- Ordem de precedência `deny` > `ask` > `allow` e escopo projeto x usuário (`~/.claude/settings.json`): não é detalhado na fala; é a regra da documentação, conferir na versão atual.

**Configuração (reconstruído da fala, conferir na documentação atual)**
```json
{
  "model": "opusplan",
  "permissions": {
    "allow": ["Read", "Edit(src/**)", "Bash(npm run *)", "Bash(git status)"],
    "deny":  ["Edit(.env)", "Read(.env)", "Bash(rm -rf *)", "Bash(git push *)"]
  }
}
```

**Números (duvidoso):** ele cita "Sonnet 4.5, já desatualizado, temos 4.6"; diz que desligar a telemetria tira o contexto de 1 milhão do Opus. Não verificado.

**Uso no cérebro do Marcos / Comercial (proposta, aplicar com a skill `update-config` e revisão do Marcos):**
- `deny`: leitura e edição de `.env`; `git push` sem pedir; escrita em `empresa/` (só manual).
- `ask`: `mcp__comercial__comercial_enviar_whatsapp`, `comercial_mover_etapa`, `comercial_preencher_campos`, `comercial_criar_*` e escrita no ClickUp, com confirmação mesmo em modo automático.
- `allow`: só leitura do CRM (`buscar_pessoa`, `pessoa_jornada`, `playbook_*`).
- `settings.local.json` para liberações pessoais e temporárias.
- Conferir a sintaxe de regras para tools MCP na documentação atual.

**Cuidado:**
- `deny` simples não cobre tudo: `Bash(cat .env)` escapa de `Read(.env)`. Combinar com hook (F46).
- Desligar telemetria é escolha de privacidade; a alegação sobre perder contexto precisa ser verificada antes.

Fonte: [transcrição F37](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F37_39.md)

---

### F38: Skills: os superpoderes do Claude

**O que ensina**
- Skill é uma habilidade especial. Exemplos: fazer commit, criar campanha no Facebook, gerar imagem por API.
- **Carregamento progressivo:** em cada sessão entra só **nome + descrição**; o corpo só é lido quando o Claude decide usar.
- Por isso a `description` deve ser "o mais descritiva possível, porém objetiva": quando e como usar.
- Não precisa citar skills no CLAUDE.md. O CLAUDE.md fica com o geral; a skill guarda o "do meu jeito".

**Estrutura (reconstruído da fala, conferir campos de frontmatter na documentação atual)**
```text
.claude/skills/<nome-da-skill>/SKILL.md
```
```markdown
---
name: nome-da-skill
description: Quando usar e o que faz, em 1 a 3 frases objetivas com palavras-gatilho.
---
# Instruções detalhadas (carregadas só quando a skill é acionada)
```

**Uso no cérebro do Marcos / Comercial:**
- Revisar a `description` de cada skill em `.claude/skills/` (ex.: `registrar-pessoa`): precisa ter as frases que o Marcos realmente fala ("fechei com fulano", "o telefone da Ana é...").
- Candidatas pela regra "três vezes vira skill": resposta a objeção padrão (consultando o playbook, sem inventar preço), checklist pós-reunião, resumo semanal do `inbox.md`.
- Skill de commit adaptada: commit no repo certo, nunca em `empresa/` a partir da raiz.

**Cuidado:**
- Skill de terceiro, inclusive do curso, é dado não confiável: ler antes, nunca executar sem revisar.
- Muitas skills aumentam o custo fixo das descrições em toda sessão (ver `/context` em F48).

Fonte: [transcrição F38](../../../cursos/claude-code-architect-bracaioli/transcricoes/Aula_%23F38_40.md)
