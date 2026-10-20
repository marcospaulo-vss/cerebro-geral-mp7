---
tipo: nota
curso: claude-code-architect
tema: uma tarefa por sessão, notes.md antes do /compact, /clear, /compact, /context, /rewind, /resume, /btw, /fork, sessão limpa para diagnóstico, handoff, opusplan, /effort, CLAUDE.md enxuto, orçamento fixo, @arquivo, claude -p, Batch API
atualizado: 2026-10-20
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
- **`/rewind` (F48, F03, F12, F21).** Volta conversa e código a um ponto anterior (cada rodada é um checkpoint). "Pouca gente usa e é muito poderoso." Dá para voltar só a conversa ou "Restore code and conversation"; use o segundo quando a conversa já está poluída por um caminho errado. Não desfaz efeito fora da máquina (mensagem enviada, registro gravado por MCP). Atenção (F21): arquivos fora do git, como o `.env.local`, também voltaram; conferir antes.
- **`notes.md` antes do `/compact` (F11, F15, F19, F20, F24).** "Só o compact não serve": o resumo automático perde decisão e status. Antes de compactar, o Claude grava no `notes.md` o que foi feito, os achados, as decisões e o próximo passo, e confere se a spec está atualizada; depois do compact, a sessão retoma lendo o `notes.md`. Truque dele: dizer "pois vou compactar" força o salvamento, e copiar a última resposta para colar depois do compact (F20).
- **Gatilho de ~200 mil tokens (F15, F24).** Ele age por volta de 200 mil (F15 fala em 200 a 300 mil), sempre com o `notes.md` antes. Na Imersão ele compacta ao fim de cada onda da mesma spec; entre tarefas diferentes continua valendo `/clear` ou sessão nova. O motivo é o "lost in the middle": com contexto longo o modelo perde o que está no meio (F10, F19).
- **Sessão limpa para diagnóstico (F13, F17, F21).** Depois de um erro grande, a sessão que errou fica "catastrofista" e viciada. Abrir sessão nova e pedir "verifique o status atual, onde estamos e o que falta"; confiar na sessão limpa, não na que errou. Se o raciocínio emperrou, chat novo com o mínimo necessário em vez de insistir.
- **Sair e abrir sessão nova em vez de `/clear` (F03).** Ele prefere sair (Ctrl+C) e abrir outra, porque o histórico continua retomável pelo `/resume`.
- **`/btw` (F03, F10, F25).** Pergunta lateral ("travou?") sem interromper nem poluir a tarefa principal.
- **`/fork` (F09).** Cria um ramo da conversa; ele usa para transformar a conversa em skill sem sujar a principal. O ramo pode demorar a aparecer no `/resume`.
- **`/exit` e `/resume` (F20, F21).** Para carregar um MCP novo ou uma mudança de settings sem perder a conversa: sair, abrir `claude`, `/resume` e escolher a conversa.
- **Custo fixo das descrições (F04, F18).** Toda descrição de skill e de agente vai em toda requisição; usuário e projeto se somam. Especificidade também economiza: caminho exato evita varredura (F09).
- **Limite do plano (F45, F04).** Ele usa o plano mais alto e ainda bate o limite semanal. São três limites, segundo ele: janela e simultaneidade, semanal e mensal; sessões paralelas consomem os três. Sessão longa e Opus em tudo aceleram o consumo.
- **`claude -p` e automação (F12, F20).** Segundo ele, o modo não interativo (`claude -p`), usado em cron e scripts, passa a ser cobrado como API, fora do plano. Conferir na documentação atual antes de decidir.
- **Batch API para o que pode esperar (F12).** Requisições em lote com resultado em até 24 h, bem mais baratas (ele fala em "50% a 90%", duvidoso como número). Serve para revisão noturna ou análise sem pressa; nunca para o reativo (responder WhatsApp).
- **Ultrathink com critério (F20, F24).** Só quando há decisão ou busca; tarefa com arquivo e ação conhecidos vai sem. Pergunta exploratória sem plan mode; decisão de implementação com plan mode.
- **`/goal` (F26).** Laço até cumprir um objetivo; ele mesmo avisa que "torra tokens".

