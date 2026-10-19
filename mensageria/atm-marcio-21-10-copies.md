---
tipo: copy
dominio: mensageria
dono: Marcos Paulo
status: rascunho v2 para revisão
atualizado: 2026-10-19
fonte: mensageria/atm-marcio-21-10-plano.md; cerebros_referencias/Leandro_Ladeira/frameworks/04-email.md; mensageria/template-utility.md
---

# Ex-alunos do Holding Masters · live de 21/10 · copies

Volta para [[mensageria/atm-marcio-21-10-plano]]. Regras de copy na seção 5 do plano.

**Eixo:** o modelo mudou. A Holding de 3 células passou a ser montada sem conexão do Sistema. Na quarta, 21/10, às 19h30, o Prof. Marcio explica ao vivo o que mudou e o que isso significa para quem já estruturou holding pelo modelo antigo.

**Linha que protege a live:** a régua diz *que* mudou e *para quem* importa. O *como* fica para a live.

**Marcadores:**
- `[LINK DO GRUPO]` e `[LINK DA SALA]`.
- `[CASO REAL]`: pedir ao Marcio, não inventar.

Antes de subir, conferir o tamanho de cada API: a meta é de 194 a 236 caracteres.

---

## API (WhatsApp · Utilidade)

Todas as APIs seguem o mesmo padrão:
- **Rodapé:** "Para parar de receber mensagens, aperte Sair."
- **Botões:** URL "Entrar no grupo", que leva ao `[LINK DO GRUPO]` (URL fixa, com UTM), mais a resposta rápida "Sair".
- **Fluxo do Sair:** grava o opt-out, responde "Pronto, você não vai mais receber estas mensagens." e tira a pessoa dos próximos lotes.
- **Lotes:** um template por público (`_mql` e `_nmql`). Se a Meta classificar como Marketing, sobe a **reserva** (aviso puro), que vale para os dois públicos.

### API 1 · segunda 19/10, 20h30 · convite

**`hm21_convite_nmql`**
> Comunicado aos ex-alunos do Holding Masters: o modelo da Holding de 3 células mudou e agora é montado sem conexão do Sistema. Na quarta, 21/10, às 19h30 (horário de Brasília), o Prof. Marcio explica ao vivo. Detalhes no grupo abaixo.

**`hm21_convite_mql`**
> Comunicado aos ex-alunos do Holding Masters: o modelo da Holding de 3 células mudou. Quem já estruturou holding pelo modelo antigo precisa entender o que muda. Quarta, 21/10, às 19h30 (horário de Brasília), ao vivo. Grupo abaixo.

**Reserva**
> Atualização aos ex-alunos do Holding Masters: reunião ao vivo com o Prof. Marcio na quarta-feira, 21/10, às 19h30 (horário de Brasília), sobre o novo modelo da Holding de 3 células. O link sai no grupo abaixo.

### API 2 · terça 20/10, 09h · a notícia em detalhe

**`hm21_noticia_nmql`**
> Comunicado aos ex-alunos do Holding Masters: a Holding de 3 células passou a ser montada sem conexão do Sistema. Na quarta, 21/10, às 19h30 (horário de Brasília), o Prof. Marcio explica o que muda. O link sai só no grupo abaixo.

**`hm21_noticia_mql`**
> Comunicado aos ex-alunos do Holding Masters: as holdings estruturadas pelo modelo antigo estão na pauta. O Prof. Marcio trata disso ao vivo na quarta, 21/10, às 19h30 (horário de Brasília). O link sai só no grupo abaixo.

**Reserva**
> Atualização aos ex-alunos do Holding Masters: a Holding de 3 células não tem mais conexão com o Sistema. Reunião ao vivo na quarta, 21/10, às 19h30 (horário de Brasília). O link sai no grupo abaixo.

### API 3 · terça 20/10, 17h · pauta

**`hm21_pauta_nmql`**
> Comunicado aos ex-alunos do Holding Masters: pauta de quarta, 21/10, às 19h30 (horário de Brasília). 1. O que mudou na Holding de 3 células. 2. O que muda nas estruturas já montadas. 3. O trabalho em 2027. Grupo abaixo.

**`hm21_pauta_mql`**
> Comunicado aos ex-alunos do Holding Masters: pauta de quarta, 21/10, às 19h30 (horário de Brasília). 1. As estruturas já montadas pelo modelo antigo. 2. O novo modelo da Holding de 3 células. 3. O trabalho em 2027. Grupo abaixo.

**Reserva**
> Atualização aos ex-alunos do Holding Masters: a pauta da reunião ao vivo de quarta, 21/10, às 19h30 (horário de Brasília), está no grupo. Toque abaixo para entrar no grupo.

### API 4 · quarta 21/10, 08h · é hoje

