---
tipo: area
atualizado: 2026-12-18
---

# Área 8 · Execução dos disparos

Dono: Marcos Paulo. Parte do [[../mapa-das-areas]]. Situação: **regras fechadas** em 18/12/2026 (rodadas 1 a 3). Falta construir (ver Pendências).

## Quem envia

| Pessoa | Pode enviar | Precisa de aprovação |
|---|---|---|
| Marcos Paulo | sim | não |
| Arthur Galvão | sim | não |
| João Pedro | sim | não |
| Thomas, Caio Marcondes | sim | não |

Sempre com ordem do Marcos: template em Marketing; oferta e preço; envio que estoure o teto do projeto. Envio em massa não precisa de ordem (decisão de 18/12).

Todo envio feito por qualquer pessoa, em qualquer ferramenta (inclusive fluxo do n8n), é avisado ao Marcos no Slack no canal privado **#mensageria-vigia** (criado em 18/12; ligado ao fluxo `[mensageria 2027] Avisos no Slack` em 18/12).

## Regras

1. Tudo nasce Utilidade. Aprovou como Marketing: cria a variante Utilidade na hora, submete e registra o aprendizado.
2. Teste **10 minutos antes** de todo envio: API no 1203 e no Arthur; e-mail para Marcos e Arthur; grupo no Contingência. O Marcos revisa; **sem objeção dele, sai no horário**. Se ele disser "não envia", não sai.
3. Conta ou número conectado e sem bloqueio.
4. Lista refeita no minuto do envio: tira inscritos, compradores e quem não deve receber (economiza custo).
5. Link certo para o público (inscrito: sala; não inscrito: página), **sempre pelo Switchy**, para poder trocar o destino depois.
6. Horário nunca redondo: minuto múltiplo de 3 ou de 7, alternando como teste A/B; registrar qual foi usado e comparar o desempenho. Qualquer hora do dia é permitida.
7. Custo estimado dentro do teto do projeto; custo real gravado quando sair.
8. Linha na planilha do evento antes de sair.
9. Acima de 5 mil pessoas: lotes de 1.000 em sequência, sem esperar conferência. Aprovado em 18/12: só para sozinho se o primeiro lote tiver mais de 20% de recusa técnica (caso de 18/11, 9.226 recusados por parâmetro do template).
10. Ninguém recebe a mesma peça duas vezes.
11. Qualquer item falhou: **bloqueia, não envia**.

## Registro de cada envio (para medir e aprender)

Autor · data e hora · fase (aquecimento, CPL, replay, recuperação, carrinho…) · estratégia · copy · arte ou GIF · público e tamanho · link do Switchy · custo estimado · custo real · entregues, lidas, cliques · ação esperada e resultado · leitura (por que deu certo ou errado).

## Como funcionam as travas

- **Onde controlamos (scripts e Claude Code):** bloqueio antes do envio, item a item.
- **Onde não controlamos (painel do SendFlow, Infobip, AC, usado por várias pessoas):** não dá para travar o botão; o vigia do n8n detecta envio sem linha na planilha ou sem autor e avisa.

## Envio ao vivo

Padrão por evento (vai para o modelo de régua, área 1.2): grupo de 10 em 10 minutos, pitch no CPL3, APIs durante a live. Envio por comando: teste imediato para o Marcos e envio logo depois; sem objeção dele, sai.

## Avisos no #mensageria-vigia (aprovado 18/12)

Toda mensagem marca o Marcos Paulo (pop-up), postada pelo app **"Mensageria Marcos Paulo"** (bot @mensageria-marcos-paulo) no **Slack próprio dele** (workspace "Marcos Paulo", marcos-paulo-mundo.slack.com), canal privado #mensageria-vigia; criado em 18/12 porque o Slack da empresa (gratuito) bateu o limite de 10 apps. Marcação: usuário U0CU2UTK42V. Credencial no n8n: "Slack · Vigia da Mensageria" (yaOOXZPn5K24eClH). O canal #mensageria-vigia criado no Slack da empresa ficou sem uso.

| Nível | Quando | Conteúdo |
|---|---|---|
| 🔴 Alerta | na hora | envio que não saiu, envio sem linha na planilha, número caiu, template virou Marketing, saldo Infobip < R$ 3 mil, cota do AC > 80% |
| 🟢 Resumo de envios | a cada 30 min, só se saiu algo | quantos envios, canais, pessoas, custo, quem enviou |
| 📊 Fechamento do dia | 21h | tudo por projeto, custo e pendências |

## 8.2 API (Infobip)

Decidido em 18/12/2026.

