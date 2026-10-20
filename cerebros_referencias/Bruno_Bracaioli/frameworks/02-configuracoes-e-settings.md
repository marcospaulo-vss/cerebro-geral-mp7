---
tipo: nota
curso: claude-code-architect
tema: as quatro peças de configuração, hierarquia do CLAUDE.md, settings.json e settings.local.json, memória, /init, /config
atualizado: 2026-10-20
---

# 02. Configurações e settings

Como o Claude Code aprende o que pode e o que não pode fazer em um projeto: quatro peças, onde cada uma mora e como a mudança entra em vigor. Onde está o resto:

- Skills (estrutura e descrição): [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes]].
- Hooks (eventos, scripts, exemplos): [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes]].
- Flag de Agent Teams e `.mcp.json`: [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp]].
- Custo de ter o CLAUDE.md sempre carregado e `opusplan`: [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo]].
- O que bloquear, perguntar ou liberar (política de segurança): [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]].

## O que é

Quatro peças, alinhadas entre si, dizem ao Claude e aos subagentes o que fazer (F35):

| Peça | Papel | Carregamento |
|---|---|---|
| `CLAUDE.md` | Instruções gerais do projeto, em Markdown | Sempre, em toda sessão |
| `settings.json` / `settings.local.json` | Permissões, modelo, variáveis, hooks | Na abertura da sessão |
| Skills | "Como executar" uma ação, do seu jeito | Só nome e descrição; o corpo sob demanda |
| Hooks | Ação automática antes ou depois de uma ferramenta | Quando o evento acontece |

Não existe "a melhor configuração", existe a adequada. Comece simples e restritivo e vá abrindo. Metáfora dele: a fundação errada derruba o prédio (F35, F37).

## CLAUDE.md: hierarquia e conteúdo (F36)

**Quatro níveis, somados (não se substituem); em conflito vence o mais próximo do projeto:**

```text
~/.claude/CLAUDE.md         usuário: vale para todos os projetos da máquina
<repo>/CLAUDE.md            projeto: vai para o git
<repo>/<pasta>/CLAUDE.md    subpasta: regras só daquela pasta (ex.: src/login)
<repo>/CLAUDE.local.md      local: mesmo nível do projeto, fora do git
```
(reconstruído da fala, conferir na documentação atual como a subpasta é carregada)

- **Usuário só com padrões de arquitetura (F03, F16).** O `~/.claude/CLAUDE.md` vale para todos os projetos, por isso é o mais enxuto: monolítico primeiro, organização por domínio, preferências pessoais ("sempre use Python"). Regra de um projeto mora no projeto.
- **Há também um nível de organização** (gerenciado por admin nos planos Team e Enterprise, F07, F16).
- **Subpasta x `.claude/rules/` (F07, F16, F23).** Ele diz que o `CLAUDE.md` de subpasta "está sendo descontinuado" e "não é tão recomendado hoje" (opinião dele, não confirmada na documentação). A alternativa que ele usa: `.claude/rules/` com uma regra por área, que só carrega quando o Claude mexe naquela área (o padrão de API não carrega quando o trabalho é no botão do front). Quando o `CLAUDE.md` cresce, o detalhe por área vai para `rules`.
- **Tamanho (F03, F07, F16):** até 200 linhas, no máximo 300, somando os níveis. Os níveis se somam em toda requisição.

Correção de um erro do autor: ele diz para pôr o `CLAUDE.local.md` "no .env". O certo é listá-lo no `.gitignore`. O `.env` guarda credencial.

**Deve ter:** objetivo, arquitetura escolhida, árvore curta de pastas com links, regras ("sempre atualize o spec"), nomes dos comandos úteis. Aponta para arquivos, não copia o conteúdo deles.

**Deve ter também (F23):** uma seção "o que não fazer", que cresce com o que deu errado. Cada erro que se repete vira uma linha curta ali.

**Não deve ter:** diário do que foi feito e do que falta (vai para o spec, para `docs/` ou para o `notes.md`, ver 08), tutorial longo (vai para skill), o que é condicional ("só quando houver spec", F20: vai para skill ou `rules`), credencial (nunca, nem no `.local`).

**Esqueleto sugerido (síntese da fala, não é arquivo mostrado na tela):**

