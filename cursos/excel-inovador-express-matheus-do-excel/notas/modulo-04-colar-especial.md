---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "04 - Explorando todas as opcoes do Colar Especial"
aulas: "#F029 a #F031"
atualizado: 2026-10-28
---
# Módulo 04 — Colar Especial

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

Depois de copiar (`Ctrl+C`), o menu **Colar** da Página Inicial tem 14 jeitos de colar: cada um escolhe o que vai junto (fórmula, valor, formato de número, cor e alinhamento, borda, largura da coluna, vínculo ou imagem), e saber qual usar evita levar fórmula ou formatação que você não queria.

## Aulas

### #F029 — Introdução: Colar Especial

- **O que ensina:** apresenta o tema e a planilha de apoio. Para cada uma das 14 opções há uma aba com o nome da opção e o ícone dela; um botão **Menu** em cada aba leva de volta ao índice. O instrutor avisa que a planilha parece avançada (botões com hiperlink), mas que só vai ensinar os botões mais à frente, nas aulas de dashboard.
- **Passo a passo:** digite um valor (ex.: `500`), selecione a célula, `Ctrl+C`, depois **Página Inicial > Colar > seta para baixo** (abaixo do ícone de prancheta). Abre a lista com os 14 ícones; passar o mouse mostra o nome de cada um.
- **Por que importa:** colar especial é muito usado na construção de dashboard, mas serve para qualquer planilha.
- **No Google Sheets:** existe **Editar > Colar especial** (ou botão direito > Colar especial), com menos opções (ver tabela no fim). (não citado no curso)

### #F030 — Cada detalhe do Colar Especial #1

Planilha-exemplo usada em todas as opções: **E2 = 2** (número, centralizado, fundo azul) e **F2 = fórmula** abaixo, formatada como **porcentagem** (aparece `1000%`), com fundo azul e centralizada. Para ver melhor, ele desliga **Exibir > Linhas de Grade** (e **Títulos**).

```
=E2*5      → 10, que com formato de porcentagem aparece como 1000%
```

Ordem das opções na lista (grupo **Colar**, depois **Colar Valores**, depois **Outras Opções de Colagem**):

1. **Colar (normal):** igual a `Ctrl+V`. Leva tudo: conteúdo, fórmula, formato, cor, alinhamento, bordas.
2. **Fórmulas:** leva só o que está escrito na célula (a fórmula continua fórmula). **Não** leva cor de preenchimento, cor da fonte, alinhamento nem formato de número. Resultado: aparece `2` e `10` (não `1000%`), sem azul, sem centralizar. Se F2 estiver no formato Número (`10,0`), cola `10` sem as casas.
3. **Fórmulas e formatação de número:** leva a fórmula **e** o formato de número (aparece `1000%`), mas **não** leva cor de fundo nem alinhamento centralizado.
4. **Manter formatação original:** cola tudo, idêntico à origem (fórmula, %, cor, alinhamento).
5. **Sem bordas:** cola tudo **menos as bordas**. Exemplo: célula com borda vermelha vira célula sem borda no destino.
6. **Manter largura da coluna original:** cola normalmente **e** ajusta a largura da coluna de destino igual à da origem (F2 era bem mais larga; ao colar começando em H2, a coluna de destino ficou com a mesma largura). Comparação feita na aula: `Ctrl+V` comum mantém a largura do destino; esta opção copia a largura. (transcrição incerta quanto às colunas de destino exatas)
7. **Transpor:** o que está em linha (horizontal) vira coluna (vertical), e vice-versa. Copiar a coluna transposta e transpor de novo volta para linha.
8. **Valores:** cola só o **resultado** do cálculo, sem fórmula e sem formato. F2 cola como `10` (o valor real; o `1000%` era só aparência). Mudar E2 depois **não** altera o colado.
9. **Valores e formatação de número:** cola o resultado **com** o formato de número (`1000%`; se a origem estiver em Moeda, vem em Moeda). Não leva alinhamento nem cor de fundo.
10. **Valores e formatação original:** cola o resultado com **toda** a formatação (cor, centralizado, %). Na célula colada não há fórmula, só `1000%` fixo: alterar E2 muda F2 mas não a cópia.

Ferramenta citada de passagem: **Pincel de Formatação** (Página Inicial, ícone de pincel). Selecione a célula modelo, clique no pincel e arraste sobre as células de destino: elas recebem a mesma formatação (ex.: a borda vermelha).

