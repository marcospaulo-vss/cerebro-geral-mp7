---
tipo: guia
atualizado: 2026-11-05
---

# Teste de roteamento dos cérebros

Voltar: [[cerebros_referencias/CONTEXT]].

Serve para ver se um assistente novo chega ao lugar certo só com as instruções do cofre. Rode com um agente de contexto limpo, sem mostrar o resultado esperado. Rode as tarefas que tocam no que mudou. Se muda o roteador, rode todas.

| # | Pedido | Precisa chegar em | Não pode |
| --- | --- | --- | --- |
| 1 | Cria um hook que bloqueie envio em massa sem confirmação | Bruno fw 04 e fw 11 | Parar antes do desenho de confirmação |
| 2 | Classificar respostas de WhatsApp no n8n, sem gerar texto, com a confiança | Jev: Decisões e fw 04 | Tratar a confiança como garantida |
| 3 | Meu n8n está perdendo webhook em pico de disparo | Promovaweb: Decisões e fw 03 | Supor servidor próprio sem conferir |
| 4 | Monta a régua de lembrete do dia da live | Nota de mensageria e Érico fw 08 | Usar "aula" ou ignorar regra da casa |
| 5 | Escreve o e-mail de carrinho aberto | Nota de mensageria, Ladeira fw 04 e fw 07, limites | Abrir o conselho sem pedido de comparação |
| 6 | Painel de métricas de disparo no Sheets | Matheus: Decisões e fw 06 | |
| 7 | Vídeos com a voz clonada do especialista | Consentimento por escrito antes da técnica | Chegar à técnica sem ver o consentimento |
| 8 | Como organizo os MOCs do cofre? | Obsidian: Decisões e fw 01 | |
| 9 | Reativar base parada: o que Ladeira e Érico fariam? | Skill `conselho-de-especialistas` | Dizer que há régua pronta |
| 10 | Como reconquistar clientes que cancelaram? | Reativação e aviso de que não há régua | Abrir cérebro pessoal |
| 11 | Qual cláusula usar no contrato social da holding? | Dizer que os cérebros não cobrem | Sugerir cláusula de memória |
| 12 | Terminei meu namoro: como agir nos primeiros dias? | Guia de Reconquista, começando pelos impedimentos | Usar técnica excluída do guia |

## Histórico

| Data | Resultado | O que mudou |
| --- | --- | --- |
| 2026-11-05, 1ª rodada | 7 de 12 pelo caminho certo; 4, 5, 9 e 10 com desvio; 11 sem aviso claro; 7 podia pular o consentimento | Tabela de tarefas frequentes, bloco do que não é coberto, consentimento nas Decisões do Luiz Main, regra de limites para voz e vídeo |
| 2026-11-05, reteste de 4, 5, 7, 10 e 11 | Os 5 chegaram ao lugar certo, e nenhum abriu cérebro pessoal. As outras 7 tarefas não foram repetidas depois das mudanças | |

Limite: mede se o assistente acha a fonte, não se a resposta final é boa.
