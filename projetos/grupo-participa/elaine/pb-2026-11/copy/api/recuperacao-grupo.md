---
tipo: copy
canal: api
atualizado: 2026-10-27
---

# Recuperação de grupo · MQL que se inscreveu e não entrou no grupo VIP

Voltar: [[projetos/grupo-participa/elaine/pb-2026-11/README|Patrimônio Brasil]].

## Nomes para copiar

| O quê | Nome |
|---|---|
| Template (versão 1) | `pb_2026_11_rec_grupo_mql_u1` |
| Template (versão 2, mais neutra) | `pb_2026_11_rec_grupo_mql_u2` |
| Tag na Infobip | `[pb-2026-11] REC GRUPO MQL` |
| bulkId | `pb-2026-11-rec-grupo-mql` |
| Base geral: templates | `pb_2026_11_rec_grupo_geral_u1` · `pb_2026_11_rec_grupo_geral_u2` (mesmo texto, link `sndflw.com/i/leLpKuo5JJnax63biG07`) |
| Base geral: tag e bulkId | `[pb-2026-11] REC GRUPO GERAL` · `pb-2026-11-rec-grupo-geral` |
| Base geral: arte | `imagens/pb_rec_grupo_geral.jpg` ("grupo oficial") |

Infobip 2976, Utilidade, imagem no cabeçalho. Botões: **Entrar no grupo** (link https://sndflw.com/i/patrimonio-brasil) e **Parar mensagens** (resposta rápida com payload `SAIR`: o fluxo do 2976 confirma e guarda o telefone na lista de quem saiu). Sai a versão 1 se voltar Utilidade; se não, a versão 2.

![[projetos/grupo-participa/elaine/pb-2026-11/copy/api/imagens/pb_rec_grupo_mql.jpg]]

Gerador: `pecas/fonte/gera-arte-rec-grupo.js`. Link da imagem: https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_rec_grupo_mql.jpg

### Versão 1 · `pb_2026_11_rec_grupo_mql_u1`

> Olá! Aqui é a Dra. Elaine Montenegro, do Patrimônio Brasil.
>
> A sua inscrição para o Patrimônio Brasil, nos dias 9, 10 e 11 de novembro, às 19h30 (horário de Brasília), está confirmada. Mas o seu acesso ao grupo de participantes ainda está pendente.
>
> É pelo grupo que eu envio o link das aulas, os materiais e os avisos do evento. Para concluir o seu acesso, toque em Entrar no grupo abaixo.
>
> *Para parar de receber mensagens, toque em Parar mensagens.*
>
> [Entrar no grupo] [Parar mensagens]

### Versão 2 · `pb_2026_11_rec_grupo_mql_u2`

> Olá! Aviso da equipe da Dra. Elaine Montenegro sobre a sua inscrição no Patrimônio Brasil (9, 10 e 11 de novembro, às 19h30, horário de Brasília).
>
> A inscrição está confirmada, mas o acesso ao grupo de participantes ainda está pendente. O link das aulas, os materiais e os avisos do evento são enviados pelo grupo.
>
> Para concluir o acesso, toque em Entrar no grupo abaixo.
>
> *Para parar de receber mensagens, toque em Parar mensagens.*
>
> [Entrar no grupo] [Parar mensagens]

## Público

Planilha `[PATRIMÔNIO BRASIL] LEADS - Recuperação Grupo VIP` (22/10, só no Mac; dado de lead não entra no repositório): 1.105 MQL da BL2. 1.023 nunca entraram no grupo e 82 entraram e saíram. Enviado em 22/10, 16h07, para a base toda: 844 celulares válidos e únicos (763 que nunca entraram + 81 que saíram). 259 telefones vieram fora do formato de celular brasileiro, a maioria começando com 55 55, o que parece ser o DDI duplicado, e ficaram de fora.

## 3 ao cubo (28 a 30/10, às 12h30; régua retomada em 27/10)

Copy validada (23/10). Utilidade no 2976, arte no cabeçalho (`pb_rec_grupo_mql` ou `pb_rec_grupo_geral`), rodapé "Para parar de receber, aperte Sair", botões **Acessar o grupo** (`https://sndflw.com/i/{{1}}`: `patrimonio-brasil` para MQL, `leLpKuo5JJnax63biG07` para GERAL) e **Sair** (payload `SAIR`). `{{1}}` é o primeiro nome. Gerador: `pecas/fonte/cria-tpl-3-ao-cubo.py`.

| Template | Quando | Texto |
|---|---|---|
| `pb_2026_11_rec_3c_d1` | qua 28/10, 12h30 | Aviso de inscrição: {{1}}, sua inscrição no Seminário Patrimônio Brasil está confirmada para 09, 10 e 11/11, às 19h30. Identificamos que o seu acesso ao grupo de participantes ainda não foi concluído. É por esse grupo que saem o link das transmissões, os materiais de cada dia e os avisos de horário. Para concluir, use o botão abaixo. |
| `pb_2026_11_rec_3c_d2` | qui 29/10, 12h30 | Atualização do seu cadastro: {{1}}, a agenda do Seminário Patrimônio Brasil (09, 10 e 11/11, às 19h30) e os avisos de horário já estão sendo enviados no grupo de participantes. O seu acesso ao grupo segue pendente. Confira mais informações no botão abaixo. |
| `pb_2026_11_rec_3c_d3` | sex 30/10, 12h30 | Comunicado aos inscritos: {{1}}, consta uma pendência no seu cadastro do Seminário Patrimônio Brasil: o acesso ao grupo de participantes ainda não foi feito. Sem o grupo, você não recebe o link das transmissões de 09, 10 e 11/11. A entrada leva poucos segundos. Acesse pelo botão abaixo. |

## Ponte · dom 08/11, 10h · `pb_2026_11_rec_ponte` (a criar, Utilidade)

> Aviso de inscrição: {{1}}, amanhã, 09/11, às 19h30 (horário de Brasília), começa o Seminário Patrimônio Brasil. O link da transmissão será enviado no grupo de participantes, e o seu acesso ao grupo ainda está pendente. Acesse pelo botão abaixo.
>
> *Para parar de receber, aperte Sair*
>
> [Acessar o grupo] [Sair]
