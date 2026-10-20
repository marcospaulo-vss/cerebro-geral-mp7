---
tipo: nota
curso: claude-code-architect
tema: Spec, Plan, Build, Verify; conversa antes do /plan; spec em ondas e DAG; just-in-time spec; teste de aceite antes do código; notes.md; sub-spec de ajuste; docs/ e ADR; roteiro de manutenção; prompt de arranque; MVP de 15 dias
atualizado: 2026-10-20
---

# 06. Spec-Driven Development

O spec é o plano de ação usado do começo ao fim. Bem feito, mantém a coesão; mal feito, "vira bomba". Para o autor é "o grande segredo" do desenvolvimento com agentes (F31, F41). Onde está o resto:

- Papel de arquiteto e escolha de stack: [[cerebros_referencias/Bruno_Bracaioli/frameworks/01-arquitetura-e-fundamentos]].
- Hook que lembra de atualizar a documentação: [[cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes]].
- Separar sessão de plano e de execução, `opusplan`, `ultrathink`, handoff: [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo]].

## O que é

- **Alucinação** (o Claude faz outra coisa ou inventa cenário) vem, segundo ele, da falta de spec, de monitoramento e de atualização do plano (F41). Exagero dele: o spec reduz, não elimina. A revisão humana continua.
- **Docs as Code:** documentação e arquitetura vêm antes do código (F30, F41).
- **Quatro etapas (como ele descreve o slide, F41):**

```text
1. Spec    intenção, comportamentos, contratos, casos de uso
2. Plan    o que vai acontecer, riscos, ordem de execução
3. Build   agentes implementam contra o spec (implementa, confere no spec, implementa)
4. Verify  confere se está de acordo; se sim, marca verde e fecha a etapa
```

- **Documentação como memória viva (F42):** pasta `docs/`, com o spec e as decisões. No dia seguinte, "continue de onde parei" funciona porque o Claude lê o spec; também facilita vender o projeto ou passar para outra pessoa.
- **ADR, registro de decisão de arquitetura (F43):** um Markdown por decisão, com o porquê. Útil para investidor e para quem herdar. Na Imersão os ADRs são numerados ("confirmar o próximo número livre", F25) e acompanham o SDD desde a escolha de stack (F18).
- **Spec em ondas (F15, F17, F19, F22 a F25).** O plano vira um roadmap de ondas (wave 0, 1, 2...), cada uma com critério de aceite e um "gate" de testes que precisa ficar verde antes da próxima; ondas não se pulam. Os erros se localizam por onda ("todos na onda 6", F22).
- **DAG e caminho crítico (F23, F24, F25).** O planejamento entrega um grafo de dependências marcando o que é sequencial e o que pode ir em paralelo. O caminho crítico (normalmente o back-end) é sequencial; paralelo só fora dele, em worktree (ver 05).
- **Just-in-time spec (F23).** A spec de implementação de uma onda é escrita só quando for implementá-la, no mesmo ciclo; o roadmap fica pronto antes, o detalhe não.
- **Teste de aceite e Definition of Done antes do código (F04, F23, F25).** Gravado como regra no `CLAUDE.md`. TDD: teste primeiro; mock no teste de unidade e conector real só no aceite ponta a ponta; o aceite real que "é um write" (criar campanha) é adiado e sempre pausado.
- **notes.md junto da spec (F11, F19, F20, F24).** Arquivo na raiz com achados, decisões, status e próximo passo; atualizado no fim de cada onda e antes de todo `/compact`, junto com a conferência de que a spec está em dia. O ritual de sessão está em 08.
- **"Crie apenas o SDD" (F11).** Dito de forma explícita, para o Claude não sair implementando; a implementação vem em outra sessão.
- **Pesquisa antes do SDD (F10, F14).** Subagentes de pesquisa paralelos, um tema cada (API, OAuth, documentação de MCP), e documentação da API atualizada e guardada no projeto para o Claude não inventar endpoint.
- **Template genérico primeiro, personalização depois (F19)** como resposta padrão às perguntas do plano.
- **Limite: design não se reproduz por spec (F27).** A spec descreve função, não aparência; para visual, referência de imagem.

## Passo a passo (o método que ele repete nos projetos de F49 e F50)

