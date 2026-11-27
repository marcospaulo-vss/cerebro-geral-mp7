---
tipo: notas-de-projeto
projeto: holding-total-2026-12 (HT34)
atualizado: 2026-11-27
---

# HT34 · notas da mensageria

- 26/11 · Setup começou (pedido dele). Tag `holding-total-2026-12` confirmada; agenda padrão das 10h; canais API, e-mail, SMS, ligação e grupo; Dra. Elaine e Isa como administradoras nos grupos do HT; grupo dos compradores já criado; ele acredita que o onboarding já está ligado (a conferir: em 23/11 ficou pausado). Página de oferta e planilha de públicos: ele vai mandar.
- 26/11 · Sistema primeiro (ordem dele): o HT34 entra no mesmo sistema do Seminário, pela tela de projetos. Tabela `ht34_painel` (B7zmhvoUBbLXlacL), fluxo `[holding-total-2026-12] PAINEL · dados` (6QKntwZNqUa1ntiw), plano inicial do `painel/plano.py` (20 peças, todas PENDENTE e sem copy; Meteóricos 03, 10 e 15/12 da tarefa do Arthur; pós-compra aprovado em 26/11). Cartão da tela de projetos: HT34 ativo, HT33 nos antigos. Nada enviado, nenhuma planilha de mensageria alterada.
- 26/11 16h28 · Tela única subida com o HT34 (sobe_painel.py; cópia em ~/.local/share/painel/backup/20261126-162840). Testado no ar com usuário de teste próprio (claude-teste-ht34, apagado): tela de projetos com HT34 ativo e HT33 nos antigos; HT34 abre com 20 peças e as cores do HT; Seminário segue com 192 peças, sem erro, computador e celular. A outra sessão do painel subiu às 16h33 já com o HT34.
- 27/11 · Estrutura de venda de ingresso aprovada por ele e subida no sistema. O HT34 tem abas próprias: Visão geral (ingressos x meta 200, próximos marcos, funil página → checkout → compra → grupo → check-in, vendas por dia), Fluxos (quadro com 8 fluxos: inscrição na página, carrinho abandonado, boleto, Pix, cartão recusado, compra aprovada, recuperação da ativação, indicação; cada um com gatilho, passos por canal, regra de saída e para onde vai), Meteóricos (M1 03/12, M2 10/12, M3 15/12, com o checklist do que cada um precisa), Compradores (comprou → grupo → check-in, quem está travado) e Evento (16 a 20/12). Código em `painel/ht_tela.js`, `ht_tela.css` e `patch_tela3.py`; dados na chave `ht` do `plano.py`. Números zerados até ligar Hotmart, página, SendFlow e Óbvio; tempos dos passos "a definir" até ter fonte. Testado no ar (computador e celular, HT34 e Seminário sem erro; usuário de teste apagado). Nada enviado, nenhuma planilha de mensageria alterada.
