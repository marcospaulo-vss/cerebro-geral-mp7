---
tipo: nota-de-curso
curso: Excel Inovador Express (Matheus do Excel)
modulo: "11 - Como proteger seu Excel por completo"
aulas: "#F062 a #F067"
atualizado: 2026-10-28
---

# Módulo 11 — Proteger o Excel (planilha, intervalos, imagens, pasta e arquivo)

Volta para [[cursos/excel-inovador-express-matheus-do-excel/CURSO|ficha do curso]].

## Em uma frase

Proteção no Excel tem quatro camadas que se somam: **proteger planilha** (trava células e objetos marcados como "Bloqueado"), **permitir edição de intervalos** (exceções com senha dentro da planilha protegida), **proteger pasta de trabalho** (trava a estrutura: abas) e **senha de abertura do arquivo** (ninguém nem vê o conteúdo).

## Aulas

### #F062 — Proteger Planilha

- **O que ensina:** travar a aba inteira para que ninguém apague ou altere dados (ex.: você manda a planilha para alguém que não sabe Excel, a pessoa apaga um dado e não sabe recuperar).
- **Passo a passo:**
  1. Guia **Revisão > Proteger Planilha**.
  2. Na caixa, já vêm marcadas **"Selecionar células bloqueadas"** e **"Selecionar células desbloqueadas"**.
  3. Senha é opcional. Com senha, o Excel pede para **reinserir a senha** (confirmação). Na aula: `123`.
  4. OK. A partir daí não dá para pintar célula (Página Inicial fica inativa), nem mudar largura/altura, nem apagar.
  5. Para voltar a editar: **Revisão > Desproteger Planilha** (pede a senha, se houver).
- **Permissões que você pode liberar na mesma caixa** (lista "Permitir que todos os usuários desta planilha possam"): ele demonstra **Formatar células** (com ela marcada, consegue pintar a E4 de amarelo com a planilha protegida) e **Inserir colunas** (com ela marcada, `Ctrl` + `+` na coluna D insere coluna; desmarcada, o Excel bloqueia). Para mudar as permissões é preciso desproteger e proteger de novo.
- **Pegadinhas e erros que ele aponta:** senha esquecida **não se recupera**; por isso o Excel pede a confirmação. Proteger sem senha também vale (qualquer um desprotege, mas evita alteração acidental).
- **No Google Sheets:** existe com outra lógica (não citado no curso): **Dados > Proteger páginas e intervalos > Página** (pode marcar "Exceto determinadas células"). Não há senha: a proteção é por **usuário/e-mail** ("Restringir quem pode editar") ou só **"Mostrar um aviso ao editar"**. Não existe a lista granular "formatar células / inserir colunas".

### #F063 e #F064 — Permitir a Edição de Intervalos (com a planilha bloqueada)

As duas tags são a mesma aula (título com e sem acento; texto ~94% igual, só variação do Whisper).

- **O que ensina:** proteger só parte da planilha (ex.: a coluna "Salário base") e deixar o resto editável, ou exigir senha específica por intervalo.
- **Passo a passo — jeito 1 (desbloquear células antes de proteger):**
  1. Selecione as células que **devem continuar editáveis**.
  2. `Ctrl + 1` (Formatar Células) > aba **Proteção** > desmarque **Bloqueadas** > OK.
  3. **Revisão > Proteger Planilha** > OK.
  4. Resultado: só as células desbloqueadas aceitam edição; o resto fica travado.
  - Para reverter: desproteja, selecione, `Ctrl + 1` > Proteção > marque **Bloqueadas** de novo.
- **Passo a passo — jeito 2 (Permitir Edição de Intervalos, com senha por intervalo):**
  1. Planilha desprotegida. **Revisão > Permitir Edição de Intervalos > Novo**.
  2. **Título:** "Salário base". **Referencia-se às células:** clique na setinha e selecione o intervalo (na aula, até a G14). **Senha do intervalo:** `123` > OK > confirme a senha.
  3. Pode criar outras regras na mesma caixa (ex.: título "Telefone", intervalo já pré-preenchido se você selecionou antes, senha própria — na aula "23" (transcrição incerta)).
  4. **Revisão > Proteger Planilha** > OK.
  5. Ao tentar editar uma célula de um intervalo liberado, o Excel abre uma caixa **pedindo a senha do intervalo**; digitada a senha, dá para apagar, pintar etc.
- **Pegadinhas e erros que ele aponta:** são **duas mensagens diferentes**: a caixa de senha do intervalo (edição permitida com senha) e o aviso de "a célula está em uma planilha protegida" (bloqueio puro). A regra de intervalo só tem efeito **depois** de proteger a planilha. Por padrão **toda célula nasce "Bloqueada"**; o bloqueio só vale quando a planilha é protegida.
- **No Google Sheets:** (não citado no curso) **Dados > Proteger páginas e intervalos > Intervalo**: cada intervalo protegido tem sua lista de editores. Não há senha por intervalo; o equivalente é dar permissão por e-mail.

### #F065 — Protegendo Imagens ou Formas