1. **Conversar antes do `/plan`, com Opus.** "Não quero desperdiçar token com o planejamento": primeiro se chega ao melhor caminho na conversa. O prompt descreve entrada e saída explícitas e termina com algo como: "primeiro vamos apenas conversar; no passo seguinte ativo o plan mode para o spec step by step" + `ultrathink`.
2. **Deixar o Claude levantar riscos e perguntas.** No dossiê, ele apontou "o elefante na sala" (LinkedIn sem API pública) e pediu decisões: escopo geográfico, uso de CNPJ, produto ou ferramenta pessoal, repo novo ou atual.
3. **O humano decide o que é de negócio.** "Não pode deixar tudo na mão dele." Nas perguntas técnicas de múltipla escolha do plan mode, dá para responder "use o recomendado".
4. **`/plan` + `ultrathink`** gera o spec step by step. No Desktop, escolhe-se modo de planejamento e esforço máximo no seletor (F50).
5. **Executar por etapas (ondas), em sessão limpa,** seguindo o spec. "O plano já existe, ele só vai seguir" (F50). Uma onda por vez; detalhar a spec da onda só na hora (F23).
6. **Verificar cada etapa** contra o spec antes da próxima: testes de aceite verdes, depois commit atômico da onda (F24, F25).
7. **Atualizar o spec, os docs e o `notes.md`** com o que foi feito e o próximo passo, antes de sair da sessão ou de compactar (F19, F20, F24).
8. **Ajuste depois: sub-spec,** em vez de reescrever tudo. Depois de um erro grande, a sub-spec do que falta sai de uma sessão limpa (F21).
9. **Pedido grande que quebra: fatiar por seção** (F29).

## Modelos (quase literais, reconstruídos da fala, conferir)

**Prompt de arranque de projeto (F50):**

```text
Vamos criar [o quê] usando [ferramenta ou MCP]. Já testei e [o que funciona].
Stack: [front, back]. Em produção: [serviços]. [Restrições: free tier, privado etc.]
Foco agora: [a fase].
[cola a conversa ou o teste anterior como referência]
Limitação conhecida: [o que não funciona e a alternativa].
Monte o Spec-Driven Development em formato step by step.
Precisamos definir e criar: [peças]. Deixo com você.
```

**Sub-spec de ajuste (F50):**

```text
Atualize o spec com o que fizemos até agora e crie um sub-spec de ajuste:
- trocar [X] por [Y];
- criar subagent "[nome]" que faz [tarefa] usando os exemplos da pasta [pasta];
- corrigir: [o que saiu errado]; o correto é [o esperado].
```

**Regra que ele tentou gravar na memória (F49):**

```text
Sempre antes de começar a codar uma task, planeje e crie spec driven development
e ADR (decisão de arquitetura), e documente o que foi feito e o que será feito.
```

**Estrutura de docs (F42, F43, F15, F23, F24):**

```text
docs/
  spec/        roadmap de ondas, DAG de dependências, spec de cada onda e sub-specs
  decisoes/    ADRs numerados
  bugs/        bugs consolidados com logs, por sistema (F15)
  ...          demais documentos por tema
notes.md       na raiz: achados, decisões, status, próximo passo (versionado)
```

**Fechamento de onda (F24, quase literal):** gate verde, commit atômico, "registre com calma o que foi feito e o status atual" no `notes.md`, conferir a spec, `/compact`, próxima onda.

**Par de specs dev e prod (F08, F11):** a spec de desenvolvimento local e a de produção são documentos separados; a de produção nasce em sessão própria, depois que o MVP local passou no teste.

```markdown
# ADR-001: <decisão>
- Data:
- Contexto: (momento do negócio, restrições)
- Decisão:
- Alternativas consideradas e por que não:
- Consequências:
```

**Roteiro de manutenção quando uma API muda (F02):**

```text
1. "Pesquise a documentação de [sistema] sobre a versão X."   (subagente de pesquisa)
2. "Verifique incompatibilidade com o sistema atual."          -> lista do que quebra
3. "Planeje o ajuste."                                          -> plano
4. [humano revisa o plano e aprova]
5. "Implemente."
6. Registrar com data: "em [data] houve atualização de [X] e o ajuste foi [Y]."
```

**Exemplos que ensinam (F49, F50):** guardar exemplos no projeto, não colar no chat, com nome que diz o papel (`ads-1x1-example`, `ads-9x16-example`), e citar com `@arquivo`. "A IA é inteligente, mas não é vidente."

