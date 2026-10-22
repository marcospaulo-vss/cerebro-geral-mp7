---
tipo: copy
canal: api
atualizado: 2026-10-22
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
