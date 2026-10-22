---
tipo: copy
canal: e-mail (ActiveCampaign)
projeto: sem-atm-27-2026-10
status: aprovado pelo Marcos Paulo em 22/10/2026
atualizado: 2026-10-22
---

# E-mail de onboarding · ATM 2 da Dra. Elaine

Voltar: [[projetos/grupo-participa/elaine/atm-2-2026-10/README|ATM 2 Elaine]]. Modelo: o e-mail do ATM 1 (automação 622, mensagem 6654: 474 envios, 97 aberturas, 10 cliques).

**Automação:** `[sem-atm-27-2026-10] ONBOARDING`. Gatilho: entrou na lista 640 `[sem-atm-27-2026-10] LEADS`. Ações: tag `[sem-atm-27-2026-10] LEAD` (912) e envio imediato deste e-mail. **Criada em 22/10: automação 630, campanha 3622, mensagem 6842** (HTML em `pecas/emails/onboarding_v1.html`). Teste enviado para o Marcos Paulo. **Inativa: a API não ativa, falta ligar no construtor** (https://drmarciosa79109.activehosted.com/app/builder/630).
**Remetente:** Elaine Montenegro · apoio@advmais.com (o mesmo do ATM 1).
**Campanha:** `[sem-atm-27-2026-10] E-MAIL · ONBOARDING · LEADS · v1`.

> **Hora:** 19h30 (confirmada pelo Marcos Paulo em 22/10). A página de captura ainda diz 19h: precisa ser corrigida.

## Assuntos (A, B e C) e pré-cabeçalho

| | Assunto |
|---|---|
| A (direto) | Inscrição confirmada: terça, 27/10, às 19h30 |
| B (nome) | %FIRSTNAME%, falta só um passo para terça |
| C (curiosidade) | O link da reunião de terça sai só no grupo |

**Pré-cabeçalho:** Entre agora no grupo oficial. É de lá que eu libero o acesso ao encontro de terça, 27/10.

O teste A/B/C no ActiveCampaign divide a lista em partes. Na automação vai um assunto só: proponho o **A**, e o B e o C ficam para os próximos e-mails.

## Corpo

> **A sua inscrição está confirmada**
>
> Olá, %FIRSTNAME%,
>
> A sua inscrição na Reunião com os Guardiões do Legado está registrada. Falta só um passo, e ele é o mais importante.
>
> O encontro ao vivo é na **terça-feira, 27/10, às 19h30 (horário de Brasília)**, pelo Zoom.
>
> Nessa reunião fechada, eu vou mostrar uma nova oportunidade para proteger o patrimônio da sua família.
>
> O link de acesso sai pelo grupo oficial no WhatsApp, um pouco antes de começarmos. É lá, e só lá, que eu libero a entrada. Quem não está no grupo não recebe o link e acaba perdendo.
>
> **[ ENTRAR NO GRUPO ]**
>
> Só eu e a minha equipe falamos por lá. Não é grupo de conversa, é o seu canal de acesso ao encontro.
>
> É uma noite só, e vale muito você estar comigo ao vivo.
>
> Um beijo no coração de cada um de vocês. Fiquem com Deus.
>
> Dra. Elaine Montenegro
> CSM Estruturação Patrimonial da Família

**Imagem do topo:** foto da Dra. Elaine com o CTA "ENTRAR NO GRUPO" (a mesma da Mensagem 2 do WhatsApp). **Botão:** link do grupo com UTM `utm_source=activecampaign&utm_medium=email&utm_campaign=sem-atm-27-2026-10_onboarding`.

## O que mudou em relação ao ATM 1

- Data, hora e o tema da página ("nova oportunidade para proteger o patrimônio da sua família").
- Saiu "vou abrir uma janela lá dentro que não fica aberta depois": era uma escassez que só se cumpre se houver oferta com prazo. Se for para manter a pré-venda, essa frase volta.
- O encerramento passou a ser o dela ("Um beijo no coração...").