**MVP de 15 dias (F02):** um MVP em 15 dias, com check-in semanal curto ("se não tiver desafio, você chega em casa e deita"). Prompt de ideação dele: "Estou querendo desenvolver uma aplicação focada em [público] para [tema], gamificada e com IA." Depois, escolher pela experiência de quem conhece o problema.

## Quando usar

- Toda coisa nova com mais de um passo: agente, skill, automação, reorganização de pastas.
- Toda mudança em sistema de que outras peças dependem (o roteiro de manutenção).
- Decisão que alguém vai perguntar "por que é assim?" daqui a seis meses: ADR.

## Erros comuns

- Pular a conversa e ir direto ao `/plan`: o plano sai com a primeira ideia, não com a melhor.
- Deixar o Claude decidir escopo de negócio.
- Planejar e executar na mesma sessão: o agente executa alternativas que ele mesmo descartou, porque continuam no contexto (F32).
- Spec que não é atualizado: vira documento morto.
- Pular a aprovação humana do plano (etapa 4 do roteiro de manutenção). É ela que evita estrago. Ele mesmo aprova plano sem ler "porque conhece a spec" (F08, F19); com spec de terceiro, nunca.
- Confiar nos testes que o próprio Claude escreveu (F10).
- Paralelizar onda que está no caminho crítico (F24).
- Compactar sem atualizar spec e `notes.md` antes (F19).
- Usar produção como ambiente de teste (F28): contradiz o Verify.
- Esperar que a spec reproduza um design (F27).

## Uso no cérebro do Marcos / Comercial

- **Mini-spec antes de criar ou alterar agente `comercial-*` ou skill** (proposta): intenção; comportamentos (lê X, propõe Y, nunca grava sem o sim); contrato (quais tools MCP pode usar); casos de uso (frases do Marcos que o acionam); como verificar sem tocar em lead real. Cinco linhas bastam.
- **Decisões do Comercial:** hoje moram na seção "Decisões" de [[arquivo/comercial/diario]] (por exemplo, agentes só de leitura). Proposta: quando crescerem, uma pasta `comercial/decisoes/` com um ADR curto por decisão, e o diário apontando para ela (um fato num lugar só).
- **Roteiro de manutenção** quando mudar o CRM, os campos do negócio ou o playbook: ler o que mudou, ver que agentes e skills dependem disso, planejar, o Marcos aprovar, editar, registrar em [[arquivo/comercial/aprendizados]] com data.
- **Sub-spec de ajuste** para corrigir um agente sem reescrever: uma seção "Ajustes" no próprio `.md` do agente, com o que mudou e por quê.
- **MVP do Comercial** em 15 dias sobre uma dor real (triagem de negócios sem próximo passo, resumo pós-reunião), só leitura e proposta. Ideias em [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa]].
- **Ondas em trabalho longo do cérebro** (reorganização de pastas, migração de notas, processamento de curso): roadmap curto, uma onda por sessão, `notes.md` de passagem fora do git quando tiver dado sensível, e critério de aceite de cada onda escrito antes.
- **Teste de aceite antes de mexer em agente ou skill:** as frases do Marcos que devem acionar, o que deve sair e o que nunca pode acontecer (gravar, enviar). É o "Definition of Done" do mini-spec.

## Origem por aula

- F02 (roteiro de manutenção, MVP de 15 dias, prompt de ideação): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
- F30, F31, F32 (Docs as Code, spec como segredo, plano e execução separados): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/01-fundamentos]]
- F41, F42 (Spec, Plan, Build, Verify; docs como memória viva): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/03-escala]]
- F43 (ADR): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/04-arquitetura-e-projetos]]
- F49 (conversa antes do /plan, perguntas de escopo, regra de spec e ADR): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais]]
- F50 (prompt de arranque, sub-spec de ajuste, exemplos com nome descritivo): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents]]
- F04 (teste antes do código): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
- F08, F10, F11, F14, F15, F17 (par de specs dev e prod, pesquisa paralela antes do SDD, "crie apenas o SDD", notes.md com decisões, documentação local, ondas por branch, docs/bugs): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/08-imersao-aquecimento-mcp-e-ads]]
- F18 a F28 (ADR com SDD, template genérico primeiro, ondas com gate, DAG e caminho crítico, just-in-time spec, Definition of Done, TDD com mock, design fora da spec, produção como teste): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/09-imersao-agencia-partes-1-a-3]]
- F29 (fatiar por seção, stack decidida antes): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/10-desafio-mvp15]]
