---
tipo: nota
curso: claude-code-architect
tema: skill x conector, estrutura do SKILL.md, descrição que aciona, skill que vira comando, skill com referência visual
atualizado: 2026-10-20
---

# 03. Skills: os superpoderes

Skill é uma habilidade "do meu jeito": como fazer commit, como gerar um carrossel, como checar segurança. Entra na sessão só pelo nome e pela descrição e é lida inteira quando o Claude decide usar. Onde está o resto:

- Peso fixo das descrições somado ao do `CLAUDE.md` e dos MCPs: [[cerebros_referencias/Bruno_Bracaioli/frameworks/08-sessao-contexto-e-custo]].
- Auditar skill de terceiro antes de instalar: [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]].
- Conector (MCP), que é acesso e não método: [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp]].

## O que é

- **Skill x conector (F33).** A skill descreve *como fazer* (como escrever o e-mail); o conector ou MCP é *como acessar* um serviço (a caixa do Gmail). Ao criar algo novo, a pergunta é: é método (skill) ou acesso a sistema (MCP)?
- **Carregamento progressivo (F38).** Em cada sessão entra só o trecho de nome e descrição. O corpo é lido quando o Claude decide usar. Por isso a descrição precisa ser "o mais descritiva possível, porém objetiva": quando usar e para quê.
- **Não precisa citar skill no `CLAUDE.md` (F38).** O `CLAUDE.md` fica com o geral; a skill guarda o detalhe.
- **Skill vira comando (F48).** Com a skill `commit` no projeto, aparece `/commit`, que analisa as mudanças da sessão e prepara o commit.
- **A descrição é o que mais importa (F06, F16).** Diz o que faz, quando usar **e quando não usar**, com exemplos de uso e de não uso (ele fala em três). Truque de F16: escrever na descrição um trecho de "raciocínio simulado", em que o Claude descarta a skill errada e escolhe a certa.
- **Nomes que não se confundem (F16).** Na questão da prova CCAF sobre duas skills ambíguas, a resposta certa é renomear e separar, não juntar. Caso real dele: chamou uma skill de nome parecido e saiu o tema errado do carrossel, porque a instrução certa morava num Projeto do claude.ai.
- **Custo fixo de cada descrição (F03, F04, F18).** Toda descrição de skill (do usuário e do projeto, somadas) vai em toda requisição. "Peguei um pack com 500 skills... o cara manda um oi e acaba a cota." Plugins e marketplaces são fonte escondida de skills (F06).
- **Execução validada vira skill (F09, F15, F21, F22, F26, F27).** "Faz uma vez, funcionou, vira skill." Ele faz a tarefa à mão na conversa, corrige até acertar e então pede "crie uma skill com todos os aprendizados que tivemos". Em F09 usa `/fork` para gerar a skill num ramo, sem poluir a conversa principal.
- **Uma skill por cliente ou por caso, agente generalista que escolhe a skill (F09, F25, F28).** O agente guarda o *como*; a skill guarda os dados e o jeito daquele cliente.
- **Skill de domínio lida junto com o MCP (F24).** A skill impõe regra sobre a tool ("não duplicar sem OK") que o MCP sozinho não tem.
- **Skill leva junto o que usa (F27).** Imagens de referência e especificações ficam na pasta da skill; se ela roda em outra máquina, os arquivos têm de estar lá. Ao compactar uma skill para levar, sem `node_modules` nem `venv` (F04).
- **Exemplos dele:** commit, criar campanha no Facebook, gerar imagem por API, verificação de segurança, "como gravar no banco", carrossel com fonte, dimensões e cores definidas (F38, F49). O template pago dele traz skills de commit, debug, design de front, revisão, scan de segurança, docs de spec, UX e vertical slice (F50; produto à venda, citado só como checklist).

## Estrutura

```text
.claude/skills/<nome-da-skill>/SKILL.md
```

```markdown
---
name: nome-da-skill
description: O que faz e quando usar, em 1 a 3 frases objetivas, com as palavras que o usuário realmente diz. Não use para <caso parecido>; para isso, <outra skill>.
disable-model-invocation: true   # opcional: só roda quando chamada à mão (/nome-da-skill)
context: fork                    # opcional: roda em contexto separado
---

# Nome da skill

Instruções detalhadas (só lidas quando a skill é acionada), no imperativo.
Passos, formato de saída, o que nunca fazer.
```
(reconstruído da fala de F03, F06 e F16; conferir na documentação atual os campos aceitos no frontmatter)

**`context: fork` ou subagente? (F03, F06, F16)** Em F06 ele desaconselha o `fork` na skill: isolar contexto é papel do subagente, e a skill guarda o método. Em F16 ele mesmo cita o `fork` para isolar. Regra que fica: se o que importa é não poluir a sessão com o caminho, use subagente com a skill atribuída; o `fork` serve quando a skill precisa rodar limpa sem herdar tentativas da conversa.

**Pastas opcionais (F06):** `scripts/` e `assets/` dentro da pasta da skill. Tudo em `.claude/skills/` do projeto vai para o git.

**Tamanho:** no slide de F06, "menos de 5 mil palavras"; a orientação oficial costuma falar em manter o `SKILL.md` abaixo de cerca de 500 linhas e jogar o detalhe para arquivos de referência. Prefira o número oficial.

## Passo a passo para criar uma skill

