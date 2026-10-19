---
tipo: copy
dominio: mensageria
dono: Marcos Paulo
status: rascunho para revisão (Isabela revisa, Arthur aprova)
atualizado: 2026-10-19
fonte: mensageria/atm-marcio-21-10-plano.md; docs "[THB ATIVOS] API / E-MAIL / GRUPOS · LIVE 19-10"; cerebros_referencias/Leandro_Ladeira/frameworks/04-email.md
---

# ATM do Marcio · 21/10 · copies de API e e-mail

Volta para [[mensageria/atm-marcio-21-10-plano]]. Regras de copy na seção 6 do plano.

**Eixo:** o modelo mudou. A Holding de 3 células passou a ser montada sem conexão do Sistema. Na quarta, 21/10, às 19h30, o Prof. Marcio reúne os ex-alunos ao vivo para explicar o que mudou e o que isso significa para quem já estruturou holding pelo modelo antigo.

**Linha que protege a live:** a régua diz *que* mudou e *para quem* importa. *Como* fazer fica para a live.

**Marcadores:** `[LINK DE CONFIRMAÇÃO]` (destino do "confirmar presença" no e-mail), `[LINK DA SALA]`, `[CASO REAL]` (pedir ao Marcio; não inventar). Antes de subir, conferir o tamanho de cada texto de API: a meta é de 194 a 236 caracteres.

---

## API (WhatsApp · Infobip)

Rodapé de todas: "Para parar de receber mensagens, aperte Sair."

**Botões:**
- **W1, W2 e W3:** respostas rápidas "Confirmar presença" e "Sair".
- **W4 e W5:** botão de URL "Entrar na sala", que leva ao `[LINK DA SALA]` com URL fixa, mais "Sair".

**Fluxo dos botões:**
- **Confirmar presença:** grava a tag `atm21_confirmado` e responde: "Presença confirmada. O link da sala chega aqui na quarta, 21/10, às 18h30 (horário de Brasília)."
- **Sair:** grava o opt-out, responde "Pronto, você não vai mais receber estas mensagens." e tira a pessoa dos próximos disparos.

A V1 é a versão mais trabalhada e a V5 é aviso puro. Sobe a V1; se a Meta classificar como Marketing, sobe a seguinte, até a V5. As versões V2 a V4 se escrevem degrau a degrau, na hora de submeter.

### W1 · terça 20/10, 09h · `atm21_noticia`

**V1**
> Comunicado aos ex-alunos do Time Holding Brasil: o modelo da Holding de 3 células mudou e agora é montado sem conexão do Sistema. Na quarta, 21/10, às 19h30 (horário de Brasília), o Prof. Marcio explica ao vivo. Confirme abaixo.

**V5**
> Atualização do Time Holding Brasil: reunião ao vivo com o Prof. Marcio na quarta-feira, 21/10, às 19h30 (horário de Brasília), sobre a mudança no modelo da Holding de 3 células. Para confirmar presença, use o botão abaixo.

### W2 · terça 20/10, 17h · `atm21_amanha` (só para quem não confirmou)

**V1**
> Atualização do Time Holding Brasil: é amanhã, quarta, 21/10, às 19h30 (horário de Brasília). O Prof. Marcio mostra aos ex-alunos o que mudou na Holding de 3 células, que saiu do Sistema. Confirme sua presença abaixo.

**V5**
> Lembrete do Time Holding Brasil: a reunião ao vivo com o Prof. Marcio acontece amanhã, 21/10, às 19h30 (horário de Brasília). O link de acesso será enviado por aqui. Para confirmar presença, use o botão abaixo.

### W3 · quarta 21/10, 08h · `atm21_hoje`

**V1**
> Atualização do Time Holding Brasil: é hoje, às 19h30 (horário de Brasília). O Prof. Marcio explica aos ex-alunos o que muda com a Holding de 3 células sem conexão do Sistema. O link chega por aqui às 18h30. Confirme abaixo.

**V5**
> Lembrete do Time Holding Brasil: a reunião ao vivo com o Prof. Marcio acontece hoje, 21/10, às 19h30 (horário de Brasília). O link de acesso será enviado por aqui às 18h30. Para confirmar presença, use o botão abaixo.

### W4 · quarta 21/10, 18h30 · `atm21_1hora`

**V1**
> Atualização do Time Holding Brasil: em uma hora, às 19h30 (horário de Brasília), o Prof. Marcio começa a reunião ao vivo sobre o novo modelo da Holding de 3 células. O link da sala já está no botão abaixo.

**V5**
> Lembrete do Time Holding Brasil: a reunião ao vivo com o Prof. Marcio começa hoje, às 19h30 (horário de Brasília). O link de acesso à sala está no botão abaixo.

### W5 · quarta 21/10, 19h30 · `atm21_aovivo`

**V1**
> Atualização do Time Holding Brasil: a reunião com o Prof. Marcio sobre o novo modelo da Holding de 3 células já começou, ao vivo. Toque no botão abaixo para entrar na sala.

**V5**
> Lembrete do Time Holding Brasil: a reunião ao vivo com o Prof. Marcio está acontecendo agora (19h30, horário de Brasília). O link de acesso à sala está no botão abaixo.