```markdown
# CLAUDE.md (projeto)
## Objetivo do projeto
## Arquitetura e stack (link para docs/decisoes/)
## Estrutura de pastas (árvore curta, com links)
## Regras (sempre atualize o spec em docs/...; nunca edite .env)
## O que não fazer (uma linha por erro que já aconteceu)
## Comandos úteis (só o nome; o "como" fica na skill)
```

```text
.claude/rules/
  api.md          padrão de API; só carrega quando o trabalho é na API
  banco.md        migração e acesso a dados
```
(estrutura descrita em F07 e F23, reconstruída da fala; conferir na documentação atual como `rules` é carregado)

**Como criar:** `/init` analisa o projeto e cria ou reescreve o `CLAUDE.md` (não cria o resto de `.claude/`). Serve para projeto que já tem código; em pasta vazia não ajuda (F48, F49). Alternativa: template ou pedir ao Claude dizendo como quer. Depois de criar ou mudar o `CLAUDE.md`, sair e reabrir a sessão para ele entrar em vigor (F08).

## settings.json e settings.local.json (F37, F47, F49, F50)

- `.claude/settings.json` vai para o git (time todo); `.claude/settings.local.json` fica só na sua máquina (liberação pessoal ou temporária).
- O que cabe ali: `permissions` (allow, ask, deny), `model`, `env` (variáveis), `hooks` (e onde estão os scripts).
- **Mudança no settings só vale em sessão nova.** O `/btw` usa a mesma sessão e não enxerga a mudança (F50).
- **Tirar do `deny` não libera.** Quando ele removeu o bloqueio de `git push`, só funcionou depois de pôr no `allow` (ou aprovar) e reabrir a sessão (F50).
- **Deny vence allow; o hook cobre o que o deny esqueceu (F04, F07).** Ordem das camadas: allow, deny por cima, e um hook PreToolUse como rede para o que faltou (`rm -rf`, banco, `.env`, diretórios). O padrão de fábrica é perguntar tudo.
- **Permissão a mais piora o resultado (F07).** Um agente que só lê e resume, se recebe WebFetch, "acha" que deve pesquisar na web: gasta token e erra mais. Menor privilégio é segurança e economia no mesmo gesto (política em 09).
- **Permissão de `rm` restrita por diretório,** nunca com curinga (F14).
- **Mudança no settings só vale depois de reiniciar a sessão (F10, F17).**

**Exemplo da aula F37 (reconstruído da fala, conferir na documentação atual):**

```json
{
  "model": "opusplan",
  "permissions": {
    "allow": ["Read", "Edit(src/**)", "Bash(npm run *)", "Bash(git status)"],
    "deny":  ["Read(.env)", "Edit(.env)", "Bash(rm -rf *)", "Bash(git push *)"]
  },
  "env": {
    "DISABLE_TELEMETRY": "1"
  }
}
```

A linha de telemetria aparece só como exemplo do que ele **não** recomenda: ele afirma que desligar telemetria tira o contexto de 1 milhão do Opus (duvidoso, conferir). Em F48 ele também removeu `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`, dizendo que corta avisos e atualizações (conferir o efeito real).

**Memória automática (F48, F49), nomes ditos de memória por ele, conferir antes de usar:**

```json
{
  "autoMemoryEnabled": true,
  "autoDreamEnabled": true
}
```

A primeira deixaria o Claude salvar sozinho na memória do projeto o que achar relevante; a segunda "consolida a memória quando fica grande, como dormir". Em F20 ele liga as duas de novo, junto com a variável experimental de agent teams em `env`; em F21 admite que a memória automática "custa caro até aprender" e não substitui ajuste humano. Ele separa o `CLAUDE.md` (estável) da memória automática (fluida, F07). Ele também tentou gravar regra na memória com o atalho `#` (F49); em versões recentes isso mudou, e o caminho seguro é editar o `CLAUDE.md` ou usar `/memory`.

## Comandos de configuração (F48)

```text
/init         cria ou reescreve o CLAUDE.md a partir do projeto
/memory       mostra e abre os arquivos de memória em uso (usuário x projeto) para enxugar
/config       painel: auto-compact, thinking, fast mode, checkpoints de rewind, verbose,
              modo de permissão padrão, respeitar .gitignore, canal de atualização, modelo
/permissions  revisa as regras de permissão
/hooks        revisa os hooks ativos
/model        troca o modelo da sessão
/doctor       diagnóstico da instalação
```
(reconstruído da fala e da tela do `/help`, conferir na documentação atual)

No Desktop há menos comandos; o ajuste de auto-compact, por exemplo, não aparece no VS Code (F48).