- **O que ensina:** imagens e formas seguem a mesma regra das células: têm a propriedade "Bloqueado" e ficam travadas quando a planilha é protegida.
- **Passo a passo:**
  1. Buscar uma imagem PNG (fundo transparente) no Google: **Ferramentas > Cor > Transparente** no Google Imagens. PNG transparente aparece com o fundo "quadriculado".
  2. Botão direito na imagem > **Copiar imagem** > no Excel `Ctrl + V` (não precisa salvar a imagem no computador antes).
  3. Botão direito na imagem > **Formatar Imagem** > terceiro ícone (Tamanho e Propriedades) > **Propriedades** > caixa **Bloqueado**.
  4. Marcado + planilha protegida = não dá nem para selecionar a imagem. Desmarcado + planilha protegida = imagem pode ser movida, editada e apagada (desfazer com `Ctrl + Z`).
- **Pegadinhas e erros que ele aponta:** com a planilha protegida, o `Ctrl + V` da imagem falha — desproteja antes de colar. Nem toda imagem com "quadradinhos" é PNG transparente de verdade (às vezes o quadriculado é desenhado na imagem).
- **No Google Sheets:** não existe bloqueio de imagem/desenho flutuante (não citado no curso). Imagem **dentro da célula** (Inserir > Imagem > Imagem na célula, ou `=IMAGE()`) fica protegida junto com a célula.

### #F066 — Proteger Pasta de Trabalho

- **O que ensina:** proteger a **estrutura** do arquivo (as abas), não o conteúdo das células.
- **Passo a passo:** **Revisão > Proteger Pasta de Trabalho** > senha opcional > **Estrutura** já vem marcada > OK.
- **Efeito:** não dá para criar nova aba; botão direito numa aba não permite **inserir, excluir, renomear, mover, ocultar/reexibir**. Mas **dentro** das abas tudo continua editável (porque a planilha em si não está protegida).
- **Proteção completa ("grau 2", nas palavras dele):** Proteger Planilha + Proteger Pasta de Trabalho juntos — nada se altera, nem a estrutura nem as células (a imagem deixada desbloqueada na aula anterior continua editável).
- **Pegadinhas e erros que ele aponta:** nenhuma das duas proteções impede **abrir e ler** o arquivo; para isso é a aula seguinte.
- **No Google Sheets:** não há "proteger estrutura" (não citado no curso). Quem é **Editor** pode criar/renomear/apagar abas; controle real é via compartilhamento (Leitor/Comentarista) e proteção de cada página.

### #F067 — Proteger seu documento por completo (senha para abrir)

- **O que ensina:** colocar senha de abertura no arquivo, para dados confidenciais (vale para todo o Office: Excel, Word etc.).
- **Passo a passo:**
  1. **Arquivo > Salvar Como > Procurar** (abre a janela do Windows).
  2. Ao lado do botão **Salvar**: **Ferramentas > Opções Gerais**.
  3. **Senha de proteção** (senha para abrir): na aula `123` > OK > reinserir a senha > Salvar (substituir o arquivo existente).
  4. Fechou e reabriu: o Excel mostra a janela de senha e **nada do conteúdo aparece** até digitar a senha correta.
- **Pegadinhas e erros que ele aponta:** depois de salvar "nada acontece" na tela; o efeito só aparece ao reabrir. Senha esquecida = arquivo perdido.
- **No Google Sheets:** não existe senha de abertura (não citado no curso). O equivalente é **compartilhamento restrito** (só pessoas adicionadas) e, se precisar mandar o arquivo, baixar como `.xlsx` e proteger no Excel.

## Atalhos do módulo

| Atalho / caminho | O que faz |
| ---------------- | --------- |
| Revisão > Proteger Planilha | Trava células e objetos marcados como Bloqueado |
| Revisão > Permitir Edição de Intervalos | Cria exceções com senha por intervalo |
| Revisão > Proteger Pasta de Trabalho | Trava a estrutura (abas) |
| Arquivo > Salvar Como > Ferramentas > Opções Gerais | Senha para abrir o arquivo |
| `Ctrl + 1` > Proteção | Marcar/desmarcar "Bloqueadas" nas células |
| `Ctrl` + `+` | Inserir coluna/linha (só funciona protegida se "Inserir colunas" estiver permitido) |
| `Ctrl + Z` | Desfazer |
| `Alt, V, L` | Atalho para Proteger Planilha (visto no módulo 12) |

## Ideias-chave do módulo

- Toda célula já nasce "Bloqueada": desbloqueie (`Ctrl + 1` > Proteção) o que deve ficar editável **antes** de proteger a planilha.
- Planilha protege conteúdo; pasta de trabalho protege abas; senha de abertura protege a leitura. Para dado confidencial, só a terceira resolve.
- Use "Permitir Edição de Intervalos" quando cada área tiver um responsável com senha própria.
- Imagens e formas também têm "Bloqueado" — confira antes de mandar um painel com botões.
- Senha esquecida não se recupera: guarde a senha fora do arquivo (nunca no próprio repositório).
- No Google Sheets a lógica é por pessoa (e-mail), não por senha.
