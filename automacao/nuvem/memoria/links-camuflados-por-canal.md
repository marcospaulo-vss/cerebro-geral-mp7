---
name: links-camuflados-por-canal
description: "Slug de link rastreado (Switchy) nunca expõe a estrutura interna (cpl3-grupo-01); usar chamada de copy + sufixo curto do canal (-g, -ap, -e, -s), em todos os projetos"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 02fec86b-8dfe-46c1-90a7-137ba0864211
  modified: 2026-11-11T13:40:33.756Z
---

Todo link rastreado (Switchy ou outro encurtador) leva um slug **camuflado e com cara de copy**, nunca a estrutura interna da régua (`cpl3-grupo-01`, `cpl2-api-04`, `dia-3`). O slug é uma chamada curta ligada ao momento ou ao gancho da peça, e termina com o sufixo do canal:

| Canal | Sufixo | Exemplo |
|---|---|---|
| Grupo | `-g` | `ultimo-dia-g`, `sala-aberta-g`, `30-dias-g` |
| API | `-ap` | `ultimo-dia-ap` |
| E-mail | `-e` | `ultimo-dia-e` |
| SMS | `-s` | `ultimo-dia-s` |

- Vale para **todos os projetos** (Patrimônio Brasil, Holding Total, seminários, ATMs): ele manda a tag do evento e eu crio os slugs assim. A tag do evento continua na UTM (`utm_campaign`), não no slug.
- Não engessar: nada de `dia-2`, `dia-3`, `peca-4`. Cada slug é uma chamada própria (`chame-a-familia-g`, `ainda-da-tempo-g`), uma por peça, para os cliques continuarem separados por peça.
- Prioridade onde o link aparece para o lead: grupo e corpo do e-mail. Na API o link fica no botão do template aprovado (não aparece); só muda em template novo.
- Peça já enviada fica com o link que saiu (não reenvia). A UTM `utm_content` repete o slug.
- O Switchy só aceita letras, números e hífen no slug (sem espaço ou acento).

**Why:** em 11/11/2026 o Marcos Paulo viu os disparos com `cpl3-grupo-01` no link: "preciso que você camufle isso... até o link é trabalhado", e pediu como regra para toda ferramenta e todo projeto.

**How to apply:** ao criar links de peça nova, montar o slug pela copy + sufixo do canal, conferir se está livre no Switchy, gravar em `cpl/links-cpl.tsv` (ou o equivalente do projeto) e usar o mesmo slug nas fórmulas de clique da planilha. Ver [[cliques-switchy-n8n]], [[switchy-acesso]] e [[tag-padrao-evento]].
