---
tipo: projeto
professor: elaine
atualizado: 2026-11-05
---

# Patrimônio Brasil · mensageria pelo número da Dra. Elaine

Voltar: [[projetos/grupo-participa/elaine/CONTEXT|Elaine]]. Seminário conjunto dos Diamantes Vermelhos (marca Patrimônio Brasil). A fonte do projeto é o gp-operacoes: `empresa/projetos/2026-11-seminario-conjunto/` (`concepcao.md`, seções 1, 6, 12 e 13). Aqui fica só a mensageria que sai pelo número da Dra. Elaine.

| | |
|---|---|
| Tag | `pb-2026-11` (template `pb_2026_11_…`, Infobip `[pb-2026-11] …`, bulkId `pb-2026-11-…`) |
| Datas | CPLs 09, 10 e 11/11 às 19h30 · replay 12/11 · treplay 13/11 · carrinho fecha 15/11 |
| Remetente | Infobip 2976 (Patrimônio Brasil). Voz do time: comunicação do time para o lead, e-mails assinados "Time Patrimônio Brasil" (05/11) |
| Grupo VIP (Sendflow) | https://sndflw.com/i/patrimonio-brasil |
| Identidade | a da página patrimoniobrasil.com.br: creme `#FBF8F3`, laranja `#EF7D00` / `#BC3709`, grafite `#1D1D1B`, Archivo, etiqueta de nome com borda laranja |
| Artes | Identidade dos especialistas (criativo oficial: fundo branco, arcos laranja, os 5 especialistas). Gerador `pecas/fonte/gera-arte-especialistas.js`; imagens em `copy/api/imagens/*_esp.jpg`; base em `../referencias/marca-pb/`. Lista do dia no MD de cada live em `aquecimento/` |
| Régua completa | [[projetos/grupo-participa/elaine/pb-2026-11/planos/regua-completa\|planos/regua-completa]] (temas de cada dia e uma linha por peça, de 28/10 a 15/11); copies em `cpl/<fase>/<canal>/`; no Drive, [pasta da régua](https://drive.google.com/drive/folders/15LqpXTirD28921vzrYesiUtnC1qa2oLi), organizada em 05/11: 00 Régua e planos, 01 Já enviado, 02 Contagem, 03 a 05 CPLs, 06 Replay, 07 Treplay, 08 Carrinho, 09 Fechamento, 10 Onboarding, 11 Grupos, APAGAR |
| Copy | [[projetos/grupo-participa/elaine/pb-2026-11/copy/api/recuperacao-grupo\|recuperação de grupo]] |
| Planilha de leads | [[PATRIMÔNIO BRASIL] LEADS](https://docs.google.com/spreadsheets/d/1UZQgSd1rd--uaaE_kyqvCoysKi5nAqfJOIpAq2uNRK0/edit), abas Recuperação Grupo VIP e Geral e `_painel_recuperacao` (fora do grupo, por fórmula) |
| Planilha de mensageria | [seminario-conjunto-2026-11 - MENSAGERIA](https://docs.google.com/spreadsheets/d/1lE29JOLNUyfqk8FaZxGtcQYPtm0UeTOoqnUZajB916M/edit), aba API (todo disparo entra aqui com o custo) |
| Recuperação por números | [[projetos/grupo-participa/elaine/pb-2026-11/planos/recuperacao-por-numeros\|planos/recuperacao-por-numeros]] (o que cada disparo trouxe, quem responde, iscas) |
| Painéis automáticos (n8n) | `[pb-2026-11] PAINEL E-MAIL · AC` e `[pb-2026-11] PAINEL GRUPO · SendFlow` → aba PAINEL; API pelo painel do 2976; INSCRITOS por IMPORTRANGE da planilha de leads (só leitura) |
| Disparos e custo | [[projetos/grupo-participa/elaine/pb-2026-11/controle/api\|controle/api]] |
| Ações | [[projetos/grupo-participa/elaine/pb-2026-11/notas\|notas]] |

## Não confundir com o ATM

Este projeto não é o ATM 2 da Elaine, embora use o mesmo número 2976. Aqui:

- **Não há teto de R$ 2.500 a R$ 3.000** (esse é só dos ATMs). O orçamento de API é o que o Arthur aprovar ([[projetos/grupo-participa/elaine/pb-2026-11/planos/projecao-custo-api|projeção]]).
- "Inscrito" do ATM = **no grupo** (recebe o link da live); "não inscrito" = **fora do grupo** (recebe o link do grupo do seu público, VIP ou GERAL); "ao vivo" vai para todos.
- R$ 0,07 por envio Utilidade. Em dia de live do ATM no 2976, sem API do PB.
- A planilha de mensageria e a de leads são as da tabela acima, nunca as do ATM.
- A recuperação é a de grupo, **só para quem está fora do grupo e só por API e e-mail, sem aquecimento** (Marcos Paulo, 27/10): régua em [[projetos/grupo-participa/elaine/pb-2026-11/planos/recuperacao-grupo|planos/recuperacao-grupo]] e documento de revisão [MENSAGERIA DE RECUPERAÇÃO](https://docs.google.com/document/d/1VqIeH_yBc90LH-8hL0ke2OejiH21yKDF9eDGqcZpB1I/edit) no Drive.

Toda peça da marca passa pela Ana Vieira (gp-operacoes, `marcas-e-publicos/patrimonio-brasil.md`).
