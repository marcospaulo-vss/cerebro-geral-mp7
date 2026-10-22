---
tipo: copy
canal: e-mail (ActiveCampaign)
projeto: sem-atm-27-2026-10
status: v2 (22/10/2026): foto, identidade e biografia da Dra. Elaine; botão em teste A, B e C
atualizado: 2026-10-22
---

# E-mail de onboarding · ATM 2 da Dra. Elaine

Voltar: [[projetos/grupo-participa/elaine/atm-2-2026-10/README|ATM 2 Elaine]]. HTML: `pecas/emails/onboarding_a.html`, `_b.html`, `_c.html` (gerados por `pecas/fonte/gera-email.js`); prévia em `pecas/emails/prints/onboarding_a.jpg`. Identidade e fotos: [[projetos/grupo-participa/elaine/referencias/README|referências da Dra. Elaine]].

**Automação:** 630 `[sem-atm-27-2026-10] ONBOARDING`. Gatilho: entrou na lista 640 → tag 912 → teste dividido em 3 caminhos iguais, um e-mail por versão do botão. Inativa até ser ligada no construtor (a API não ativa).
**Remetente:** Elaine Montenegro · apoio@advmais.com.
**Assunto:** Inscrição confirmada: terça, 27/10, às 19h30.
**Pré-cabeçalho:** Sou eu, a Dra. Elaine, do Seminário de Estruturação Patrimonial da Família. Falta um passo para terça, 27/10.

## Teste A, B e C (só muda o botão)

| Versão | Botão | Hipótese | Medida |
|---|---|---|---|
| A | QUERO ENTRAR NO GRUPO AGORA → | Ação direta | `utm_content=botao_a` |
| B | RECEBER O LINK DA REUNIÃO → | O benefício (o link) | `utm_content=botao_b` |
| C | SIM, QUERO PROTEGER MEU LEGADO → | Identidade de guardião do legado | `utm_content=botao_c` |

Vence a versão com mais cliques por envio (relatório da campanha de cada caminho) e mais entradas no grupo pelo `utm_content`.

## Estrutura (bem chamativo)

1. Cabeçalho escuro com o nome dela e a **foto pequena num canto** (sem foto grande, pedido de 22/10).
2. Barra de progresso **"Sua inscrição está 98% concluída"** (Érico) e o título "Falta só 1 passo: *entre no grupo.*"
3. Texto na voz dela, lembrando quem ela é (a base é antiga):

> Olá, %FIRSTNAME%,
>
> Aqui é a Dra. Elaine Montenegro. Talvez você se lembre de mim do **Seminário de Estruturação Patrimonial da Família**, quando eu abri a caixa preta do inventário e mostrei por que tantas famílias perdem parte do que construíram a vida inteira.
>
> A sua inscrição na Reunião com os Guardiões do Legado está registrada. Nessa reunião fechada, eu vou mostrar uma nova oportunidade para proteger o patrimônio da sua família.
>
> [DIA Terça, 27/10 · HORÁRIO 19h30 de Brasília · ONDE Zoom]
>
> **O link de acesso sai pelo grupo oficial no WhatsApp**, um pouco antes de começarmos. É lá, e só lá, que eu libero a entrada. Quem não está no grupo não recebe o link e acaba perdendo.
>
> **[BOTÃO A, B ou C]**
>
> Só eu e a minha equipe falamos por lá. Não é grupo de conversa, é o seu canal de acesso ao encontro.

4. Cartão escuro **"Quem vai estar com você"** (só texto): advogada há quase 20 anos, especialista em estruturação patrimonial da família, vice-presidente da Comissão de Estruturação de Ativos e Negócios da OAB Barra, sócia do Carvalho de Sá & Montenegro e apresentadora do Seminário. Frase dela: "O patrimônio não destrói as famílias. O que destrói é a falta de organização."
5. Fecho com o **botão de novo**:

> Lembra do que eu sempre digo? Amar não é só sentir, é agir. É uma noite só, e vale muito você estar comigo ao vivo.
>
> **[BOTÃO]**
>
> Um beijo no coração de cada um de vocês. Fiquem com Deus.
> Dra. Elaine Montenegro

Regras conferidas (README §3): sem holding, blindagem, aula, replay ou travessão; dia, hora e onde; biografia só com fatos validados.

**Imagens:** hospedadas no gist secreto do Marcos Paulo (temporário). Antes de reaproveitar em outro evento, subir no Content Manager do ActiveCampaign.