1. **Números por casa**, sem misturar: Prof. Marcio e Dra. Elaine (cerca de 2 cada na Infobip; o Patrimônio Brasil usa os da Elaine). Diamante (ALP e outros) tem configuração, API e conectores à parte. Inventário exato: área 6.
2. **Agendamento no n8n** (servidor), não no Mac: se o Mac cair, o envio sai.
3. **Nome do template:** `<tag do evento>_<fase>_u1` (u2, u3 nas variantes). Fase: aquecimento, cpl1, cpl2, cpl3, replay, recuperacao, carrinho… Sem tema nem nome da peça.
4. **Botão:** link direto para uma ação só. Botão de resposta ("Ver detalhes") só quando houver um fluxo depois.
5. **Janela de 24 h obrigatória:** quem falou com o número nas últimas 24 h recebe mensagem normal, não template.
6. **Falha técnica:** uma nova tentativa só para quem não recebeu, 30 min depois. Quem recebeu nunca recebe de novo.
7. **Saldo:** o vigia avisa no #mensageria-vigia quando a Infobip ficar abaixo de R$ 3 mil, com o pedido de recarga pronto (valor pela verba dos próximos eventos).
8. **SAIR:** quem pede para sair sai de **todas** as listas, de todos os projetos.
9. Desejo: um live chat para ver e responder as conversas da Infobip (hoje não há).

## 8.3 E-mail (ActiveCampaign)

Decidido em 18/12/2026.

1. Marcio e Elaine na mesma conta do AC, remetentes contato@ (Marcio) e apoio@ (Elaine); Diamante em conta própria.
2. Nome do remetente: "Prof. Marcio", "Dra. Elaine"; Diamante, o nome de cada especialista.
3. **Cota: 1 milhão de envios por ciclo, 500 mil para o Marcio e 500 mil para a Elaine**, dividida por projeto na planilha central (pode mudar). Vigiar sempre: alerta no #mensageria-vigia a 80% de cada casa.
4. Lista = tag do evento; tags padrão inscrito, comprador, presente, nao-presente, mql, sair; comprador sai das réguas de venda na hora.
5. Visual **variado por evento**, com identidade visual do evento e **botão bem chamativo**.
6. Teste de assunto em **10% da lista** (2 assuntos; o vencedor vai para o resto).
7. **Não enviar para a base toda:** usar as faixas de [[../entregabilidade-email]] — A quentes (30 dias) recebem tudo; B mornos (31–90) só os principais, 1 por dia; C esfriando (91–180) 1 a 2 por semana; D frios (+180) só a reativação; quem não responde à reativação sai. Bounce sai na hora. (O "90 dias" da proposta virou essas faixas.)
8. Automações fixas por evento pago (Hotmart → boas-vindas, acesso, pós-compra): dono é o Marcos Paulo.

## 8.4 Grupo (SendFlow): regras em vigor desde 18/12/2026

Sem número novo: tudo com a estrutura que existe hoje. Base: [[../estudo-sendflow]] (diagnóstico completo). A raiz do banimento é **excesso de ações por número**, não falta de número. Estas regras valem sobre a skill `criar-grupo-sendflow` e sobre `criar-grupos-sendflow.md` onde divergirem.

### Mapa dos números (leitura do SendFlow, 18/12 17h20)

| Casa | Número | Situação | Papel |
|---|---|---|---|
| Marcio | 6247 | conectado | **emissor** (envia a régua) |
| Marcio | 6536 | conectado, fora de quase todas as campanhas | **criador** (só cria grupo e configura; não envia régua) |
| Marcio | 5975 | desconectado, não banido | **reserva**: reconectar por QR depois de 24–48 h parado; 7 dias só como participante antes de voltar |
| Elaine | 0541 | conectado (emprestado ao HT34 até 20/12, foto do Marcio) | **emissor** da Elaine a partir de 21/12, com a foto dela de volta |
| Elaine | 6933 | conectado, sem suspensão (notas diziam banido em 16/12) | **criador/reserva** da Elaine, depois de confirmar no aparelho |
| — | 1832, 1410, 2536, 1223, 3994 | banidos | fora de toda campanha; quando voltarem, 7 dias só participante e entram como reserva; banido 2 vezes não volta a criar nem emitir |
| Reserva humana | 0511 (Elaine), 9362, 0186 | celulares da equipe, admins pelo convite | envio manual de emergência se o emissor cair na live |

Regra de ouro: **cada número tem um papel só**. O emissor nunca cria grupo nem entra em massa; o criador nunca envia régua. Número de uma casa não vai para campanha da outra (o empréstimo do 0541 termina em 20/12).

### Criação de campanha e grupo

