---
tipo: nota
curso: claude-code-architect
tema: uma tarefa por sessão, /clear, /compact, /context, /rewind, /resume, /btw, handoff, opusplan, /effort, CLAUDE.md enxuto, orçamento fixo, @arquivo
atualizado: 2026-10-19
---

# 08. Sessão, contexto e custo

Contexto é recurso escasso e pago: cada mensagem reenvia o histórico, a sessão longa custa mais, esgota a cota e confunde o modelo. Este framework junta a higiene de sessão e o orçamento de contexto. Onde está o resto:

- Hierarquia e conteúdo do `CLAUDE.md`, `/memory`, `/config`: [[cerebros_referencias/Bruno_Bracaioli/frameworks/02-configuracoes-e-settings]].
- Como escrever a descrição de uma skill: [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes]].
- Plano em arquivo e execução por etapas: [[cerebros_referencias/Bruno_Bracaioli/frameworks/06-spec-driven-development]].
- Escolha de modelo por tarefa: [[cerebros_referencias/Bruno_Bracaioli/frameworks/01-arquitetura-e-fundamentos]].

## O que é

- **Uma tarefa, uma sessão (F32, F48).** Terminou uma tarefa e vai começar outra (de "tela de login" para "banco de dados")? `/clear` ou sessão nova. Nunca `/compact`.
- **`/compact` só dentro da mesma tarefa** quando ela fica longa: resume o histórico e continua (F32, F48).
- **Plano e execução em sessões separadas (F32).** Planejar e executar na mesma sessão faz o agente executar alternativas que ele mesmo descartou, porque continuam no contexto. O plano fica salvo em arquivo e a execução começa limpa.
- **O `CLAUDE.md` entra em toda sessão (F36).** Até um "oi" gasta os tokens dele. Por isso enxuto: aponta para arquivos, não copia. Skills e hooks entram só por um trecho e são usados sob demanda.
- **Orçamento fixo (F48).** O `/context` mostra quanto já está ocupado antes de qualquer mensagem: system prompt, ferramentas, agentes de `.claude/agents/`, arquivos de memória, descrições de skills, tools de MCP. As mensagens são o que mais cresce. Lição: "não encher o projeto de tools, skills, MCPs e agentes"; manter só o necessário.
- **`opusplan` (F34, F37, F47, F49).** Opus quando está em modo plano, Sonnet na execução. Com `opusplan` quem responde no dia a dia é o Sonnet. Ponto dele: usar Sonnet com `/plan` faz o Sonnet planejar, e aí se perde o Opus no plano. Efeito colateral: o Sonnet pede permissão com mais frequência ("mais cliques, mais economia"). Ele também afirma que o modo automático só aparece com Opus (duvidoso, conferir).
- **Esforço de raciocínio (F45, F47).** `/effort` escolhe o nível; digitar `ultrathink` no prompt pede o máximo. Máximo para tarefa difícil ou plano; alto ou médio para seguir um spec pronto. No Desktop, é o seletor de esforço.
- **`/rewind` (F48).** Volta conversa e código a um ponto anterior (cada rodada é um checkpoint). "Pouca gente usa e é muito poderoso." Não desfaz efeito fora da máquina (mensagem enviada, registro gravado por MCP).
- **Limite do plano (F45).** Ele usa o plano mais alto e ainda bate o limite semanal. Sessão longa e Opus em tudo aceleram o consumo.

## Comandos (reconstruído da fala e da tela do `/help`, conferir na documentação atual)

```text
/clear        zera o histórico; use a cada tarefa nova
/compact      resume o histórico; só dentro da mesma tarefa longa
/context      mostra o uso da janela por categoria (onde cortar)
/rewind       volta conversa e código a um checkpoint anterior
/resume       reabre uma conversa anterior do projeto (não existe no Desktop, segundo ele)
/btw          pergunta lateral sem interromper a tarefa (ex.: "travou?"); usa o mesmo
              contexto, então não enxerga mudança de settings
/exit         sai da sessão
/model        troca o modelo (opus, sonnet, haiku, opusplan)
/effort       nível de raciocínio; "ultrathink" no texto pede o máximo
/color        muda a cor da sessão, para distinguir terminais em paralelo
/export       exporta a conversa
@arquivo      ancora um arquivo na mensagem (contexto sob demanda)
!comando      roda shell direto, sem passar pelo modelo (editor interativo como nano não funciona)
&             dispara algo em segundo plano (duvidoso)
Shift+Tab     alterna modos (plano, automático)
Ctrl+C 2x     sai
```

```json
{ "model": "opusplan" }
```
(chave de `.claude/settings.json`, reconstruído da fala, conferir na documentação atual)