---

## E-mail (ActiveCampaign · modelo Ladeira)

Remetente: Prof. Marcio Carvalho de Sá. Arte única no topo de cada e-mail. Um botão por e-mail.

### E1 · terça 20/10, 08h · a notícia (pede resposta)

- **Assunto A:** O modelo mudou: quarta, 21/10, às 19h30
- **Assunto B:** %FIRSTNAME%, preciso te contar uma coisa
- **Assunto C:** A holding que você montou ainda está no modelo antigo?
- **Pré-cabeçalho:** A Holding de 3 células saiu do Sistema

> %FIRSTNAME%,
>
> Você já fez parte do Time Holding Brasil, e por isso eu quero que você saiba por mim.
>
> O modelo mudou. A Holding de 3 células passou a ser montada sem conexão do Sistema.
>
> Isso muda a forma de estruturar e muda o que você entrega para o seu cliente em 2027.
>
> Na quarta-feira, 21/10, às 19h30 (horário de Brasília), eu vou reunir os ex-alunos ao vivo para explicar o que mudou e por quê.
>
> Clique no botão abaixo para confirmar a sua presença:
>
> **[CONFIRMAR PRESENÇA]** → `[LINK DE CONFIRMAÇÃO]`
>
> E me responda este e-mail com uma linha: você já estruturou holding para algum cliente pelo modelo antigo? Eu leio as respostas.
>
> Forte abraço,
> Prof. Marcio

### E2 · terça 20/10, 14h · errado x certo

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
> `[CASO REAL]` *(história curta, de 3 a 4 linhas, contada pelo Marcio: um profissional que seguiu no modelo antigo e o que isso custou. Sem nome de cliente e sem número de patrimônio.)*
>
> Holding familiar é método, não é improviso. E o método mudou.
>
> Na quarta-feira, 21/10, às 19h30 (horário de Brasília), eu mostro ao vivo o que mudou na Holding de 3 células.
>
> Clique abaixo para confirmar a sua presença:
>
> **[CONFIRMAR PRESENÇA]** → `[LINK DE CONFIRMAÇÃO]`
>
> Forte abraço,
> Prof. Marcio

### E3 · terça 20/10, 17h · "e as holdings que eu já montei?"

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
> Clique abaixo para confirmar a sua presença:
>
> **[CONFIRMAR PRESENÇA]** → `[LINK DE CONFIRMAÇÃO]`
>
> Forte abraço,
> Prof. Marcio

### E4 · quarta 21/10, 08h · é hoje

- **Assunto A:** É hoje, às 19h30
- **Assunto B:** %FIRSTNAME%, hoje à noite
- **Assunto C:** Hoje eu explico o que mudou
- **Pré-cabeçalho:** O link da sala chega às 18h30

> %FIRSTNAME%,
>
> É hoje. Às 19h30 (horário de Brasília) eu explico ao vivo o que mudou na Holding de 3 células.
>
> Às 18h30 eu te mando o link da sala, por aqui e pelo WhatsApp.
>
> Se ainda não confirmou, clique abaixo:
>
> **[CONFIRMAR PRESENÇA]** → `[LINK DE CONFIRMAÇÃO]`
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
> Porque o cliente que estruturou holding com você vai ouvir falar dessa mudança. É melhor que ele ouça de você, e que você já saiba responder.
>
> Clique abaixo para confirmar a sua presença:
>
> **[CONFIRMAR PRESENÇA]** → `[LINK DE CONFIRMAÇÃO]`
>
> Forte abraço,
> Prof. Marcio

### E6 · quarta 21/10, 18h30 · começa em uma hora

- **Assunto A:** Começa em uma hora: o link da sala
- **Assunto B:** Seu link para as 19h30
- **Assunto C:** Já pode guardar o link
- **Pré-cabeçalho:** 19h30, horário de Brasília

> %FIRSTNAME%,
>
> Em uma hora, às 19h30 (horário de Brasília), eu começo.
>
> Clique abaixo para entrar na sala:
>
> **[ENTRAR NA SALA]** → `[LINK DA SALA]`
>
> Forte abraço,
> Prof. Marcio

### E7 · quarta 21/10, 19h30 · estamos ao vivo

- **Assunto A:** Estamos ao vivo
- **Assunto B:** Começou agora
- **Assunto C:** %FIRSTNAME%, já estou na sala
- **Pré-cabeçalho:** Clique e entre

> %FIRSTNAME%,
>
> Começou. Estou ao vivo agora.
>
> **[ENTRAR NA SALA]** → `[LINK DA SALA]`
>
> Forte abraço,
> Prof. Marcio

---

## Conferência antes de aprovar

- [ ] Nenhuma peça cita oferta, preço, Implementação, Holding Masters como produto, Black Friday, acesso, vencimento, renovação ou replay
- [ ] "Marcio" sem acento; "Time Holding Brasil" por extenso; sem travessão; sem emoji
- [ ] Um botão por e-mail; nenhum ângulo repetido
- [ ] `[CASO REAL]` preenchido pelo Marcio ou o parágrafo retirado
- [ ] Textos de API dentro de 194 a 236 caracteres, depois de trocar marcadores