## Passo a passo para configurar um projeto

1. Escrever (ou revisar) o `CLAUDE.md` do projeto como mapa curto que aponta para arquivos.
2. Criar `.claude/settings.json` restritivo: `deny` para segredo e ação destrutiva, `ask` para escrita com efeito externo, `allow` só para o que é leitura ou rotina segura (política em 09).
3. Pôr `.env`, `.env.*` e `CLAUDE.local.md` no `.gitignore` antes do primeiro commit.
4. Definir `model` (ver 08).
5. Abrir sessão nova e conferir com `/permissions`, `/hooks` e `/context`.
6. Liberar aos poucos, de preferência no `settings.local.json` e com a regra mais estreita possível.

## Quando usar

- Projeto novo: antes da primeira tarefa.
- Projeto existente: `/init` só se não houver `CLAUDE.md` curado.
- Sempre que uma regra do texto precisar virar controle de sistema (aí entra o settings ou o hook).

## Erros comuns

- `CLAUDE.md` virando diário: cresce e custa tokens em toda sessão.
- Rodar `/init` em cima de um `CLAUDE.md` curado: ele reescreve.
- Esquecer de abrir sessão nova depois de mudar o settings e achar que "não funcionou".
- Tirar do `deny` e não pôr no `allow`.
- Afrouxar tudo para "parar de pedir permissão" (o próprio autor quase apagou hooks por isso, F49).
- Ligar memória automática sem revisar o que ela grava.
- Aceitar o `settings` que o Claude gerou "com as melhores práticas" sem ler (F20).
- Escolher "Use this and all future MCP servers" ao abrir um `.mcp.json` (F20).
- Deixar o `CLAUDE.md` crescer com regra de uma área só, em vez de mover para `rules` (F07, F23).

## Uso no cérebro do Marcos / Comercial

- **Já existe:** `CLAUDE.md` da raiz como mapa que aponta para `comercial/CONTEXT.md` e outros; `.claude/settings.json` com `deny` para `.env`, `.pem`, `.key`, force push e `curl | bash`, e `ask` para toda escrita no CRM, Slack, Gmail e ferramentas de disparo; dois hooks em `.claude/hooks/`. O mapa das travas está em `.claude/README.md`.
- **Proposta (não aplicada):** `comercial/CLAUDE.md` com as regras que só valem lá, tirando peso da raiz; `CLAUDE.local.md` para preferência pessoal, no `.gitignore`. Detalhe e prioridade em [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa]].
- **Alternativa a pesar (F07, F23):** `.claude/rules/` por área (LGPD e dado de lead; WhatsApp só com confirmação e janela de 24 h; commit no repo certo), se o `CLAUDE.md` da raiz começar a crescer. Conferir antes na documentação como `rules` é carregado.
- **Seção "o que não fazer" (F23):** o cérebro já tem regras no `CLAUDE.md`; os erros que se repetem podem virar linhas curtas ali, com link para [[arquivo/comercial/aprendizados]], sem duplicar o fato.
- **Não fazer:** `/init` no cérebro (reescreveria o `CLAUDE.md` curado). No máximo pedir sugestão e comparar.
- **Memória automática:** não ligar. Pode gravar trecho de conversa de lead fora do CRM. A regra manual atual ([[arquivo/comercial/aprendizados]], revisado pelo Marcos) é melhor.
- **Conferir:** os terminais dos agentes abrem em outro perfil (`~/.claude-pessoal`); o `.claude/README.md` avisa que lá valem as configurações daquele perfil.

## Origem por aula

- F35 a F38 (as quatro peças, CLAUDE.md, settings, skills): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/02-configuracoes]]
- F47, F48, F49 (settings ao vivo, /init, /memory, /config, memória automática, atalho #): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais]]
- F50 (tirar do deny exige allow, sessão nova, /btw não enxerga settings): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents]]
- F03, F04 (CLAUDE.md do usuário só com arquitetura, até 200 linhas, deny vence allow): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
- F07, F08, F10, F14, F16, F17 (rules no lugar da subpasta, menor privilégio que melhora o resultado, reabrir sessão, rm por diretório, nível organização): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/08-imersao-aquecimento-mcp-e-ads]]
- F20, F21, F23 (memória automática ligada, settings gerado sem revisão, rules por área, seção "o que não fazer"): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/09-imersao-agencia-partes-1-a-3]]
