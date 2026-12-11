---
tipo: plano
atualizado: 2026-12-08
status: onda 1 em andamento (itens 1 a 5 feitos em 26/11)
---

# Plano de melhorias (revisão pelos cursos, 26/11/2026)

Revisão do sistema pelos cursos de sistema do cérebro: Bruno Bracaioli (método e segurança), Luiz Eduardo / Promovaweb (n8n e servidor), Matheus do Excel (planilha e painel), Agentic Builder e Jev (agentes e classificação). Cada item tem a fonte. "(duvidoso)" = sem fonte no curso.

## Onda 1 · antes de 07/12 (segurança do evento)

Feitos em 26/11: 1 a 5 (ver [[operacao]]). No item 4 a trava ficou dentro do `sobe_painel.py`, que vale para qualquer pessoa que rodar o script, não só para o Claude. No item 6, os fluxos do painel já não guardavam execução com sucesso (`saveDataSuccessExecution: none`) desde a v1; falta a limpeza automática, que é do servidor.

| # | O que | Por quê | Fonte |
|---|---|---|---|
| 1 | ✅ **Confirmação com prévia** nas ações do painel que mudam o que está no ar (ligar onboarding de API/e-mail, automações do AC, descrição do grupo): mostra quantos recebem e o custo, pede confirmação escrita e registra quem fez | hoje um clique de administrador liga envio pago sem prévia | Bruno `frameworks/11` (gate humano); `MAPA_MENTAL` Decisões |
| 2 | ✅ **Cópia e volta no `sobe_painel.py`**: salva os fluxos atuais (fora do git) antes de regravar; modo "só mostrar o que muda" | se cair no meio, metade fica nova e metade velha, sem volta | Bruno `frameworks/06` (manutenção) e `11` |
| 3 | ✅ **Conferência automática antes de subir**: `node --check` da tela e dos `.js` + testes com dados de exemplo de `agrega.js`, `revisao_lib.js` e `acoes.js`; sobe só com tudo verde | hoje a checagem é manual | Bruno `frameworks/06` (aceite, TDD) e `04` |
| 4 | ✅ **Janela de disparo vira trava** (hook que bloqueia `sobe_painel.py` de 6 min antes a 6 min depois de disparo grande) | hoje é só uma linha no `operacao.md` | Bruno `frameworks/04`; `MAPA_MENTAL` Decisões |
| 5 | ✅ **Alarme de falha**: Error Workflow no n8n avisa no WhatsApp (fluxo, erro, link) só no urgente; alertas de template virou Marketing/pausado, entrega caiu, saldo baixo, coleta parada | "e-mail parado" só aparece se alguém olhar; já houve R$ 2.062 a mais por template em Marketing | Bruno `09` (regra 7); Promovaweb `frameworks/03` §2; `mensageria/licoes-e-incidentes.md` |
| 6 | **n8n mais leve**: não guardar execução com sucesso nos fluxos que rodam o tempo todo (dados, coletas, fila), limpeza automática, tempo máximo por fluxo | a tela chama o n8n a cada 10–15 s por navegador e cada execução fica guardada: causa provável da lentidão | Promovaweb `notas/07` §2–3 |
| 7 | ✅ (11/12, parcial: fluxos, tabelas sem lead e registros no GitHub privado `mensageria-backup`, de hora em hora pelo `ferramentas/backup_github.py`; falta a chave de criptografia do n8n) **Backup**: fluxos de hora em hora no GitHub privado (só o que mudou), tabelas (Entregas, acesso, Revisao) para o Drive, cópia da chave de criptografia do n8n fora do servidor; nada de atualizar o n8n na véspera | sem a chave, o backup não recupera credenciais | Promovaweb `notas/07` (backup); `frameworks/02` |
| 8 | **Retorno da Infobip que não se perde**: entrada só grava o evento e responde na hora; processamento à parte; descarte de duplicado; conferência a cada 15 min contra `/whatsapp/2/logs` | webhook tem duas chances de perder dado | Promovaweb `notas/09` §3, `notas/04` §2 |

## Onda 2 · planilha e números certos

| # | O que | Por quê | Fonte |
|---|---|---|---|
| 9 | **Aba DISPAROS como base** (uma linha por peça, data em coluna, sem títulos no meio); API, E-MAIL e GRUPO viram visões filtradas | resolve "101 peças e 102 pendentes" e o total que para na linha 131 | Matheus `frameworks/02` (Regras 1–2); `estrutura-planilhas.md` |
| 10 | **Tabela com nome e intervalos abertos**; contadores com CONT.SES e célula de conferência (total = soma dos status, vermelha se não bater) | contador errado some | Matheus `frameworks/02`, `03` (Regra 4), `04` |
| 11 | **Lista única de status** na CONFIG, validação que rejeita valor fora dela; corrigir as linhas antigas | status espalhado (ENVIADO/ENVIADA, menus diferentes) | Matheus `frameworks/02` (Regra 3) |
| 12 | **Preço e metas em célula** (R$ 0,08 Utilidade, R$ 0,47 Marketing, teto), nunca dentro da fórmula; motor protegido (só colunas da peça editáveis) | evita o caso do PB de 27/10 (linhas sem fórmula) | Matheus `frameworks/03` (Regras 2 e 7), `06` |
| 13 | **Registro automático do envio pelo n8n** (status, hora real, aceitos, entregues, lidos na linha da peça, pelo código da peça); o Claude só confere | hoje o registro depende de alguém | `arquitetura.md`; `aplicacao-cerebros.md` |
| 14 | **Porteiro antes do disparo**: bloqueia se o template não é Utilidade, se a lista tem quem não devia ou se o link não bate com o público; mostra "receberiam: N" | já houve envio para a base inteira por contador sem filtro | `aplicacao-cerebros.md` item 3; `mensageria/licoes-e-incidentes.md` |

