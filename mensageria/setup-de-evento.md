---
tipo: processo
dominio: mensageria
dono: Marcos Paulo
status: v1 (primeira vez no ATM 2 da Dra. Elaine, 27/10/2026)
atualizado: 2026-10-22
---

# Setup de mensageria de um evento (live, ATM, lançamento)

Volta para [[mensageria/CONTEXT]]. O que montar antes do primeiro disparo de qualquer evento. Primeira aplicação: [[projetos/grupo-participa/elaine/atm-27-2026-10/README|ATM 2 da Dra. Elaine]].

## 1. A tag padrão manda em tudo

Cada evento tem **uma tag padrão** no formato `<produto>-<dia>-<ano>-<mês>` (ex.: `sem-atm-27-2026-10`). Ela vem na frente de **todo** nome:

| Onde | Nome |
|---|---|
| Tag de lead (AC) | `[<tag>] LEAD` |
| Lista de leads (AC) | `[<tag>] LEADS` |
| Automação de onboarding (AC) | `[<tag>] ONBOARDING` |
| Campanha de e-mail (AC) | `[<tag>] E-MAIL · <momento> · <base> · v<n>` |
| Disparo de API (Infobip) | `[<tag>] API · <momento> · <base> · v<n>` |
| Template (Unnichat/Infobip) | `<tag com _>_<momento>_v<n>` (só minúsculas e underscore) |
| Planilha de mensageria | `[<tag>] MENSAGERIA · <evento> · <data>` |
| Campanha do SendFlow | `[<tag>] <Evento> · <função ou público>` (ex.: `[sem-atm-27-2026-10] ATM Dra. Elaine · Outubro (ATM 2)`). Grupos de reativação: `[antigos] <origem>`. Testes: `[teste] …`. Alunos (Aurum, Platina, Diamante, Clínicas, Prime, THB) e ALP ficam com o nome que têm |

## 2. Checklist do setup