## Comandos (reconstruído da fala e da tela do `/help`, conferir na documentação atual)

```text
/clear        zera o histórico; use a cada tarefa nova
/compact      resume o histórico; só dentro da mesma tarefa longa
/context      mostra o uso da janela por categoria (onde cortar)
/rewind       volta conversa e código a um checkpoint anterior
/resume       reabre uma conversa anterior do projeto (não existe no Desktop, segundo ele)
/btw          pergunta lateral sem interromper a tarefa (ex.: "travou?"); usa o mesmo
              contexto, então não enxerga mudança de settings
/fork         abre um ramo da conversa (ex.: gerar skill sem poluir a principal)
/goal         repete até cumprir um objetivo; custo alto, usar com teto
/remote-control  acompanha a sessão pelo celular (F29); manter as permissões ask
/exit         sai da sessão; /exit + claude + /resume recarrega MCP e settings
/model        troca o modelo (opus, sonnet, haiku, opusplan)
/effort       nível de raciocínio; "ultrathink" no texto pede o máximo
/color        muda a cor da sessão, para distinguir terminais em paralelo
/export       exporta a conversa
@arquivo      ancora um arquivo na mensagem (contexto sob demanda)
!comando      roda shell direto, sem passar pelo modelo nem gastar resposta (editor interativo
              como nano não funciona); útil para o humano rodar algo com segredo (ver 09)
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
5. **Perto do limite (ele usou por volta de 145 mil tokens em F49 e 200 mil na Imersão, F24): handoff.** Primeiro `notes.md` e spec atualizados ("pois vou compactar"), depois `/compact` ou sessão nova, retomando com "leia o notes.md e siga da onda N".
6. **Errou o rumo?** `/rewind` até antes do erro, em vez de discutir com o modelo na mesma linha. Erro grande: diagnóstico numa sessão limpa (F21).
7. **Pergunta lateral no meio de uma tarefa longa?** `/btw`, sem interromper.
8. **Terminou?** `/clear` antes da próxima tarefa, ou sair e abrir outra para poder retomar depois.
9. **Mudou o settings ou conectou MCP?** `/exit`, `claude`, `/resume`, ou sessão nova com um handoff curto colado.

**Handoff quase literal (F50):**

```text
Estamos desenvolvendo [projeto]. Analise as memórias e o spec.
Abaixo está um trecho da nossa última conversa [cola].
Tive que iniciar uma nova sessão para você pegar [o MCP novo ou a mudança no settings].
Siga do passo [N] do plano.
```

**Ritual notes.md e compact quase literal (F20, F24):**

```text
1. "Atualize o notes.md (o que foi feito, achados, decisões, status) e a spec, pois vou compactar."
2. copiar a última resposta do Claude
3. /compact
4. "Analise o notes.md e a spec e retome pela onda N. Esta foi sua última mensagem: [cola]." + ultrathink
5. /context para conferir (na demonstração, de 125 mil para 48 mil)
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
- `/compact`: tarefa única que ficou longa, sempre depois de gravar o `notes.md`.
- `/rewind`: o agente seguiu um caminho errado e a conversa continuou em cima dele.
- `/resume`: retomar no dia seguinte a mesma tarefa, ou depois de `/exit` para carregar MCP novo.
- `/btw`: checar status ("travou?") sem parar a tarefa.
- `/fork`: tirar uma skill ou testar um desvio sem sujar a conversa.
- Sessão limpa: diagnóstico depois de erro grande.
- Batch API: tarefa por API que pode esperar até 24 h; nunca resposta a lead.
- `opusplan`: padrão bom para quem cria e ajusta agentes e não quer gastar Opus na execução.

## Erros comuns

