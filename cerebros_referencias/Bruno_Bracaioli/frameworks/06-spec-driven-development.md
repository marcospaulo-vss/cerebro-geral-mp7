---
tipo: nota
curso: claude-code-architect
tema: Spec, Plan, Build, Verify; conversa antes do /plan; sub-spec de ajuste; docs/ e ADR; roteiro de manutenção; prompt de arranque; MVP de 15 dias
atualizado: 2026-10-19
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
- **ADR, registro de decisão de arquitetura (F43):** um Markdown por decisão, com o porquê. Útil para investidor e para quem herdar.

## Passo a passo (o método que ele repete nos projetos de F49 e F50)

1. **Conversar antes do `/plan`, com Opus.** "Não quero desperdiçar token com o planejamento": primeiro se chega ao melhor caminho na conversa. O prompt descreve entrada e saída explícitas e termina com algo como: "primeiro vamos apenas conversar; no passo seguinte ativo o plan mode para o spec step by step" + `ultrathink`.
2. **Deixar o Claude levantar riscos e perguntas.** No dossiê, ele apontou "o elefante na sala" (LinkedIn sem API pública) e pediu decisões: escopo geográfico, uso de CNPJ, produto ou ferramenta pessoal, repo novo ou atual.
3. **O humano decide o que é de negócio.** "Não pode deixar tudo na mão dele." Nas perguntas técnicas de múltipla escolha do plan mode, dá para responder "use o recomendado".
4. **`/plan` + `ultrathink`** gera o spec step by step. No Desktop, escolhe-se modo de planejamento e esforço máximo no seletor (F50).
5. **Executar por etapas, em sessão limpa,** seguindo o spec. "O plano já existe, ele só vai seguir" (F50).
6. **Verificar cada etapa** contra o spec antes da próxima.
7. **Atualizar o spec e os docs** com o que foi feito e o próximo passo, antes de sair da sessão.
8. **Ajuste depois: sub-spec,** em vez de reescrever tudo.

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

**Estrutura de docs (F42, F43):**

```text
docs/
  spec/        plano mestre e sub-specs
  decisoes/    ADRs
  ...          demais documentos por tema
```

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
- Pular a aprovação humana do plano (etapa 4 do roteiro de manutenção). É ela que evita estrago.

## Uso no cérebro do Marcos / Comercial

- **Mini-spec antes de criar ou alterar agente `comercial-*` ou skill** (proposta): intenção; comportamentos (lê X, propõe Y, nunca grava sem o sim); contrato (quais tools MCP pode usar); casos de uso (frases do Marcos que o acionam); como verificar sem tocar em lead real. Cinco linhas bastam.
- **Decisões do Comercial:** hoje moram na seção "Decisões" de [[comercial/diario]] (por exemplo, agentes só de leitura). Proposta: quando crescerem, uma pasta `comercial/decisoes/` com um ADR curto por decisão, e o diário apontando para ela (um fato num lugar só).
- **Roteiro de manutenção** quando mudar o CRM, os campos do negócio ou o playbook: ler o que mudou, ver que agentes e skills dependem disso, planejar, o Marcos aprovar, editar, registrar em [[comercial/aprendizados]] com data.
- **Sub-spec de ajuste** para corrigir um agente sem reescrever: uma seção "Ajustes" no próprio `.md` do agente, com o que mudou e por quê.
- **MVP do Comercial** em 15 dias sobre uma dor real (triagem de negócios sem próximo passo, resumo pós-reunião), só leitura e proposta. Ideias em [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa]].

## Origem por aula

- F02 (roteiro de manutenção, MVP de 15 dias, prompt de ideação): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
- F30, F31, F32 (Docs as Code, spec como segredo, plano e execução separados): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/01-fundamentos]]
- F41, F42 (Spec, Plan, Build, Verify; docs como memória viva): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/03-escala]]
- F43 (ADR): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/04-arquitetura-e-projetos]]
- F49 (conversa antes do /plan, perguntas de escopo, regra de spec e ADR): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais]]
- F50 (prompt de arranque, sub-spec de ajuste, exemplos com nome descritivo): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents]]
