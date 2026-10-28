---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "12 - Alt - O Assistente Do Excel"
aulas: "#F068 a #F069"
atualizado: 2026-10-28
---

# Módulo 12 — Alt, o assistente do Excel (Dicas de Tecla)

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

Apertar e soltar `Alt` mostra letras/números sobre cada guia e botão da faixa de opções ("Dicas de Tecla"); digitando a sequência você aciona qualquer comando sem mouse — vale decorar só os que você usa todo dia e explorar o resto apertando `Alt` e lendo a tela.

> As sequências abaixo são da **interface em português do Brasil**. As letras mudam com o idioma e às vezes com a versão do Excel; se uma não bater, aperte `Alt` e siga as letras que aparecem. As teclas são digitadas **em sequência** (aperta e solta), não todas juntas.

## Aulas

### #F068 — Usando o ALT para facilitar o dia a dia #1

- **O que ensina:** a lógica das Dicas de Tecla e atalhos de copiar/colar, formatar, ajustar colunas/linhas, pincel, alinhamento e salvar.
- **Passo a passo (lógica):** `Alt` → letra da **guia** (C = Página Inicial) → letra do **grupo/botão** → letra da **opção**. Ex.: `Alt, C, O, T` = Página Inicial (C) > Formatar (O) > AutoAjuste da Largura da Coluna (T).
- **Sequências mostradas na aula:**
  - **Copiar sem `Ctrl + C`:** `Alt, C, C, I` (transcrição incerta; aparece a "formiguinha" no intervalo). **Colar:** `Alt, C, V` + `Enter`. Ele mesmo diz que no dia a dia `Ctrl + C`/`Ctrl + V` é mais rápido — é só para conhecer.
  - **Colar valores:** copie e, na célula vazia, `Alt, C, V, V`.
  - **Formato Contábil:** `Alt, C, A, N` > escolher Real/Dólar/Euro > `Enter`.
  - **Colar transposto** (colunas viram linhas): selecione com `Ctrl + Shift + ↓`, `Ctrl + C`, depois `Alt, C, V, T`.
  - **Autoajustar largura de todas as colunas:** selecione a planilha inteira (triângulo no canto entre A e 1, ou `Ctrl + T`) > `Alt, C, O, T`. Substitui o duplo clique na divisa entre colunas, que exige selecionar cada coluna.
  - **Altura da linha fixa:** planilha inteira selecionada > `Alt, C, O, H` > digite a altura (na aula `15`) > OK.
  - **Pincel de formatação:** selecione as células modelo > `Alt, C, I, I` (transcrição incerta: ele diz "I de igreja duas vezes") > clique e arraste sobre o destino. O formato (cor, fonte vermelha, negrito `Ctrl + N`, itálico `Ctrl + I`, contábil) passa para as células novas, e o que for digitado depois já entra formatado.
  - **Alinhar texto:** à esquerda, à direita e centralizado — ele diz `Alt, C, A, L`, `Alt, C, L, L` e `Alt, C, A, C` (transcrição incerta; no Excel pt-BR o padrão costuma ser `Alt, C, A, E` / `Alt, C, A, D` / `Alt, C, A, C` — confira na tela).
  - **Salvar:** `Alt, 1` (primeiro botão da Barra de Ferramentas de Acesso Rápido, que por padrão é Salvar) = `Ctrl + B` no Excel pt-BR.
- **Pegadinhas e erros que ele aponta:** **Salvar ≠ Salvar Como.** Salvar grava as alterações no mesmo arquivo; Salvar Como (Arquivo > Salvar Como) cria/escolhe outro arquivo. `Alt, 1` só salva se Salvar for o 1º item da barra de acesso rápido (não citado no curso).
- **No Google Sheets:** não há Dicas de Tecla na faixa (não citado no curso). Equivalentes: `Alt + /` (pesquisar menus), menus por `Alt + letra` no Chrome (ex.: `Alt + O` Formatar — varia por navegador), `Ctrl + Shift + V` colar só valores, colar transposto em **botão direito > Colar especial > Transposto**, pincel = **Pintar formatação** (ícone de rolo), salvar é automático. Autoajustar colunas: selecione colunas > botão direito > **Redimensionar colunas > Ajustar aos dados**.

### #F069 — Usando o ALT para facilitar o dia a dia #2

