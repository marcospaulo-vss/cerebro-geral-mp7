---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "05 - Como limpar dados no Excel de forma inteligente"
aulas: "#F032 e #F033 (mesma aula)"
atualizado: 2026-10-28
---
# Módulo 05 — Limpar dados

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

A borracha **Limpar** da Página Inicial apaga por camada (tudo, só formato, só conteúdo, só comentário, só hiperlink), o que é mais preciso que o `Delete`, que só tira o conteúdo.

## Aulas

### #F032 / #F033 — Usando a Borracha do Excel: Limpar Tudo (e outras funções)

As duas tags são a **mesma aula** (título sem e com acento); o texto transcrito é praticamente idêntico. A #F032 tem um erro do Whisper ("Babilu") que a #F033 corrige: é a **aba Menu**.

- **O que ensina:** as 5 opções de **Página Inicial > Edição > Limpar** (ícone de borracha rosa, clique na seta):
  1. **Limpar Tudo:** apaga conteúdo, formato, comentário e link. A célula volta ao padrão.
  2. **Limpar Formatos:** tira só a aparência: alinhamento centralizado, cor de fundo azul e formato de porcentagem (o `1000%` volta a ser `10`). O conteúdo fica.
  3. **Limpar Conteúdo:** tira números e letras, mas mantém a formatação (cor, %, data, hora). Equivale a `Delete`.
  4. **Limpar Comentários:** remove o comentário da célula.
  5. **Limpar Hiperlinks:** abre duas opções: **Limpar Somente Hiperlinks** (tira o link, mantém a aparência azul sublinhada) e **Limpar Hiperlinks e Formatos** (tira o link e o azul sublinhado).
- **Passo a passo:**
  - **Inserir comentário:** botão direito na célula > **Inserir Comentário**. Aparece o nome do usuário logado; digite o texto. A célula ganha um **triângulo vermelho no canto superior direito**; o comentário só aparece ao passar o mouse. Uso: explicar algo para quem vai usar a planilha (gerente, professor) sem escrever na tela da apresentação.
  - **Apagar comentário:** selecione a célula > borracha > **Limpar Comentários**.
  - **Criar hiperlink numa célula:** botão direito > **Link**. Destinos: arquivo ou página da web (Google, YouTube), **Colocar neste documento** (outra aba, o que ele usa), criar novo documento ou endereço de e-mail. Exemplo: célula com `10` ligada à aba Menu. Link novo fica azul sublinhado; depois de clicado, roxo (igual a link de site).
  - **Selecionar uma célula com link sem disparar o link:** clique em outra célula e chegue nela pelas **setas do teclado**.
  - **Selecionar uma forma (botão) com link sem disparar:** segure `Ctrl` e clique com o botão esquerdo. Depois, borracha > **Remover Hiperlinks**.
  - **Como ele fez o botão "Menu":** **Inserir > Ilustrações > Formas > retângulo**, escreveu "Menu" e ligou à aba. Ao passar o mouse aparece o endereço do link (`file:///C:...`). Explicação completa fica para as aulas de dashboard.
- **Fórmulas:** nenhuma.
- **Pegadinhas e erros que ele aponta:**
  - `Delete` não tira cor nem formato; se a célula "continua estranha", use Limpar Formatos ou Limpar Tudo.
  - Limpar Somente Hiperlinks deixa o texto com cara de link (azul, sublinhado); para tirar tudo use Limpar Hiperlinks e Formatos.
  - Clicar direto numa célula ou forma com link te leva para o destino: use setas ou `Ctrl+clique`.
  - Ele insiste: não pule aulas para ir ao dashboard; sem a base de tabela e fórmulas você não acompanha.
- **No Google Sheets:** (não citado no curso)
  - Não há menu "Limpar" único. Conteúdo: `Delete`. **Formatos:** Formatar > Limpar formatação (`Ctrl+\`). Tudo: limpar formatação + `Delete`.
  - O "comentário de triângulo vermelho" do curso equivale, no Excel 365 atual, à **Nota** (botão direito > Nova Nota); o "Comentário" novo é em conversa. No Sheets há **Nota** (`Shift+F2`, triângulo preto) e **Comentário** (`Ctrl+Alt+M`). Apagar: botão direito > Excluir nota / resolver ou excluir comentário.
  - Link: Inserir > Link (`Ctrl+K`); para outra aba escolha "Páginas" ou "Intervalo de células". Remover: passe o mouse no link > ícone **Remover link** (ou selecione o intervalo, botão direito > Remover links).
  - Formas com link: no Sheets são **Desenhos** (Inserir > Desenho) ou imagens com **Atribuir script**/link, comportamento diferente.

## Atalhos do módulo

| Ação | Excel | Google Sheets (não citado no curso) |
| --- | --- | --- |
| Desfazer | `Ctrl+Z` | igual |
| Apagar conteúdo | `Delete` / Limpar Conteúdo | `Delete` |
| Limpar formatos | Página Inicial > Limpar > Limpar Formatos | `Ctrl+\` |
| Selecionar forma com link sem abrir | `Ctrl+clique` | clique simples seleciona o desenho |
| Inserir link | botão direito > Link (`Ctrl+K`, não citado no curso) | `Ctrl+K` |
| Inserir comentário/nota | botão direito > Inserir Comentário | `Shift+F2` (nota), `Ctrl+Alt+M` (comentário) |

## Ideias-chave do módulo

- Escolha o que apagar: conteúdo, formato, comentário ou link; "Limpar Tudo" só quando quiser a célula zerada.
- Use comentário/nota para instruir quem usa a planilha sem poluir a tela.
- Para editar uma célula ou botão com link, selecione por setas ou `Ctrl+clique`, nunca clique direto.
- Ao tirar link, prefira "Limpar Hiperlinks e Formatos" se não quiser que o texto continue parecendo link.