1. **Confirmar que é skill.** Repetiu a tarefa três vezes e ela tem um "jeito certo"? É skill. Precisa de acesso a sistema? É MCP. Precisa acontecer sempre, sem depender do modelo? É hook (04).
2. **Checar o que já existe.** Procurar nas skills do projeto e do usuário uma que já faça isso ou tenha nome parecido; se existir, melhorar a existente ou renomear para não confundir (F16). Regra do cérebro: procure antes de criar.
3. **Fazer a tarefa uma vez de verdade.** Na conversa, até dar certo; a skill nasce do que funcionou, não do zero (F09, F21, F22). Se a conversa está longa, `/fork` e gerar a skill no ramo (F09).
4. **Escrever a descrição primeiro.** Inclua o resultado, as frases-gatilho reais ("fechei negócio com fulano", "prepara a ligação") e quando **não** usar (F06, F16).
5. **Escrever o corpo**: passos, fonte de cada dado, formato da saída, limites ("nunca grava", "só propõe").
6. **Generalizar e pôr pre-flight (F15).** A skill tirada de uma conversa tende a congelar o caso concreto (o nome, o valor daquele dia). Trocar o específico por parâmetro e pôr no início uma checagem de estado ("já existe? não duplicar sem OK").
7. **Apontar para a fonte única** em vez de copiar: a skill de carrossel lê as regras visuais de um arquivo, não as repete (F49).
8. **Exemplos com nome descritivo** numa pasta (`exemplos/`), referenciados com `@arquivo`. "A IA é inteligente, mas não é vidente" (F49, F50).
9. **Testar numa sessão nova,** nunca na que criou a skill (F09, F15): quem escreveu não deve testar (viés de autoteste, ver 05). Pedir a tarefa com palavras diferentes e ver se ela aciona; ajustar a descrição se não acionar.

**Saída versionada (F49):** a skill de carrossel grava em `images/carrossel/<tema>/v<n>/`, com versão auto-incrementada, para nunca sobrescrever peça aprovada.

## Quando usar

- Tarefa que se repete e tem padrão (o "três vezes vira skill" do `CLAUDE.md` do cérebro).
- Método que depende de regras de outro arquivo (marca, playbook): a skill lê o arquivo e aplica.
- Quando o `CLAUDE.md` está crescendo com "como fazer": mover o detalhe para skill.

## Erros comuns

- Descrição vaga ("ajuda com vendas"): não aciona, ou aciona na hora errada.
- Muitas skills "porque sim": "30 skills que vão transformar seu Claude é marketing" (F48). Cada descrição custa tokens em toda sessão.
- Copiar regra de outro arquivo para dentro da skill: as duas cópias divergem.
- Instalar skill de terceiro sem ler (é texto que manda o modelo agir, e pode trazer script).
- Usar skill para o que precisa acontecer sempre (isso é hook).
- Duas skills com nomes ou descrições parecidas: o Claude escolhe a errada (F16).
- Salvar a skill gerada de uma conversa sem revisar: ela congelou o caso e quase duplicou campanha e orçamento (F15).
- Testar a skill na mesma sessão que a criou (F09).
- Pôr dado sensível (token, número de envio, dado de lead) em skill do projeto, em `assets/` ou `scripts/`: vai para o git (F06).
- Skill que depende de arquivo que não viaja com ela (F27).

## Uso no cérebro do Marcos / Comercial

- **Já existe:** skills no projeto (`registrar-pessoa`, `registro-disparo-api`, as de estratégia e os `arquiteto-claude-*`) e no usuário (whatsapp-template-utility, arte-mensageria, email-activecampaign e outras). A `registrar-pessoa` já aponta para `pessoas/` na raiz.
- **Auditoria de peso (F03, F04, F18):** cada descrição custa em toda conversa. Revisar descrições longas, nomes parecidos (as estratégias e o `conselho-de-especialistas` aparecem no projeto e no usuário) e acrescentar "quando não usar" onde há vizinhas (proposta).
- **Teste em sessão nova** de toda skill criada ou alterada, com frases que o Marcos realmente diz.
- **Candidatas pela regra dos três usos** (propostas, detalhe em [[cerebros_referencias/Bruno_Bracaioli/aplicacao-participa]]):
  - resposta a objeção que sempre consulta o playbook do CRM e cita a seção, sem inventar preço;
  - checklist pós-reunião no formato dos campos do negócio;
  - carrossel de holding em `conteudo/`, lendo cores e fontes de `marca/` (fonte única), com saída versionada;
  - commit do cérebro (repo certo, nunca `empresa/` a partir da raiz, mensagem padrão).
- **Dado de lead nunca vira exemplo de skill.** Exemplo de objeção ou de follow-up só escrito à mão ou anonimizado (`objecao-preco-exemplo-bom.md`).

## Origem por aula

- F33 (skill x conector): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/01-fundamentos]]
- F38 (skills, carregamento progressivo, descrição): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/02-configuracoes]]
- F48, F49 (skill vira comando, 30 skills é marketing, skill de carrossel, exemplos e saída versionada): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/05-projetos-reais]]
- F50 (estrutura de `.claude/` do template, exemplos com nome descritivo): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/06-meta-team-agents]]
- F03, F04 (frontmatter com fork, pack de 500 skills, custo fixo, compactar sem node_modules): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/07-imersao-agencia-e-lives]]
- F06, F09, F15, F16 (quando usar e não usar, disable-model-invocation, fork x subagente, /fork, teste em sessão nova, generalizar e pre-flight, nomes inequívocos): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/08-imersao-aquecimento-mcp-e-ads]]
- F18, F21, F22, F24, F25, F26, F27, F28 (poucas skills, deu certo vira skill, skill de domínio com MCP, skill por cliente, skill leva seus arquivos): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/09-imersao-agencia-partes-1-a-3]]
