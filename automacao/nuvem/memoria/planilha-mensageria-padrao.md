---
name: planilha-mensageria-padrao
description: Abas API, E-MAIL e GRUPO da planilha de mensageria seguem um modelo único (seções por etapa, colunas A–J iguais, cores, links); manter o padrão em toda linha nova
metadata:
  type: feedback
---

As abas API, E-MAIL e GRUPO da planilha de mensageria do evento seguem o mesmo modelo: seções por etapa em ordem de horário (reativação, meteórico, live, remarcação se houver, dia da live hora a hora, recuperação, automático), colunas A a J idênticas (Etapa, Data, Horário, Peça, Link, Público 🟠 não inscrito / 🟢 inscrito, Copy, Horário real, Teste, Status), cor por seção e por status, links clicáveis, totais no fim e resumo na linha 3. Script de referência do ATM 2 Elaine: `padroniza.py` (scratchpad de 27–28/10).

**Why:** em 27/10/2026 o Marcos Paulo pediu "padronizado com cor, com as paradas, com os links… sempre fique de olho nisso"; a aba de e-mail estava desorganizada.

**How to apply:** toda linha nova (envio, cancelamento, remarcação) entra na seção certa já com o formato; ao fim de cada dia, conferir as três abas. Formatação pela ponte ([[planilha-ponte-local]]): `formatar` sempre; `lote`/`meta` só com o serviço avançado "Google Sheets API" ligado no Apps Script. Antes de reescrever uma aba, backup de fórmulas e valores. Ver [[planilha-sempre-atualizada]].

**Atualização de 04/11/2026 (PB):** API, GRUPO, LIGAÇÃO e E-MAIL têm colunas A a S iguais e STATUS sempre na J, com menu: PENDENTE, REVISÃO, APROVADO, AGENDADO, ENVIADO, CANCELADO (opções em CONFIG!H2:H7, valor fora da lista é recusado). Linha nova precisa herdar o menu da J. A ponte principal não aplica `lote` nem responde a tempo: usar a `ponte.bak` para ler, gravar e formatar, e o conector do Google Sheets para validação, formatação condicional e estrutura.

**Decisão de 04/11/2026:** nas abas de canal fica só o que saiu, o que está agendado e o que ele pediu para deixar pronto. Cancelado e não feito saem, sem aviso na linha. Peças do CPL voltam quando ele pedir a copy do CPL. Tabelas com linhas visíveis.

**Atualização de 05/11/2026:** a pedido dele, as peças do CPL voltaram às abas, todas em REVISÃO até aprovar. Ao colar formato de linha nova, limpar o menu da coluna J nas linhas de título e cabeçalho, ou a gravação é recusada.

**13/11/2026 (print do Marcos Paulo: "está bagunçado e não está padronizado"):** a ponte `anexar` joga a linha no FIM da aba, sem formatação, e às vezes embaixo dos totais. Nunca usar `anexar` para peça nova: inserir a linha DENTRO da seção do dia (insertDimension), copiar a formatação de uma linha da seção anterior (copyPaste PASTE_FORMAT) e, se for seção nova, copiar também a linha de título e o cabeçalho. Etapa igual em todas as linhas do dia (ex.: CPL 5).
