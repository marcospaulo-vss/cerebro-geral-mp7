---
tipo: plano
projeto: sem-atm-27-2026-10
canal: e-mail (ActiveCampaign)
status: estrutura pronta; importação e envio esperam o ActiveCampaign voltar (fora do ar desde 22/10 08h18)
atualizado: 2026-10-22
fonte: empresa/projetos/2026-10-atm-elaine-1/concepcao.md (4 e-mails de reativação, um por dia); planilha "Links e UTM's", aba Seminário ATM; empresa/mentores/elaine-montenegro.md; cerebros_referencias/Leandro_Ladeira/frameworks/04-email.md
---

# Estratégia de e-mail · ATM 2 da Dra. Elaine (22 a 27/10)

Voltar: [[projetos/grupo-participa/elaine/atm-27-2026-10/README|ATM 2 Elaine]]. API é outro público e outro arquivo: [[projetos/grupo-participa/elaine/atm-27-2026-10/planos/api|estratégia de API]].

## 1. Em uma tela

| | |
|---|---|
| **Público** | **L1 base fria, 94.344 e-mails** (só e-mail, nunca API). Os e-mails da L2 (1.652) e da L3 (1.751) também podem entrar, com a mesma régua |
| **Ferramenta** | Sempre o **ActiveCampaign**. Remetente: Elaine Montenegro · apoio@advmais.com |
| **Regra de ouro** | Tirar quem já se inscreveu (lista 640) antes de cada envio. Só quem não se inscreveu recebe o link da página |
| **Fases** (modelo do ATM 1) | Reativação (22 a 25, um e-mail por dia, só conteúdo e CTA sutil no fim), By the way (23, só e-mails da L2), 3 ao cubo (26 e 27 de manhã). Sem "falta 1 hora" e sem "ao vivo" |
| **Formato** | HTML no padrão do onboarding: sem foto grande, a Dra. Elaine num canto do cabeçalho, botão laranja grande, botão repetido no fim. Três assuntos por e-mail |
| **Voz** | Primeira pessoa dela, a história do Rafael em capítulos, "Um beijo no coração de cada um de vocês. Fiquem com Deus." |

## 2. Estrutura no ActiveCampaign (montar quando ele voltar)

| O quê | Nome | Situação |
|---|---|---|
| Lista da L1 | `[sem-atm-27-2026-10] L1 BASE FRIA` | a criar. **Conferir antes o limite de contatos**: em 15/10 a conta estava em ~90%, e boa parte da L1 já deve estar no AC pelas listas antigas da Elaine (456, 472, 496, 505, 562) |
| Lista dos e-mails da L2 e da L3 | `[sem-atm-27-2026-10] L2 BASE QUENTE` e `[sem-atm-27-2026-10] L3 MQL` | a criar |
| Supressão | lista 640 (inscritos) como exclusão em toda campanha | já existe |
| Campanhas | `[sem-atm-27-2026-10] E-MAIL · E1 · BASE · v1` até `E6` | a criar |

**A L1 tem 94 mil linhas.** Para importar preciso do CSV no Mac (aba Contatos da planilha da L1), ou a importação é feita pela tela do AC, direto do Google Sheets. Os CSVs da L2 e da L3 já estão em Downloads e servem para as listas de e-mail delas.

## 3. Linha do tempo

Horários de Brasília. No AC, agendar 2h antes (a tela mostra Chicago) e conferir o horário lido de volta.

| Dia | Hora | Fase | E-mail | Para quem | Link (encurtado da planilha) |
|---|---|---|---|---|---|
| qui 22/10 | 18h00 | Reativação | **E1** · Lembra do Rafael? | L1 (+ L2 e L3) | `o.guardioesdolegado.com.br/atm1-rtv-email` |
| sex 23/10 | 08h00 | Reativação | **E2** · O que eu não contei no Seminário | L1 e L3 | `atm1-rtv-email` |
| sex 23/10 | 08h00 | By the way | **E2-BTW** · Um caso real que você precisa ver | e-mails da L2 | `o.guardioesdolegado.com.br/atm1-btw-email` |
| sáb 24/10 | 09h00 | Reativação | **E3** · O relógio | todos | `atm1-rtv-email` |
| dom 25/10 | 17h00 | Reativação | **E4** · As três famílias | todos | `atm1-rtv-email` |
| seg 26/10 | 08h00 | 3 ao cubo | **E5** · Amanhã, às 19h30 | todos | `o.guardioesdolegado.com.br/atm1-3x3-email` |
| ter 27/10 | 08h00 | 3 ao cubo | **E6** · É hoje, às 19h30 | todos | `atm1-3x3-email` |

O Ladeira recomenda até ~5 convites para a lista toda. Aqui são 6 envios, mas os 4 primeiros são capítulos de conteúdo, com o convite só no fim. Se a taxa de descadastro passar de 0,5% num envio, corta um.

## 4. Textos

Todos em [[projetos/grupo-participa/elaine/atm-27-2026-10/copy/email/reativacao|copy/email/reativacao]].

## 5. Projeção e medida

- Referência do ATM de julho: reativação de quinta a domingo com 4% de abertura. Setembro: 4% a 5% de abertura e 0,05% de clique, com até 3.000 falhas por envio. **Não contar com o e-mail para encher a reunião**: ele sustenta a lembrança da Elaine e pega quem não está na API.
- Medir por envio: abertura por assunto (A, B e C), cliques, descadastros e inscrições com `utm_source=ActiveCampaign` nas 3 horas seguintes.
- Registrar cada envio na aba E-MAIL da planilha e no `notas.md`.

## 6. O que falta

1. O ActiveCampaign voltar (está fora do ar, erro 522, desde 22/10 08h18).
2. Conferir o limite de contatos e importar a L1 (CSV no Mac ou importação pela tela do AC).
3. Aprovar os textos. Depois eu gero o HTML dos 7 e-mails (mesmo gerador do onboarding) e agendo.
4. Se o E1 não sair na quinta por causa do AC, a régua anda um dia: E1 na sexta, e o E2 junta com o E3 no sábado.