**`hm21_hoje_nmql`**
> Lembrete aos ex-alunos do Holding Masters: é hoje, às 19h30 (horário de Brasília), a reunião ao vivo com o Prof. Marcio sobre o novo modelo da Holding de 3 células. O link da sala sai às 19h20, só no grupo abaixo.

**`hm21_hoje_mql`**
> Lembrete aos ex-alunos do Holding Masters: é hoje, às 19h30 (horário de Brasília), a reunião ao vivo com o Prof. Marcio sobre as holdings já estruturadas pelo modelo antigo. O link da sala sai às 19h20, só no grupo abaixo.

**Reserva**
> Lembrete aos ex-alunos do Holding Masters: a reunião ao vivo com o Prof. Marcio acontece hoje, 21/10, às 19h30 (horário de Brasília). O link de acesso será enviado no grupo. Entre pelo botão abaixo.

### API 5 · quarta 21/10, 18h30 · última chamada para o grupo

**`hm21_ultima_nmql` / `hm21_ultima_mql`** (o mesmo texto nos dois, para medir cada público)
> Lembrete aos ex-alunos do Holding Masters: a reunião com o Prof. Marcio começa às 19h30 (horário de Brasília). O link da sala será enviado somente no grupo, às 19h20. Toque abaixo para entrar no grupo agora.

### API 6 · quarta 21/10, 19h30 · estamos ao vivo

**`hm21_aovivo_nmql` / `hm21_aovivo_mql`**
> Lembrete aos ex-alunos do Holding Masters: a reunião ao vivo com o Prof. Marcio começou agora, às 19h30 (horário de Brasília). O link da sala está no grupo. Toque no botão abaixo para entrar e acompanhar.

---

## E-mail (modelo Ladeira)

Remetente: Prof. Marcio Carvalho de Sá. Arte única no topo de cada e-mail. Um botão por e-mail, sempre para o `[LINK DO GRUPO]`, com UTM. Duas campanhas por e-mail (MQL e não MQL) com o mesmo texto, para medir.

### E1 · segunda 19/10, 20h30 · convite (pede resposta)

- **Assunto A:** O modelo mudou: quarta, 21/10, às 19h30
- **Assunto B:** %FIRSTNAME%, preciso te contar uma coisa
- **Assunto C:** A holding que você montou ainda está no modelo antigo?
- **Pré-cabeçalho:** A Holding de 3 células saiu do Sistema

> %FIRSTNAME%,
>
> Você passou pelo Holding Masters, e por isso eu quero que você saiba por mim.
>
> O modelo mudou. A Holding de 3 células passou a ser montada sem conexão do Sistema.
>
> Isso muda a forma de estruturar e o que você entrega para o seu cliente em 2027.
>
> Na quarta-feira, 21/10, às 19h30 (horário de Brasília), eu vou reunir os ex-alunos ao vivo para explicar o que mudou e por quê. O link sai no grupo.
>
> Clique abaixo para entrar no grupo:
>
> **[ENTRAR NO GRUPO]** → `[LINK DO GRUPO]`
>
> E me responda este e-mail com uma linha: você já estruturou holding para algum cliente pelo modelo antigo? Eu leio as respostas.
>
> Forte abraço,
> Prof. Marcio

### E2 · terça 20/10, 09h · errado x certo

- **Assunto A:** Quarta, 19h30: o que muda em 2027
- **Assunto B:** Um passo atrás
- **Assunto C:** Quem continuar no modelo antigo começa 2027 atrasado
- **Pré-cabeçalho:** O jeito antigo e o jeito novo da Holding de 3 células

> %FIRSTNAME%,
>
> Tem dois jeitos de começar 2027.
>
> O primeiro é continuar estruturando holding como sempre fez, porque funcionou até aqui.
>
> O segundo é entender o que mudou antes que o cliente pergunte.
>
> `[CASO REAL]` *(história de 3 a 4 linhas contada pelo Marcio: alguém que seguiu no modelo antigo e o que isso custou. Sem nome de cliente e sem número de patrimônio. Se não vier, este parágrafo sai.)*
>
> Holding familiar é método, não é improviso. E o método mudou.
>
> Na quarta-feira, 21/10, às 19h30 (horário de Brasília), eu mostro ao vivo o que mudou.
>
> Clique abaixo para entrar no grupo, onde sai o link:
>
> **[ENTRAR NO GRUPO]** → `[LINK DO GRUPO]`
>
> Forte abraço,
> Prof. Marcio

### E3 · terça 20/10, 17h · pauta

- **Assunto A:** A pauta de quarta: três pontos, uma hora
- **Assunto B:** E as holdings que você já montou?
- **Assunto C:** O que fazer com a estrutura que já existe
- **Pré-cabeçalho:** Quarta, 21/10, às 19h30, ao vivo

