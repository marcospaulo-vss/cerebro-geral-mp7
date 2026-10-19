---
tipo: nota
curso: claude-code-architect
tema: skill x conector, estrutura do SKILL.md, descrição que aciona, skill que vira comando, skill com referência visual
atualizado: 2026-10-19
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
- **Exemplos dele:** commit, criar campanha no Facebook, gerar imagem por API, verificação de segurança, "como gravar no banco", carrossel com fonte, dimensões e cores definidas (F38, F49). O template pago dele traz skills de commit, debug, design de front, revisão, scan de segurança, docs de spec, UX e vertical slice (F50; produto à venda, citado só como checklist).

## Estrutura

```text
.claude/skills/<nome-da-skill>/SKILL.md
```

```markdown
---
name: nome-da-skill
description: O que faz e quando usar, em 1 a 3 frases objetivas, com as palavras que o usuário realmente diz.
---

# Nome da skill

Instruções detalhadas (só lidas quando a skill é acionada).
Passos, formato de saída, o que nunca fazer.
```
(reconstruído da fala, conferir na documentação atual os campos aceitos no frontmatter)

## Passo a passo para criar uma skill

1. **Confirmar que é skill.** Repetiu a tarefa três vezes e ela tem um "jeito certo"? É skill. Precisa de acesso a sistema? É MCP. Precisa acontecer sempre, sem depender do modelo? É hook (04).
2. **Escrever a descrição primeiro.** Inclua o resultado e as frases-gatilho reais ("fechei negócio com fulano", "prepara a ligação").
3. **Escrever o corpo**: passos, fonte de cada dado, formato da saída, limites ("nunca grava", "só propõe").
4. **Apontar para a fonte única** em vez de copiar: a skill de carrossel lê as regras visuais de um arquivo, não as repete (F49).
5. **Exemplos com nome descritivo** numa pasta (`exemplos/`), referenciados com `@arquivo`. "A IA é inteligente, mas não é vidente" (F49, F50).
6. **Testar** pedindo a tarefa com palavras diferentes e vendo se ela aciona; ajustar a descrição se não acionar.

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

## Uso no cérebro do Marcos / Comercial

- **Já existe:** uma skill, `.claude/skills/registrar-pessoa/`, com descrição que cita frases reais do Marcos. Observação: o corpo dela fala em `pessoal/pessoas/`, mas o `CLAUDE.md` e o repo usam `pessoas/` na raiz. Vale corrigir (proposta).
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