- `/compact` entre tarefas diferentes: o resumo carrega lixo da tarefa anterior.
- Sessão "eterna" retomada sempre: acumula contexto e custo (F50).
- `CLAUDE.md` inchado: custo em toda sessão, de todos os agentes.
- Achar que `/rewind` desfaz o que foi enviado ou gravado fora da máquina.
- Usar `!` para colar algo sem ler: roda direto no shell, sem o filtro do modelo.
- Paralelismo e Opus em tudo: a cota semanal acaba no meio da semana.
- `/compact` sem `notes.md` antes: decisões e status se perdem no resumo (F19).
- Pedir diagnóstico à sessão que errou (F21).
- `/rewind` em pasta com arquivo não versionado sem conferir o que volta (F21).
- `/goal`, ultrathink e plan mode em tarefa simples (F12, F26).
- `claude -p` em cron sem teto, contando que sai do plano (F20).

## Uso no cérebro do Marcos / Comercial

- **Uma sessão por lead ou por tarefa.** Terminou o atendimento de um lead? `/clear` antes do próximo. Além de custo, evita misturar dados de duas pessoas (LGPD).
- **Reunião em duas sessões:** o briefing do `comercial-reuniao` vira a base e o fechamento acontece em sessão nova; `/resume` se for no dia seguinte.
- **`/rewind` antes de qualquer gravação** quando a proposta saiu errada. Depois que algo foi gravado no CRM, enviado no WhatsApp ou postado no Slack, o `/rewind` não desfaz.
- **`@comercial/CONTEXT.md` ou `@comercial/aprendizados.md`** numa pergunta pontual, em vez de engordar o `CLAUDE.md`.
- **`/context` periódico** no cérebro: a conta tem muitos conectores (CRM, Clint, Slack, ClickUp, Gmail, Agenda, Drive, planilhas e outros). Medir quanto pesam antes de qualquer mensagem e avaliar desligar por projeto os que não são do dia a dia (proposta em [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa]]).
- **`/export`** de conversa com dado de lead gera arquivo com dado pessoal: não salvar no repositório.
- **`notes.md` no trabalho longo do cérebro** (processar curso, reorganizar pastas): antes de compactar, gravar status e próximo passo. Se o conteúdo tocar dado de lead, o arquivo fica na pasta de rascunho, fora do git.
- **`/btw`** para checar se um disparo ou registro travou sem interromper o fluxo; **`/rewind`** quando um agente mexeu em nota errada.
- **Batch API** para análise noturna de conversas (proposta de F12): só com o dado dentro do ambiente da empresa, base legal e teto de gasto; decisão da casa, não do cérebro.

## Origem por aula

- F31, F32, F34 (sessão, /clear x /compact, plano separado, modelos, opusplan): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/01-fundamentos]]
- F36, F37, F38 (CLAUDE.md sempre carregado, chave model, skills sob demanda): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/02-configuracoes]]
- F45 (esforço, limite semanal, Desktop): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/04-arquitetura-e-projetos]]
- F47, F48, F49 (opusplan ao vivo, comandos, /context, /rewind, handoff por limite de contexto, /color): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais]]
- F50 (/btw, sessão nova depois de MCP, handoff colado, sessão fixa acumula custo): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents]]
- F03, F04 (/rewind com escolha, /btw, sair em vez de /clear, três limites da assinatura, custo das descrições): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
- F09 a F17 (/fork, especificidade, lost in the middle, notes.md, claude -p, Batch API, restore code and conversation, sessão viciada, notes antes do compact, 200 a 300 mil tokens): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/08-imersao-aquecimento-mcp-e-ads]]
- F19 a F26 (notes e spec antes do compact, ritual com a última mensagem, /exit e /resume, sessão limpa para diagnóstico, gatilho de 200 mil, ultrathink com critério, /goal): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/09-imersao-agencia-partes-1-a-3]]
- F29 (/remote-control, fatiar por seção): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/10-desafio-mvp15]]