1. **Números:** WABA do Unnichat (fluxo de inscrição) e remetentes da Infobip (disparos). Anotar na aba CONFIG, nunca no repositório (a trava bloqueia telefone).
2. **ActiveCampaign:** tag de lead, lista de leads e automação de onboarding (gatilho: entrou na lista → e-mail de confirmação). Campos usados: nome, e-mail, telefone e `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `utm_term`, que já existem na conta. Não criar campo novo por evento. Evento pago com Hotmart: reaproveitar as automações fixas e só atualizar nome e conteúdo, ver [automacoes-activecampaign-por-evento.md](automacoes-activecampaign-por-evento.md).
3. **Unnichat:** template de inscrição (Utilidade, 3 variantes) com botões **Confirmar participação** e **Sair** → Mensagem 1 (pré-agendamento) → Mensagem 2 (foto com CTA + link do grupo + informações). Regras: [[mensageria/template-utility]].
4. **Peças:** sempre foto do especialista com CTA grande no meio + copy embaixo. Cada peça leva para um destino só: página de captura, grupo ou live ([[link-inscrito-vs-nao-inscrito]] na memória).
5. **Planilha de mensageria** (modelo: a do ATM 2 da Elaine): abas CONFIG, NOTAS, API, E-MAIL, GRUPO, API · CONFIRMAÇÃO DE INSCRIÇÃO, E-MAIL · CONFIRMAÇÃO DE INSCRIÇÃO. Toda ação entra na NOTAS e no `notas.md` do projeto na hora.
6. **Grupo:** Sendflow (campanha, 2 grupos de folga, antifraude). Ver [[mensageria/meteorico]].
7. **Aprovação:** copy e imagem no chat antes de subir. Teste no final 1203 de 15 a 10 min antes de todo disparo agendado. Depois do disparo, skill `registro-disparo-api`.

## 3. Ordem

Tag → lista e tag no AC → copies (aprovação) → templates no Unnichat (aprovação da Meta) → automação de onboarding (inativa, teste, ativa) → planilha → grupo → régua.

Se fizer isto pela terceira vez, vira skill (`setup-evento-mensageria`).

## 4. Grupo: ações de nome e descrição, e copy sem horário (26/11/2026)

Regra do Marcos Paulo, vale para todo evento com grupo:

- A comunicação no grupo começa no **Faltam 5**. Aquecimento (lives e vídeos antes) não tem nada no grupo.
- Toda troca de nome ou de descrição é uma **linha própria na aba GRUPO** ("AÇÃO · Trocar nome" / "AÇÃO · Trocar descrição"), com o texto exato na coluna TEXTO DA MENSAGEM, status PENDENTE até sair.
- Faltam 5 a 1: de manhã, antes da mensagem do dia, o nome vira "Seminário · faltam 5 dias" … "Seminário · falta 1 dia".
- Dias do evento: de manhã "Seminário · Dia 1"; perto do início (~19h20) "Seminário · estamos ao vivo"; às 23h59 "Seminário · Dia 2", e assim por diante. Nunca "aula", nunca "sistêmico", nunca "falta 1 hora" no nome.
- **Nenhuma copy nem nome de grupo com horário relativo** ("falta 1 hora", "faltam 2 horas"): usar "daqui a pouco", "em instantes", "em alguns minutos", "em algumas horas".
- O SendFlow põe o "#n" sozinho: o texto do nome vai sem número.
- Descrição pode mudar por fase (faltam, dia N, ao vivo), na voz do especialista e sem promessa.

## 5. As duas planilhas do evento (desde 10/11/2026)

Todo evento novo nasce com duas planilhas, copiadas dos modelos e limpas. Primeira aplicação: HT33 (`projetos/grupo-participa/prof-marcio/holding-total-2026-11/`).

| Planilha | Modelo | Para que serve |
|---|---|---|
| `[<tag>] MENSAGERIA · <evento>` | a do evento mais recente (hoje: HT33, `1z8TQ50Kv2KgT8aH_fbNBwzWPfBSErAclUk2i6l37UZg`) | DASHBOARD, API, E-MAIL, LIGAÇÃO, GRUPO, AGENDA, LISTAS, TEMPLATES, NOTAS, CONFIG, COPIES e RESUMO. Cada envio entra na seção certa, com o status na coluna J |
| `[<tag>] ONBOARDING · <público>, API e grupo` | a do HT33 (`1DjN7qa2EeW90I-WUMQ2yGd1fvhYm4yGD65ZxL6M1Kfo`) | Painel do onboarding: quem se inscreveu ou comprou, recebeu ou não a API, clicou, entrou ou não no grupo, grupo por dia, quem saiu. Atualizada sozinha pelo n8n |

**Passo a passo**
1. Copiar as duas planilhas pelo conector do Google Drive (`copy_file`) para a pasta da mensageria e conferir que a ponte (`planilha.py abas`) abre as duas. Se a cópia cair no Drive de outra pessoa, mover para a pasta compartilhada.
2. **Limpar todos os dados do evento anterior antes de qualquer outra coisa.** A cópia do PB-CLAUDEMP7 trouxe dados de leads do PB, que precisaram ser apagados na hora. Nas abas de canal, apagar as colunas A a L, N, P, R e T a X das linhas de dados, para manter as fórmulas de taxa (M, O, Q e S) e o menu de status.
3. Trocar os títulos das seções, a CONFIG (tag, número, links, IDs dos fluxos), a AGENDA, a LISTAS, a TEMPLATES e as NOTAS pelo novo evento. Gravar com `planilha.py gravar`, uma faixa por vez (o `valores` em lote depende da Sheets API, que está desligada na ponte).
4. Duplicar o fluxo `[holding-total-2026-11] ONBOARDING · PAINEL E COMPRADORES NOVOS` (I4Mo5Z3pgp9tkboI) trocando a planilha de origem, a campanha do SendFlow, as tabelas do n8n e a planilha de destino. O envio a quem é novo fica desligado (`ENVIO_LIGADO = false`) até o template ser aprovado e testado no 1203.

## 6. Copies no Drive, um doc por peça (desde 11/11/2026)

Toda copy aprovada de um evento vai para o Drive do evento, uma peça por Google Doc, em pastas e subpastas. Primeira aplicação: HT33.

- **Onde:** na pasta do evento em Eventos, dentro do funil: `01 - PRÉ-EVENTO › 01.4 - DISPAROS › 01.4.2 - MENSAGERIA`. A `01.4.1` é dos públicos (listas do Victor Hugo).
- **Estrutura:** `fase › canal › dia`. Exemplo: `01 · METEÓRICO M1 › API › Dia 1 · qua 11-11 · convite`, `01 · METEÓRICO M1 › E-MAIL`, `02 · ONBOARDING DOS COMPRADORES › API`. Fase nova vira pasta nova com o próximo número.
- **Fonte da verdade:** o repositório, em `projetos/<cliente>/<professor>/<evento>/copy/<canal>/<fase>.md`. Cada `## COD · título` é uma peça, com os campos `fase`, `pasta`, `data`, `público`, `botão`, `link`, `template`, `status`, `observação` e `linha` (aba!linha da planilha), e o texto num bloco `copy`.
- **Script:** `pecas/fonte/copies-drive.py` do evento cria as pastas que faltam e um doc por peça nova (ficha + copy), guarda o registro em `copy/drive-docs.tsv` e põe o link do doc na coluna COPY da planilha de mensageria. Peça já criada não é refeita; copy mudou → `--refazer COD`.
- **Rotina:** chegou copy nova (print, artefato, doc da equipe) → escrever no `.md` do canal → rodar o script → conferir a pasta e a coluna COPY → registrar na NOTAS e no `notas.md`.
- Para outro evento: copiar o script e trocar `RAIZ` (id da pasta 01.4.2 do evento) e `PLANILHA`.