- **O que ensina:** Alt em outras guias (Arquivo, Inserir, Layout, Fórmulas, Dados, Revisão, Exibir) e o perigo de errar a sequência.
- **Sequências mostradas na aula:**
  - **AutoSoma:** `Alt + =` (aqui é junto, não em sequência) insere `=SOMA(` com o intervalo adjacente sugerido.
  - **Arquivo:** `Alt, A`; **Salvar pelo Arquivo:** `Alt, A, S`.
  - **Inserir:** `Alt, T`; **Tabela Dinâmica:** `Alt, T, B` (transcrição incerta).
  - **Layout da Página:** `Alt, P`; **Cores do tema:** `Alt, P, C` (passa o mouse e vê o preview das cores no fundo).
  - **Fórmulas:** `Alt, U`; categoria **Data e Hora:** ele diz `Alt, U, K, I` (transcrição incerta) > escolhe `AGORA` > OK.
  - **Texto para Colunas:** selecione a coluna > `Alt, S, C` (S = Dados, C = Texto para colunas). "Uso bastante."
  - **Proteger Planilha:** `Alt, V, L` (V = Revisão).
  - **Zoom:** `Alt, K, B, O` abre a caixa de zoom (K = Exibir) — escolhe 200%, 50%, 100%. Mesma caixa clicando no número do zoom na barra de status (canto inferior direito).
  - **Ajuda:** `Alt, Y`. **Pesquisar comando ("Diga-me"):** `Alt, G`.
  - **Reexibir pasta de trabalho:** `Alt, K, R`.
- **Pegadinhas e erros que ele aponta:** errar uma letra executa outro comando. Exemplo: `Alt, K, C` (em vez de `Alt, K, B, O`) **oculta a pasta de trabalho inteira** — some a planilha, a faixa fica inativa e parece que o arquivo sumiu. Solução: **Exibir > Reexibir** (`Alt, K, R`) > OK. Saiba para onde vai cada letra antes de usar.
- **No Google Sheets:** `Alt + =` não funciona igual (não citado no curso); use **Inserir > Função > SOMA** ou o botão Σ (atalho `Alt + Shift + =` no Windows — confira, varia por navegador). Texto para colunas = **Dados > Dividir texto em colunas**. Zoom = `Ctrl + roda do mouse` / zoom do navegador. Não existe "ocultar pasta de trabalho".

## Atalhos do módulo

| Sequência (pt-BR) | O que faz |
| ----------------- | --------- |
| `Alt, C, V, V` | Colar valores |
| `Alt, C, V, T` | Colar transposto |
| `Alt, C, A, N` | Formato Contábil (escolher moeda) |
| `Alt, C, O, T` | AutoAjuste da largura da coluna |
| `Alt, C, O, H` | Altura da linha |
| `Alt, C, I, I` (incerto) | Pincel de formatação |
| `Alt, C, C, I` / `Alt, C, V` (incerto) | Copiar / Colar pela faixa |
| `Alt, 1` | Salvar (1º botão da barra de acesso rápido) |
| `Ctrl + B` | Salvar (Excel pt-BR) |
| `Alt + =` | AutoSoma |
| `Alt, A, S` | Arquivo > Salvar |
| `Alt, T, B` (incerto) | Inserir Tabela Dinâmica |
| `Alt, P, C` | Cores do tema |
| `Alt, U` | Guia Fórmulas |
| `Alt, S, C` | Texto para Colunas |
| `Alt, V, L` | Proteger Planilha |
| `Alt, K, B, O` | Caixa de Zoom |
| `Alt, K, C` | **Oculta** a pasta de trabalho (cuidado) |
| `Alt, K, R` | Reexibir pasta de trabalho |
| `Alt, Y` / `Alt, G` | Ajuda / Pesquisar comando |
| `Ctrl + N` / `Ctrl + I` | Negrito / Itálico (pt-BR) |
| `Ctrl + Shift + ↓` | Selecionar até o fim da coluna com dados |

## Ideias-chave do módulo

- Não decore tabela: aperte `Alt` e leia as letras na tela; com o uso diário vira memória ("como andar de bicicleta").
- Vale decorar 4: `Alt, C, V, V` (colar valores), `Alt, C, O, T` (autoajustar colunas), `Alt, S, C` (texto para colunas) e `Alt + =` (soma).
- Autoajuste de colunas: selecione a planilha inteira primeiro e ajuste tudo de uma vez.
- Errou a sequência e "sumiu tudo"? Provavelmente ocultou a pasta: Exibir > Reexibir.
- As letras dependem do idioma do Excel; um tutorial em inglês terá outras letras.
