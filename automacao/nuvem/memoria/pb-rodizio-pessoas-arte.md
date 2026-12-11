---
name: pb-rodizio-pessoas-arte
description: "Artes do PB mostram só quem participa da noite, com rodízio por arte; escalação 09/10/11 e onde estão os recortes"
metadata:
  node_type: memory
  type: feedback
  originSessionId: dd2592fc-806f-4495-a68a-c26d6ad015b7
  modified: 2026-11-09T12:47:24.188Z
---

Desde 09/11/2026, toda arte do Patrimônio Brasil mostra **só as pessoas que participam daquela noite**, **todas as pessoas da noite em todas as artes** (correção de 09/11: "tem uma que você colocou 2 e não colocou o outro"). O rodízio é de composição: cada arte num arranjo diferente (destaque no centro, escada, trio alinhado, bloco), nunca todos da mesma forma.

Escalação passada pelo Marcos Paulo em 09/11:
- Dia 1 (09/11): Deyse, Anthony e Juliano.
- Dia 2 (10/11): Elaine, Bruno e Maione.
- Dia 3 (11/11): Bernadete, Anthony e Bruno.

**Why:** primeiro ele pediu "rodízio das pessoas" e escolheu "por arte, toda comunicação a partir de hoje". Depois passou a escalação e pediu "somente as pessoas que vão participar hoje". O criativo oficial de 5 pessoas não serve, porque não bate com a escalação.

**How to apply:** usar `node pecas/fonte/gera-arte-cpl1-grupo.js <saida> dia1` (pb-2026-11), com `GENTE` e `DIA_ROD` (cada arte lista as 3 pessoas com x, escala s, descida dy e camada z). Os recortes ficam em `referencias/fotos/recortes-pb/`: deyse_engel, anthony_sodre, juliano_santos (feito em 09/11 do retrato de estúdio "JULIANO.png" do Drive), bernadete_cardoso, bruno_couto e elaine_*. Da Maione não há foto: pedir antes do dia 2. São ensaios diferentes, então uniformizar com o mesmo filtro e suavizar a base. Relacionado: [[arte-pb-padrao-instagram]], [[pb-copy-sem-dra-elaine]].

**Correção de 09/11 à tarde** ("não está com o blur correto, estão de um tamanho diferente, as artes estão muito poluídas"): todos com o **mesmo tamanho de rosto** (nada de escala diferente para dar destaque), base de cada foto sumindo num degradê longo como na linha do tempo do Falta 1, e só logo, pílula, título, no máximo uma linha e botão. A variação entre artes é a ordem das pessoas e o espaçamento. Gerador: `pecas/fonte/gera-arte-grupo-dia.js <saida> <dia>` (medidas do rosto de cada recorte em `GENTE`; pessoa nova: medir com Vision antes).
