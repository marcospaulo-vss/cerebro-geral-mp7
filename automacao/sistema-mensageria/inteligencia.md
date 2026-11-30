---
tipo: sistema
atualizado: 2026-11-30
status: v1 no ar (Seminário da Dra. Elaine)
---

# Inteligência de disparos

Pedido do Marcos Paulo em 30/11: "nada que a gente envia é por acaso". Todo envio tem **uma ação esperada** (inscrever, entrar no grupo, ver a live, ver o vídeo, preencher, sair). O painel mede essa ação, diz onde as pessoas param e sugere o disparo para recuperá-las.

## Onde aparece

Visão geral → quadro **O que fazer agora**, logo abaixo do caminho do lead. Tocar numa etapa do caminho (ou num item da lista) abre três colunas: **Por quê** (números), **O que fazer** (canal, horário, mensagem, custo, estimativa) e **O que já tentamos** (resultado dos envios anteriores). Só sugere: nada sai sem ordem.

## De onde vêm os números

- **Onde cada pessoa parou** (`agrega.js`, `real.seg`): para cada inscrito fora do grupo, pelo resumo do número (sem telefone), a primeira etapa que falhou:
  1. `semApi`: nenhuma API chegou;
  2. `naoLeu`: chegou e não leu nenhuma;
  3. `leuNaoTocou`: leu e não tocou em Entrar;
  4. `tocouNaoEntrou`: tocou e não entrou.

  Também `saiu`. A soma dos quatro primeiros é igual a `gp.fora`.
- **Resultado de cada envio** (`pecas[].gru` e `pecas[].sai`): quem entrou num grupo ou apertou Sair conta para a última peça de API entregue a ele antes, em até 24 h (último toque). Os cliques vêm do Switchy, pela planilha.
- **Melhor horário de leitura:** leitura de cada disparo de API (lidas ÷ entregues) pelo horário em que ele saiu, só com horários de 30 ou mais entregues. O horário da tabela de entregas é o da última atualização, por isso não serve para isso.
- **Custo:** preço da aba VERBA (API R$ 0,08, SMS e ligação pelas metas).
- **Estimativa:** taxa real dos reforços já enviados (entraram ÷ receberam). Sem histórico, usa um piso escrito no card (5% para SMS e 20% para quem tocou em Entrar).

## Limites da v1

- E-mail: só cliques e abertura geral. O ActiveCampaign não manda ao painel quem abriu e quando.
- A atribuição é por último toque: quem entrou por outro caminho no mesmo dia conta para o último envio.
- O código fica em `tela.html` (`intelDados`, `intelCards`, `intel`) e em `agrega.js`.

## Próximos passos

Ação esperada escrita em cada linha da planilha (coluna própria), para medir live e vídeo além do grupo. Lista pronta de cada grupo para o disparo (fora do git). Comparar com setembro.
