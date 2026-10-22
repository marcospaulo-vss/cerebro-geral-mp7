---
tipo: copy
projeto: sem-atm-27-2026-10
canal: e-mail (ActiveCampaign)
status: aprovado pelo Marcos Paulo em 22/10/2026
atualizado: 2026-10-22
---

# Onboarding · E-mail · ATM 2 da Dra. Elaine

Voltar: [[projetos/grupo-participa/elaine/atm-27-2026-10/copy/onboarding/README|Onboarding]]. Imagens em `copy/onboarding/imagens/`.

**Automação:** 630 `[sem-atm-27-2026-10] ONBOARDING`. Gatilho: entrou na lista 640 → tag 912 → teste dividido em 3 caminhos iguais, um e-mail por versão do botão. Inativa até ser ligada no construtor (a API não ativa). Divisão em A, B e C pendente: o ActiveCampaign ficou fora do ar em 22/10 de manhã.
**HTML:** `copy/onboarding/html/onboarding_a.html`, `_b.html`, `_c.html` (gerados por `pecas/fonte/gera-email.js`).
**Remetente:** Elaine Montenegro · apoio@advmais.com.
**Assunto:** Inscrição confirmada: terça, 27/10, às 19h30.
**Pré-cabeçalho:** Sou eu, a Dra. Elaine, do Seminário de Estruturação Patrimonial da Família. Falta um passo para terça, 27/10.

![[projetos/grupo-participa/elaine/atm-27-2026-10/copy/onboarding/imagens/email_onboarding_a.jpg]]

### Teste A, B e C (só muda o botão)

| Versão | Botão | Hipótese | Medida |
|---|---|---|---|
| A | QUERO ENTRAR NO GRUPO AGORA → | Ação direta | `utm_content=botao_a` |
| B | RECEBER O LINK DA REUNIÃO → | O benefício (o link) | `utm_content=botao_b` |
| C | SIM, QUERO PROTEGER MEU LEGADO → | Identidade de guardião do legado | `utm_content=botao_c` |

Vence a versão com mais cliques por envio e mais entradas no grupo pelo `utm_content`.

### Estrutura e texto

1. Cabeçalho escuro com o nome dela e a foto pequena num canto (sem foto grande).
2. Barra "Sua inscrição está **98% concluída**" e o título "Falta só 1 passo: *entre no grupo.*"
3. Corpo:

> Olá, %FIRSTNAME%,
>
> Aqui é a Dra. Elaine Montenegro. Talvez você se lembre de mim do **Seminário de Estruturação Patrimonial da Família**, quando eu abri a caixa preta do inventário e mostrei por que tantas famílias perdem parte do que construíram a vida inteira.
>
> A sua inscrição na minha Reunião com os Guardiões do Legado está registrada. Nessa reunião fechada, eu vou mostrar uma nova oportunidade para proteger o patrimônio da sua família.
>
> [DIA Terça, 27/10 · HORÁRIO 19h30 de Brasília · ONDE Zoom]
>
> **O link de acesso sai pelo grupo oficial no WhatsApp**, um pouco antes de começarmos. É lá, e só lá, que eu libero a entrada. Quem não está no grupo não recebe o link e acaba perdendo.
>
> **[BOTÃO A, B ou C]**
>
> Só eu e a minha equipe falamos por lá. Não é grupo de conversa, é o seu canal de acesso ao encontro.

4. Cartão escuro **"Prazer, eu sou a" Dra. Elaine Montenegro**: "Sou advogada há quase 20 anos, especialista em estruturação patrimonial da família. Sou vice-presidente da Comissão de Estruturação de Ativos e Negócios da OAB Barra, sócia do escritório Carvalho de Sá & Montenegro e apresento o Seminário de Estruturação Patrimonial da Família. E eu sempre digo: o patrimônio não destrói as famílias. O que destrói é a falta de organização."
5. Fecho:

> Lembra do que eu sempre digo? Amar não é só sentir, é agir. É uma noite só, e vale muito você estar comigo ao vivo.
>
> **[BOTÃO]**
>
> Um beijo no coração de cada um de vocês. Fiquem com Deus.
> Dra. Elaine Montenegro

As imagens do e-mail estão no gist secreto do Marcos Paulo (temporário). Antes de reaproveitar em outro evento, subir no Content Manager do ActiveCampaign.

### Prévias das três versões

![[projetos/grupo-participa/elaine/atm-27-2026-10/copy/onboarding/imagens/email_onboarding_b.jpg]]

![[projetos/grupo-participa/elaine/atm-27-2026-10/copy/onboarding/imagens/email_onboarding_c.jpg]]