1. **Criação automática sempre desligada.** Feito em 18/12 nas 6 campanhas onde estava ligada (HT34, Congresso THB, Aurum/Platina/Diamante, seminario-2026-12, webinário Segredos, Meteórico 2).
2. Campanha nasce com: um criador só (o da casa), admins da lista viva configurados **antes**, modo seguro, só admins falam e editam, sem comunidade, nome sem "#".
3. Tamanho: **450** para inscrito quente e comprador; **350** para público frio. Menos grupos = menos criações.
4. Grupo nasce **dias antes do evento**, com 1 participante (o criador), religando a criação só pelo tempo de nascer um grupo e desligando em seguida.
5. No máximo **2 criações por criador por dia, com 2 h entre elas**. **Nunca nas 48 h antes da live, nem durante.**
6. Folga planejada pela previsão: grupos = inscritos previstos ÷ limite + 1, todos criados antes.
7. Depois de qualquer alteração de campanha: conferir as ações da campanha e cancelar troca de link ou rebaixamento que ninguém pediu.
8. Cada número fica só nas campanhas do **evento ativo da própria casa**. Ao fim do evento, tirar os números e arquivar (uma campanha por vez, 60 s entre alterações).

### Durante o evento

9. Só o **emissor** e o **criador** entram nos grupos do evento, não todas as contas.
10. Entrada em grupos: no máximo **60 por número por dia**, em levas de 15 com 20 min entre levas.
11. Trocar o nome do grupo no máximo **2 vezes por dia**. Marcar todos no máximo **3 vezes por dia** (é hoje, começou, oferta/encerramento).
12. Envio sempre por **uma conta**, nunca "todas as contas"; antes, conferir que ela está conectada e sem suspensão.
13. No **primeiro** sinal de limite do WhatsApp no dia (429/428), o número para até o dia seguinte e as ações vão para o outro número da casa.
14. Nunca "retomar" ação agendada: cancelar e recriar.
15. "Está começando" e link da sala saem **também** pela API (Utilidade); o grupo é reforço, não ponto único de falha.
16. Todo link de grupo divulgado é link curto do Switchy (troca de destino em minutos se o grupo cair).

### Consultas à API

17. Consulta só quando a ação pede: no máximo 1 a cada 5 s, nunca em laço; o vigia é o único que consulta em rotina. Em bloqueio da chave, todos param e o aviso vai para o #mensageria-vigia.

### Número caiu no meio do evento (10 minutos)

18. Confirmar pelo alerta → cancelar as ações futuras do número caído → recriar no outro número da casa (teste no Contingência) → planilha (NÃO ENVIADO no caído, linha nova no substituto) → aviso no #mensageria-vigia. Sem número na casa: reserva humana envia pelo celular. O número caído fica 24–48 h parado, sem reconectar várias vezes.

### A fazer (com data)

- **21/12:** foto da Elaine de volta no 0541; tirar 0541 das campanhas do Marcio e 6247/6536 das da Elaine; tirar os banidos de todas as campanhas; trocar o criador do HT34 (1832 banido).
- **21/12:** confirmar o 6933 no aparelho; reconectar o 5975 por QR.
- **Antes de 15/01:** admins na campanha do Congresso THB (hoje zero), feito com os números que já estão nos 2 grupos.
- **Recesso:** travas do vigia para grupo (conta caída com agendado, campanha com criação ligada ou sem admin, casa com menos de 2 números, teto diário por número).

## Pendências (construir)

Detalhe em [[automacao/mensageria-2027/README]].

1. Ligar o vigia ao #mensageria-vigia e o alerta de saldo: **feito em 18/12** (`[mensageria 2027] Avisos no Slack`, ativo, posta alerta, resumo de 30 min e fechamento das 21h marcando o Marcos; lê `msg_alertas`). O alerta de saldo continua construído e desligado; quando ligar, cai no Slack sozinho.
2. Agendamento de API no n8n: **construído, desligado** (`[mensageria 2027] Agendador de API`).
3. Trava de lotes (1.000, para com mais de 20% de recusa) e de não repetir contato: **construído, desligado** (dentro do agendador).
4. Conferência da janela de 24 h: **preparada** (conta os números; falta alimentar `msg_janela24h` pelo roteador e o texto de sessão).
5. Nova tentativa única em 30 min: **construído, desligado** (`[mensageria 2027] Nova tentativa única`).
6. Lista de descadastro única: **tabela criada** (`msg_descadastro`); falta ligar o SAIR do roteador do 7946 depois do HT34.
7. Live chat da Infobip: a fazer.
8. Régua de volume por fase e verba por fase, levantada de 2026 (áreas 1 e 11).
9. Antes de ativar: teste com o 1203 e o Arthur.
9. Comando pelo Slack: escrever no #mensageria-vigia e o pedido chegar sozinho (Slack → n8n → sessão do Claude), respondendo no canal; mesmas regras de ordem e teste. Antes disso: escopo groups:history no app para leitura sob pedido ("lê o vigia").
10. E-mail: criar as 4 faixas como segmentos no AC, ligar o Postmaster Tools e o alerta de cota por casa (plano em mensageria/entregabilidade-email.md, em stand-by desde 15/12).