Auto-compact (F48): a opção "auto" é a recomendada; limiar manual alto (100 mil, 200 mil, 400 mil tokens) pode aumentar o gasto em sessão longa, segundo o próprio aviso da ferramenta.

## Passo a passo: higiene de sessão

1. **Abrir a sessão com uma tarefa só.** Se a tarefa é grande, primeiro uma sessão de plano que termina com o plano salvo em arquivo.
2. **Trazer contexto sob demanda** com `@arquivo`, em vez de depender de tudo estar no `CLAUDE.md`.
3. **Escolher modelo e esforço** pela tarefa: plano com Opus (ou `opusplan`), execução com Sonnet, consulta simples com Haiku.
4. **Medir com `/context`** quando a sessão crescer.
5. **Perto do limite (ele usou por volta de 145 mil tokens, F49): handoff.** Pedir "atualize a doc com o que você fez e com o próximo passo", sair e abrir sessão nova com "onde paramos?".
6. **Errou o rumo?** `/rewind` até antes do erro, em vez de discutir com o modelo na mesma linha.
7. **Terminou?** `/clear` antes da próxima tarefa.
8. **Mudou o settings ou conectou MCP?** Sessão nova, com um handoff curto colado.

**Handoff quase literal (F50):**

```text
Estamos desenvolvendo [projeto]. Analise as memórias e o spec.
Abaixo está um trecho da nossa última conversa [cola].
Tive que iniciar uma nova sessão para você pegar [o MCP novo ou a mudança no settings].
Siga do passo [N] do plano.
```

## Passo a passo: orçamento de contexto

1. Rodar `/context` numa sessão vazia do projeto e anotar o que ocupa mais.
2. `CLAUDE.md`: mapa curto, com links; tirar diário e tutorial.
3. Skills: só as usadas; descrição objetiva (como escrever em 03).
4. MCPs: desligar no projeto os que não são usados no dia a dia.
5. Agentes: só os que existem para uma tarefa real.
6. Repetir depois de cada mudança grande.

## Quando usar

- `/clear`: sempre que muda o assunto ou a pessoa.
- `/compact`: tarefa única que ficou longa.
- `/rewind`: o agente seguiu um caminho errado e a conversa continuou em cima dele.
- `/resume`: retomar no dia seguinte a mesma tarefa.
- `opusplan`: padrão bom para quem cria e ajusta agentes e não quer gastar Opus na execução.

## Erros comuns

- `/compact` entre tarefas diferentes: o resumo carrega lixo da tarefa anterior.
- Sessão "eterna" retomada sempre: acumula contexto e custo (F50).
- `CLAUDE.md` inchado: custo em toda sessão, de todos os agentes.
- Achar que `/rewind` desfaz o que foi enviado ou gravado fora da máquina.
- Usar `!` para colar algo sem ler: roda direto no shell, sem o filtro do modelo.
- Paralelismo e Opus em tudo: a cota semanal acaba no meio da semana.

## Uso no cérebro do Marcos / Comercial

- **Uma sessão por lead ou por tarefa.** Terminou o atendimento de um lead? `/clear` antes do próximo. Além de custo, evita misturar dados de duas pessoas (LGPD).
- **Reunião em duas sessões:** o briefing do `comercial-reuniao` vira a base e o fechamento acontece em sessão nova; `/resume` se for no dia seguinte.
- **`/rewind` antes de qualquer gravação** quando a proposta saiu errada. Depois que algo foi gravado no CRM, enviado no WhatsApp ou postado no Slack, o `/rewind` não desfaz.
- **`@comercial/CONTEXT.md` ou `@comercial/aprendizados.md`** numa pergunta pontual, em vez de engordar o `CLAUDE.md`.
- **`/context` periódico** no cérebro: a conta tem muitos conectores (CRM, Clint, Slack, ClickUp, Gmail, Agenda, Drive, planilhas e outros). Medir quanto pesam antes de qualquer mensagem e avaliar desligar por projeto os que não são do dia a dia (proposta em [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa]]).
- **`/export`** de conversa com dado de lead gera arquivo com dado pessoal: não salvar no repositório.

## Origem por aula

- F31, F32, F34 (sessão, /clear x /compact, plano separado, modelos, opusplan): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/01-fundamentos]]
- F36, F37, F38 (CLAUDE.md sempre carregado, chave model, skills sob demanda): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/02-configuracoes]]
- F45 (esforço, limite semanal, Desktop): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/04-arquitetura-e-projetos]]
- F47, F48, F49 (opusplan ao vivo, comandos, /context, /rewind, handoff por limite de contexto, /color): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais]]
- F50 (/btw, sessão nova depois de MCP, handoff colado, sessão fixa acumula custo): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents]]