## Onda 3 · depois do Seminário

| # | O que | Fonte |
|---|---|---|
| 15 | Contador agregado de entregas por disparo (antes de 10 mil+) | Promovaweb `notas/05` §2; `arquitetura.md` |
| 16 | Ambiente de teste separado (`painel-...-teste` com cópia da planilha) | Bruno `frameworks/06` (dev x prod) |
| 17 | Projeto novo por configuração (`projeto.json`), tela dividida por aba e juntada ao subir (duvidoso: a divisão) | Bruno `frameworks/06`, `01` |
| 18 | Spec por versão com aceite escrito antes; decisões viram ADRs | Bruno `frameworks/06` |
| 19 | Revisor de contexto limpo (subagente só de leitura) antes de subir e agente `revisor-de-disparo` para copies | Bruno `frameworks/05`; Agentic Builder `notas/03` (A1) |
| 20 | Login pelo OWASP: tirar a sessão do endereço (vaza em print e histórico), log de acesso sem dado pessoal | Bruno `09` (regra 14), `11` |
| 21 | E-mail por engajamento: só quem abriu/clicou em 90 dias nos disparos de massa; conferir DKIM e domínio (duvidoso) | `mensageria/limite-email-activecampaign.md` |
| 22 | Classificador de respostas de lead (quer link, dúvida, humano, sair), rodando antes em sombra, sem nome nem telefone | Jev `aplicacao-mp7.md`, `MAPA_MENTAL` Decisões |
| 23 | n8n em modo fila (editor, webhook, worker; Postgres e Redis), se a VPS for nossa | Promovaweb `notas/07` |

## Evolution API (ADM real dos grupos): os cursos divergem

- **Promovaweb:** dá para usar só como leitor, num número isolado que nunca envia; Evolution 2 com Postgres e Redis, uma réplica, versão fixa (nunca `latest`), configurar tudo antes do QR Code. O curso **não mostra** a consulta de administradores, só o evento de entrada e saída (ler admins é dedução, conferir na documentação). `notas/01`, `08`, `09`.
- **Bruno:** veta canal não oficial (risco de banimento). `MAPA_MENTAL` Decisões.
- **Leitura:** risco baixo se o número for só leitor e não for um dos 9 ADMs de envio; decisão do Marcos.

## Já seguimos o método

Docs como código, aprovação humana (2 pessoas), credenciais fora do código, papéis de acesso, privacidade por resumo do número, pausa automática do SendFlow, só API oficial para envio, log de ações na aba NOTAS, commit por versão (Bruno `06`, `09`, `10`, `11`).

## Revisão de 08/12: back-end primeiro (pedido do Marcos Paulo)

Pedido: tudo o que sai (copy, disparo, métrica) tem que aparecer no sistema de uma vez, já junto, sem depender de alguém lembrar. Só depois mexer na tela.

**O que foi medido em 08/12, 15h**

| Problema | Número | Efeito |
|---|---|---|
| Tabela de entregas guarda uma linha por mensagem | 69.664 linhas, lidas inteiras a cada recálculo (a cada 8 s por tela aberta) | painel lento; 32 falhas desde 07/12 21h53 com "result count changed during pagination" (a Infobip grava enquanto o painel lê) |
| Disparo sem linha na planilha | 46 códigos (api-26, api-62-1, api-62-2...) | número do disparo não aparece na peça; aviso eterno |
| Planilha é a fonte do painel | lida a cada 10 min, cota do Google | doc novo no Drive, status ou código só aparecem 10 min depois, e só se a linha foi preenchida certa |
| Registro feito à mão em 5 lugares | planilha, NOTAS, notas.md, Drive, painel | esquecer um = sistema incompleto |

**Desenho proposto: um livro de disparos**

1. ✅ (08/12 15h15, separado do painel: [[automacao/sistema-mensageria/livro/README]]) **Entregas por contador** (Promovaweb fw 03 §2; itens 8 e 15 acima): o retorno da Infobip continua gravado cru, mas um fluxo a cada 1 min soma por código (enviadas, entregues, lidas, falhas, custo, motivos) numa linha por disparo. O painel lê só o resumo: de 69 mil linhas para ~150. Acaba a falha de paginação.
2. **Livro de disparos no n8n** (Matheus fw 02, Regras 1 e 2; item 9 acima): tabela `disparos`, uma linha por peça com código, canal, público, hora, status, copy, arte, link e números. É a fonte do painel. A planilha vira espelho, gravada pelo n8n a cada 10 min (o Google deixa de ser gargalo).
3. **Uma porta de entrada** (item 13 acima; Bruno fw 11): um comando só, `registra.py`, chamado por todo script de envio (API, e-mail, grupo). Ele grava no livro na hora, sobe o doc no Drive, escreve na planilha, na aba NOTAS e no notas.md. Sem código, o script não envia: acaba o "disparo sem linha".
4. **Métricas que chegam sozinhas**: Infobip (webhook), AC (2 min) e SendFlow (sendhook) escrevem no livro pelo código. A peça fica completa sem ninguém abrir a planilha.
5. **Depois, a tela**: com o livro redondo, a Visão geral vira uma lista por dia (peça, canal, público, status, números, copy), simples.

**Ordem e risco**: 1 é pequeno e resolve a lentidão (fazer fora da janela de disparo). 2 a 4 valem para o próximo evento já nascer certo; no Seminário, migrar só se der tempo depois da 3ª noite.