> %FIRSTNAME%,
>
> A pergunta que mais vou ouvir na quarta é esta: "e as holdings que eu já montei?"
>
> Ela está na pauta. São três pontos, em uma hora:
>
> 1. O que mudou na Holding de 3 células, que saiu do Sistema.
> 2. O que isso significa para as estruturas que você já montou.
> 3. Como organizar o trabalho com os clientes em 2027.
>
> Quarta-feira, 21/10, às 19h30 (horário de Brasília), ao vivo.
>
> Clique abaixo para entrar no grupo:
>
> **[ENTRAR NO GRUPO]** → `[LINK DO GRUPO]`
>
> Forte abraço,
> Prof. Marcio

### E4 · quarta 21/10, 08h · é hoje

- **Assunto A:** É hoje, às 19h30
- **Assunto B:** %FIRSTNAME%, hoje à noite
- **Assunto C:** Hoje eu explico o que mudou
- **Pré-cabeçalho:** O link da sala sai no grupo às 19h20

> %FIRSTNAME%,
>
> É hoje. Às 19h30 (horário de Brasília) eu explico ao vivo o que mudou na Holding de 3 células.
>
> O link da sala sai no grupo, às 19h20. Se ainda não entrou, clique abaixo:
>
> **[ENTRAR NO GRUPO]** → `[LINK DO GRUPO]`
>
> Forte abraço,
> Prof. Marcio

### E5 · quarta 21/10, 15h · o que eu faria no seu lugar

- **Assunto A:** Hoje, 19h30: o que eu faria no seu lugar
- **Assunto B:** Uma hora da sua noite
- **Assunto C:** Antes do seu cliente perguntar
- **Pré-cabeçalho:** Faltam algumas horas

> %FIRSTNAME%,
>
> Se eu estivesse no seu lugar, faria uma coisa hoje: separaria uma hora, das 19h30 às 20h30, sem interrupção.
>
> O cliente que estruturou holding com você vai ouvir falar dessa mudança. É melhor que ouça de você, e que você já saiba responder.
>
> Clique abaixo para entrar no grupo, onde sai o link:
>
> **[ENTRAR NO GRUPO]** → `[LINK DO GRUPO]`
>
> Forte abraço,
> Prof. Marcio

### E6 · quarta 21/10, 18h30 · última chamada para o grupo

- **Assunto A:** Última chamada: o link sai às 19h20
- **Assunto B:** Falta uma hora
- **Assunto C:** Quem não estiver no grupo não recebe o link
- **Pré-cabeçalho:** 19h30, horário de Brasília

> %FIRSTNAME%,
>
> Em uma hora eu começo. O link da sala sai só no grupo, às 19h20.
>
> **[ENTRAR NO GRUPO]** → `[LINK DO GRUPO]`
>
> Forte abraço,
> Prof. Marcio

### E7 · quarta 21/10, 19h30 · estamos ao vivo

- **Assunto A:** Estamos ao vivo
- **Assunto B:** Começou agora
- **Assunto C:** %FIRSTNAME%, já estou na sala
- **Pré-cabeçalho:** O link está no grupo

> %FIRSTNAME%,
>
> Começou. Estou ao vivo agora. O link da sala está no grupo:
>
> **[ENTRAR NO GRUPO]** → `[LINK DO GRUPO]`
>
> Forte abraço,
> Prof. Marcio

---

## Grupo

**Boas-vindas (automática, ao entrar)**
> Seja bem-vindo. Este é o grupo da reunião ao vivo do Prof. Marcio com os ex-alunos do Holding Masters, na quarta, 21/10, às 19h30 (horário de Brasília). O link da sala sai aqui às 19h20. Deixe as notificações ligadas.

**G1 · terça 20/10 (uma mensagem só, de preferência áudio do Marcio)**
Roteiro do áudio, até 1 minuto:
1. Quem fala.
2. O modelo mudou: a Holding de 3 células saiu do Sistema.
3. Na quarta ele explica o que isso significa para quem já montou holding.
4. Pedido: trazer a dúvida para a reunião.

Não revelar o como.

**G2 · quarta 21/10, 08h**
> Bom dia. É hoje, às 19h30 (horário de Brasília). O link da sala sai aqui às 19h20.

**G3 · quarta 21/10, 18h30**
> Começamos em uma hora. Às 19h20 o link da sala chega aqui.

**G4 · quarta 21/10, 19h20** (pode marcar todos)
> A sala está aberta: `[LINK DA SALA]`
> Começamos às 19h30. Já pode entrar.

**G5 · quarta 21/10, 19h30** (pode marcar todos)
> Estamos ao vivo. Entre agora: `[LINK DA SALA]`

---

## Conferência antes de aprovar

- [ ] Nenhuma peça cita Time Holding Brasil, oferta, preço, Implementação, Black Friday, acesso, vencimento, renovação ou replay
- [ ] "Marcio" sem acento; sem travessão; sem emoji
- [ ] Toda API com o botão para o grupo; um botão por e-mail
- [ ] `[CASO REAL]` preenchido pelo Marcio ou retirado
- [ ] APIs dentro de 194 a 236 caracteres