- **Pegadinhas e erros que ele aponta:**
  - O que você vê (`1000%`) não é o valor guardado (`10`). "Valores" cola o guardado.
  - As opções "Fórmulas", "Fórmulas e formatação de número" e as duas primeiras de "Valores" **não** trazem o alinhamento centralizado: confira a guia Alinhamento depois de colar.
  - Para limpar o exemplo ele usa **Página Inicial > Limpar (borracha) > Limpar Tudo** (ver módulo 05).
- **No Google Sheets:** (não citado no curso)
  - Colar normal: `Ctrl+V`. **Só valores:** `Ctrl+Shift+V` (ou Colar especial > Somente valores). **Só formatação:** `Ctrl+Alt+V` (Colar especial > Somente formato).
  - Colar especial também tem: Somente fórmula, Somente formatação condicional, Somente validação de dados, **Transposto**, **Somente largura da coluna**, **Tudo, exceto bordas**.
  - Não existe "Fórmulas e formatação de número" nem "Valores e formatação de número" como opção única: cole valores e depois aplique o formato, ou use Pintar formatação.
  - Pincel de formatação = **Pintar formatação** (ícone de rolo na barra).

### #F031 — Cada detalhe do Colar Especial #2

11. **Formatação:** cola **só** o formato (Número em E5, Porcentagem em F5, cor, alinhamento), **sem** conteúdo. As células ficam vazias, mas o que você digitar nelas já sai formatado.
12. **Colar Vínculo:** cria, no destino, uma referência à célula de origem. Na aparência quase nada muda, mas E5 contém `=E2` e F5 `=F2`; clicar na barra de fórmulas destaca E2 em azul. Mudar E2 (ex.: para 5) muda tudo o que depende dela. **Não** leva formatação: o `10` aparece como número, não `1000%`, e sem fundo azul.

```
=E2      (o que o Colar Vínculo grava em E5)
=F2      (o que grava em F5)
```

13. **Imagem:** cola uma "foto" estática das células. Vantagem: pode ser movida, redimensionada e posicionada livremente (entre colunas, maior, centralizada) sem mexer na largura de colunas nem bagunçar dados vizinhos; útil para apresentação. Não acompanha alterações: se E2 mudar, a imagem continua mostrando `2` e `1000%`.
14. **Imagem Vinculada:** parece uma imagem (pode arrastar, redimensionar), mas **se atualiza** quando as células de origem mudam. Ex.: digitar 5 em E2 muda a imagem na hora. Ele adianta que vai usar isso em dashboard (ex.: título que muda sem colar de novo).

- **Pegadinhas e erros que ele aponta:**
  - Colar Vínculo traz o **conteúdo** (referenciado) mas não o **formato**: são coisas diferentes.
  - Texto dentro de célula é difícil de posicionar (precisa `Ctrl+X`, alargar coluna e afeta a coluna inteira); por isso ele prefere imagem para elementos visuais.
- **No Google Sheets:** (não citado no curso)
  - Colar vínculo não existe: digite `=E2` (ou copie a referência) manualmente.
  - Imagem estática: não há "colar como imagem" de células; dá para inserir uma captura com **Inserir > Imagem**.
  - Imagem vinculada (câmera) **não existe**. Alternativas: montar o "título dinâmico" numa célula com fórmula (`="Vendas de "&B1`) ou usar gráfico/tabela dinâmica, que se atualizam.

## Atalhos do módulo

| Ação | Excel | Google Sheets (não citado no curso) |
| --- | --- | --- |
| Copiar / colar | `Ctrl+C` / `Ctrl+V` | igual |
| Desfazer | `Ctrl+Z` | igual |
| Abrir caixa Colar Especial | `Ctrl+Alt+V` (não citado no curso) | — (menu Editar > Colar especial) |
| Colar só valores | Colar > Valores | `Ctrl+Shift+V` |
| Colar só formatação | Colar > Formatação | `Ctrl+Alt+V` |
| Ocultar linhas de grade / títulos | Exibir > Linhas de Grade / Títulos | Ver > Mostrar > Linhas de grade |
| Copiar formato de uma célula | Pincel de Formatação | Pintar formatação |

## Ideias-chave do módulo

- Antes de colar, pergunte "quero a fórmula, o resultado ou só a aparência?" e escolha a opção certa; `Ctrl+V` leva tudo.
- Para "congelar" um cálculo (tirar a fórmula e manter o número), use **Colar Valores**; se precisar do % ou R$, use **Valores e formatação de número**.
- Para criar ligação entre células sem digitar, use **Colar Vínculo** (gera `=célula`), lembrando que o formato não vai junto.
- Para virar linha em coluna sem redigitar, **Transpor**.
- Em dashboard, use **Imagem Vinculada** para blocos que precisam ser posicionados livremente e continuar atualizados.
