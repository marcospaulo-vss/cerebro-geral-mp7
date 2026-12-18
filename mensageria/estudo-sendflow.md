---
tipo: estudo
atualizado: 2026-12-18
---

# Estudo aprofundado: SendFlow e grupos de WhatsApp

Feito a partir de 10 estudos independentes (termos, regras da Meta, API, histórico, criação, aquecimento, estado atual, alternativas, métricas, governança). Números de WhatsApp aparecem só pelo final; nenhum dado de lead.

Legenda: **[E]** evidência (documento oficial, log ou medição da casa); **[H]** hipótese (dedução pela ordem dos fatos, sem confirmação).

---

## 1. Resumo em 10 linhas

1. O grupo vale a pena: deu 59% dos cliques na live de 09/11 e vendeu 20,4% do grupo na Imersão HT, a custo marginal zero **[E]**. O problema não é o canal, é a operação.
2. Entre 06/11 e 16/12 foram cerca de 30 banimentos; só de 16 a 18/12 caíram 5 números **[E]**. Hoje restam 4 números sem suspensão na conta do Marcio/PB, e a Elaine depende só do 0541.
3. Causa 1: **criação de grupo**, sobretudo a automática do SendFlow (folga, "grupo cheio", salvar campanha), que cria em rajada e em cascata pelo próximo número **[E nos fatos, H na causa]**.
4. Causa 2: **o mesmo número faz tudo no mesmo dia** (cria, entra em ~25 grupos, troca link, envia a régua), concentrado nos dias de evento **[E]**.
5. Causa 3: **falta de controle**: número banido aparece "connected", ações falham caladas, uma só chave de API para todos (bloqueada 8 vezes), e nenhum estoque de números aquecidos **[E]**.
6. Pelo contrato, o SendFlow não garante nada: sem SLA, sem crédito por número banido, banimento é problema do cliente **[E, cláusulas 16, 22, 23]**.
7. Todo gerenciador de grupos grandes (SendFlow e concorrentes) usa conexão não oficial, que fere os Termos do WhatsApp. Não existe caminho oficial para grupo de 450 pessoas (a Groups API da Meta tem teto de 8 participantes) **[E]**.
8. Trocar de ferramenta não resolve: o risco está no número e no ritmo, não na marca **[E/H]**.
9. **Decisão recomendada:** manter o SendFlow em 2027 e mudar o jeito de operar: papéis fixos por número, criação automática desligada perto do evento, tetos diários, vigia automático no n8n, estoque de números aquecidos por casa e a régua crítica também pela API oficial (Infobip Utilidade, R$ 0,08).
10. Prazo duro: até o HT de 08/01 e o Congresso THB (15 a 17/01) é preciso repor números (pelo menos 2 da Elaine, 2 do Marcio e 1 de contingência) e ligar as travas do vigia.

---

## 2. Diagnóstico: por que caímos

### 2.1 Linha do tempo resumida **[E]**

| Período | O que houve | Números | Contexto |
|---|---|---|---|
| jul e 29/08 | conta saiu de grupos após `analyze-groups`; restrição do número do Marcio | 2 eventos | antes da escala |
| 06 a 11/11 (PB) | 3 contas "Disparos", 0541 (2x), 3994, 2536, 1410 caem | ~8 | régua do PB, troca de links, `group-create` com 6 pessoas no 2536 (banido 1 min depois) |
| 16 a 18/11 (HT33 + SV) | 2536, 9725, 1410, 5975, 1223, 3994, 0541, 2536 (conta nova), 6209 | ~10 | 7 números criaram 58 grupos SV em ~12 h; 6 caíram em 24 h. 1223 e 3994 com ~25 entradas em 3h30 + régua |
| 25 a 27/11 | 429 em todos; 6933 (recém-conectado) banido | 1 ban, várias quedas | entrada em 10 a 20 campanhas por número |
| 04 a 09/12 (Seminário + HT34) | 1410, 2536, 1832, 1223 em cascata; 1832, 3994 de novo | ~7 | campanha sem criador fixo: cada grupo suspenso gerava outro pelo próximo número |
| 10 a 12/12 | 6536 e 0541 desconectam | 0 ban | folga 2 adiantou o grupo #2 em 10 min |
| 16 a 18/12 (HT34 compradores) | 1832, 6933, 3994 (01h16); 1223 e 5975 (11h00); 1832 e 1410 (18/12) | 5 | criação automática ao marcar grupo cheio: 1223 banido 20 s depois; quedas simultâneas de madrugada perto de 01h20 |

Números rebanidos depois de reconectados: 2536 (4 a 5 vezes), 3994 (4, e é de contingência), 1223 (3 a 4), 0541, 1410 e 1832 (3 cada), 6933 (2). 6247 e 6536 nunca foram banidos, só tiveram 429 e desconexões **[E]**.

### 2.2 As três falhas, separadas

**Banimento** (a Meta derruba o número):
- Criar grupo é o gatilho mais repetido: 10/11, 17/11, 18/11, 04/12, 06/12, 08/12, 09/12, 10/12, 16/12 **[E]**. Nem 30 min entre criações bastou (1410, 17/11).
- "Connection Closed" (428) ou 429 antecedem o banimento em minutos ou horas. São o aviso de **restrição**, que pela FAQ oficial tira primeiro os dispositivos conectados e impede criar grupo e adicionar gente **[E na FAQ, H na ligação com nossos 428]**.
- Número novo cai rápido (6933 em 1 dia, 1832 em ~12 dias) **[E]**. Reconectar não limpa a reputação **[E]**.
- Quedas em grupo de números que não fizeram nada (0541 em 18/11; três números em 36 s às 01h21 de 18/12) sugerem punição em conjunto ou causa comum de infraestrutura **[H]**.

**Desconexão** (o número não foi banido, mas saiu do SendFlow):
- Conflito de sessão (401), Connection Failure, celular parado (a FAQ oficial desliga os dispositivos conectados após 14 dias sem uso do celular) **[E]**.
- O SendFlow tira da campanha o número que cai e **não devolve** quando ele reconecta. Por isso o 6536 está fora de 79 das 80 campanhas ativas **[E]**.

**Campanha ou grupo que falha** (erro de configuração ou da ferramenta):
- Grupo órfão: campanha sem admin configurado cria o grupo no WhatsApp, mas não importa e não devolve o GID (11/11) **[E]**. Hoje a congresso-thb-2026-12 está com zero admins e criação ligada.
- Propagação: salvar uma campanha ativa aplica a mudança aos grupos com uma conta qualquer (gera "forbidden", rebaixa admin, pode criar grupo, troca link sozinha) **[E]**.
- Duplicidade: `accountsFrom: release` duplica a mensagem; `join` com várias contas divide os grupos **[E]**.
- Resume de ação agendada disparou tudo na hora (09/11, 22 envios apagados) **[E]**.
- Grupo marcado "cheio" sem estar: 2 dias a 0% de entrada no seminário de setembro **[E]**.
- Ação agendada em conta banida falha calada (65 grupos no 3994 em 09/12) **[E]**.

---

## 3. O que o SendFlow garante, o que não garante e o que a Meta pune

### 3.1 Termos do SendFlow (v2.0 de 21/07/2026) **[E]**

| Tema | O que diz | Leitura |
|---|---|---|
| Disponibilidade | "não garante disponibilidade ininterrupta"; só "esforços razoáveis" (cl. 22) | sem SLA, sem crédito |
| Banimento | bloqueio ou banimento pelo WhatsApp "não é responsabilidade da Sendflow" (cl. 16) | número é item de consumo nosso |
| Responsabilidade | nunca responde por lucro cessante ou oportunidade perdida (cl. 23) | evento perdido é prejuízo nosso |
| Equipe | o cliente responde por tudo que seus usuários e scripts fazem (cl. 12) | um script ruim de qualquer pessoa é nosso |
| API | uso abusivo pode limitar, suspender ou revogar sem aviso (cl. 17); sem limites numéricos nos Termos | o swagger traz os limites (ver 5.4) |
| Suspensão da conta | imediata, sem aviso, em caso de violação (cl. 24) | spam pode derrubar a conta inteira |
| Uso aceitável | proíbe spam e exige contatos "legítimos e autorizados" (12.4, 13.2) | a prova de opt-in é nossa |
| LGPD | a casa é controladora dos leads; SendFlow é operadora; suboperadores e países não nomeados | pedir DPA |
| Renovação | automática; cancelamento só no ciclo seguinte; sem reembolso proporcional (cl. 7 e 8) | alerta 30 dias antes |
| Dados | ficam 90 dias após o fim; sem backup individual (cl. 8 e 9) | exportar todo mês |
| Mudança | usar depois da nova versão é aceitar (cl. 29) | guardar PDF com data |

Contradições entre site e Termos: garantia (14 dias no site, 7 nos Termos), suporte (até 20h nos Termos, até 22h no site; nossos eventos são às 19h30), conexão extra (só Black, ou todos os planos). Nenhum documento diz se a conexão é oficial; pelas ferramentas (`get-qrcode`, `whatsappSuspension`) é aparelho conectado por QR, ou seja, não oficial **[H forte]**. O próprio site recomenda **até 350 leads por grupo** para segurança máxima.

### 3.2 O que a Meta/WhatsApp pune **[E]**

- Termos do WhatsApp proíbem "bulk messaging, auto-messaging", "non-personal use" e acesso "por meios automatizados". A automação de grupo do SendFlow, por definição, está fora dos Termos. **O risco não chega a zero; dá para administrar a velocidade com que a Meta detecta.**
- Restrição (antes do banimento): sinais de spam, automação ou envio em massa, ou muita gente bloqueando ou denunciando. Efeito: não cria grupo, não adiciona membro, perde dispositivos conectados.
- Denúncia dentro do grupo pode banir. Pesa a proporção (fornecedores falam em problema acima de 2%; isso é **[H]**).
- Desde agosto de 2025, quem é adicionado por desconhecido vê um "Safety overview" e o grupo fica silenciado. Entrar por link é o caminho certo.
- Limites oficiais: grupo até 1.024 pessoas; a Meta não publica limite de criação ou entrada por dia. Nossos tetos são medidos na casa.

---

## 4. Estado atual (leitura de 18/12, 17h09) e risco para janeiro

Duas leituras feitas: `list-accounts` e `list-releases` na conta do Marcio/PB. Nada alterado.

### 4.1 Números por casa **[E]**

| Casa | Saudáveis | Recuperável | Banidos | Observação |
|---|---|---|---|---|
| Prof. Marcio | **2**: 6247, 6536 | 5975 (desconectado, não banido; reconectar por QR) | 1832, 2536, 1410 | 6536 reconectou, mas está fora de 79 das 80 campanhas |
| Dra. Elaine | **1**: 0541 | — | 1223 | 0541 está emprestado ao HT34 com a foto do Marcio desde 17/12; pela regra de 04/12, só ele pode falar nos grupos da Elaine |
| Contingência do Marcos | **0** | — | 3994 | 1203 não está no SendFlow |
| Diamante (ALP) | **não conferido** | — | — | outra conta e chave; em 13/11: 8317, 2229, 4141 conectados |
| Sem casa definida | 6933 aparece sem suspensão | — | — | as notas dizem banido em 16/12; confirmar no aparelho antes de usar |

### 4.2 Campanhas **[E]**

- 110 campanhas (80 ativas). Em 78 das 80 ativas, as únicas contas e criadoras são **6247 e 0541**. Toda a operação de grupos depende de 2 números.
- Criação automática ligada em 6 campanhas: webinario-segredos-2026-12, Meteórico 2, congresso-thb-2026-12, seminario-2026-12, ht-34 e Aurum/Platina/Diamante.
- ht-34: 4 contas banidas associadas e o 1832 (banido) ainda como criador.
- congresso-thb-2026-12: **zero admins configurados** e criação ligada (risco de grupo órfão).
- Aurum/Platina/Diamante: só o 0541, nenhum criador, criação ligada, limite 1.000.
- [antigos] Segredos: única campanha ativa em modo "normal" (não "safe").

### 4.3 Risco para janeiro

| Evento | Risco | Motivo |
|---|---|---|
| HT de 08/01 | **alto** | o padrão pede 9 ADMs por grupo; há 4 saudáveis, e 1 é da Elaine |
| Congresso THB 15 a 17/01 | **alto** | 2 grupos com 524 pessoas; campanha sem admin e com criação automática nos dois únicos números |
| Qualquer evento da Elaine | **crítico** | se o 0541 cair, a Elaine fica sem nenhum número permitido |
| Ritmo | **alto** | 5 quedas em 3 dias; no ritmo atual, os 4 números não chegam a 15/01 sem reposição **[H]** |

---

## 5. Regras de ouro

Cada regra é curta e verificável (dá para conferir no SendFlow, no vigia ou na planilha).

### 5.1 Números e aquecimento

1. Todo número tem **um papel fixo**, anotado na aba NUMEROS: **criador**, **emissor** (envia a régua), **admin de apoio** ou **reserva fria**. Nenhum número cria, entra em massa e envia no mesmo dia.
2. Cada casa tem no mínimo **2 emissores, 1 criador e 1 reserva fria**. Abaixo disso, alerta vermelho.
3. Número novo: **14 dias no celular sem QR Code**, com conversa real, foto, nome, descrição, verificação em duas etapas e app Business.
4. Do dia 15 ao 30: só participante, no máximo 20 entradas por dia na semana 1 e 40 na semana 2. **Nunca criador nem admin antes do dia 30.**
5. Criador: número com mais de 6 meses de uso, Business, que nunca entra em massa nem envia régua.
6. Reserva fria: aquecida, com foto da casa pronta, **fora de qualquer grupo de lead**, só como admin do grupo espelho.
7. Celular de cada número aberto pelo menos a cada 7 dias (o limite oficial é 14). Dono e aparelho anotados.
8. Número banido **2 vezes** não volta como admin ativo: vira reserva ou é trocado por chip novo.
9. Não trocar a foto de um número para outro especialista. Usar fotos diferentes do banco de fotos em cada número da mesma casa **[teste: H]**.
10. Cada número só nas campanhas da própria casa e do evento ativo, nunca em todas.

### 5.2 Criação de campanha e grupo

11. Toda campanha tem **um único criador** em `accountCreationIds`. Nunca vazio, nunca vários.
12. Admins configurados **antes** de ligar a criação, gerados da lista viva (`list-accounts`), nunca da tabela fixa.
13. **Criação automática desligada** (`disabledGroupSpawn: true`) por padrão, e obrigatoriamente nas 48 h antes da live, durante a live e em todo grupo de compradores.
14. Grupo de folga criado **com antecedência**, no máximo **2 criações por criador por dia, com 2 h ou mais entre elas**.
15. Grupo nasce com **1 participante** (o criador); o resto entra por link. Nunca `group-create` com várias pessoas.
16. Nunca salvar ou renomear campanha com criação ligada. Desligar, alterar e religar, com 60 s ou mais entre PUTs na mesma campanha.
17. Depois de qualquer mudança de campanha ou queda de número: `list-actions` e cancelar trocas de link e rebaixamentos que ninguém pediu.
18. "Só admins falam" no mesmo dia, por `update-group-setting-action` (o modo seguro adia para o dia seguinte).
19. Modo `safe` em toda campanha.
20. Tamanho: **350 em público frio ou com risco de fraude, 450 em inscrito quente ou comprador** (ver decisão 10.2).

### 5.3 Envio

21. Envio sempre com `accountsFrom: accounts`, **uma conta**, `to.type: groups` e GIDs. Nunca "todas as contas".
22. Antes de todo envio ou agendamento: a conta está `connected` **e** `whatsappSuspension.suspended` é false.
23. **Nunca `resume`** em ação com `scheduledTo` futuro: cancelar e recriar.
24. Cancelamento: ação-mãe **e** filhas, depois apagar mensagens, nessa ordem.
25. Nada de apagar mensagens em lote, `analyze-groups`, adição manual em rajada ou marcar todos.
26. Velocidade `slow` ou `custom` de 40 a 90 s. No primeiro 429 ou 428 do dia, o número para até o dia seguinte e as ações dele vão para outro.
27. Entrada em grupos (`join`): **60 por número por dia**, em levas de 15 com 20 min entre levas, uma ação por conta.
28. O "está começando" e o link da sala saem **também** pela API oficial (Infobip Utilidade). O grupo é reforço, não ponto único de falha.

### 5.4 Consultas à API

29. Uma fila única de chamadas, no máximo **1 a cada 5 s**, com `/rate-limit/status` antes (não consome limite).
30. Nunca consultar em laço. `message-metrics` por ação: 1 vez a cada 60 s, 120 por hora por conta.
31. Preferir sendhook e webhook a consulta.
32. Em bloqueio: parar **todas** as chamadas, de todos, e avisar no Slack com o horário de volta.

Divergência: o swagger diz que o bloqueio dura 15 min, dobra e tem **teto de 1 h**, e que tentar de novo não estende o prazo. A casa viveu **bloqueios de 24 h** (28/10, 16/11, 25/11) e bloqueio renovado por chamada feita durante ele. **Escolha: operar como se o bloqueio fosse de 24 h e renovável**, porque é o que aconteceu conosco; perguntar ao SendFlow por escrito qual regra vale hoje.

### 5.5 Contingência

33. Todo evento tem um **grupo espelho**, criado na véspera por um número diferente do criador, fechado, com 2 admins de casas diferentes e o link guardado no Switchy.
34. Todo link de grupo divulgado é **link curto do Switchy**, para trocar o destino em minutos.
35. Todo evento tem **operador de turno** nomeado com poder de cancelar.
36. Número caído no evento: roteiro de 10 minutos (seção 6.3).

---

## 6. Processo único de criação de campanha e grupo

### 6.1 Conflitos entre documentos e a escolha

| Tema | Divergência | Escolha e por quê |
|---|---|---|
| Tamanho | 450 (skill), 150 a 200 (gp), 250 (PB), 750 (SEM SET26), 350 (SendFlow) | 350 frio, 450 quente. O fornecedor recomenda 350; 150 a 200 multiplica criações, que são o gatilho nº 1 |
| Folga | `margin` 1, 2 ou "2 de folga" (= 3) | `margin` = em uso + folga. **Criação automática desligada**; folga criada à mão pela campanha, antes, no ritmo da regra 14. A folga automática é o que gerou as rajadas de 06/12, 10/12 e 16/12 |
| Quem cria | `group-create` à mão (skill §4) ou só a campanha | **Só a campanha**, com spawn ligado por poucos minutos para nascer um grupo e desligado em seguida. Garante importação e GID; `group-create` com pessoas coincidiu com banimento |
| Criador | "9725" (banido), "a definir", 7 criadores em 110 campanhas | Um criador por casa, dedicado (regra 5 e 11) |
| Admins | lista fixa de 9 (com banidos e contingência) | lista viva, mínimo 3 admins nossos reais por grupo |
| Quem opera | Arthur: "agente de IA não cria grupo"; skill: Claude cria pela API | **Decisão do Marcos com o Arthur** (10.4). Até lá, vale a regra mais restritiva (a do Arthur) |
| Moderação | "gente responde" (gp) ou `onlyAdminsSpeak` (skill) | `onlyAdminsSpeak` nos grupos de lançamento; moderação humana só em grupo de comprador |
| Antifraude | só no gp | entra no processo (fase 1) |

### 6.2 Passo a passo

**Fase 0, pré-checagem (só leitura)**
1. Uma leitura de `list-accounts`: criador `connected` e sem suspensão.
2. Nas últimas 24 h, o criador não teve 428, 429, criação de grupo nem envio.
3. Reserva de criador definida por escrito.

**Fase 1, campanha com a criação desligada**
4. `create-release` com `disabledGroupSpawn: true`.
5. Um único `update-release`: nome `[<tag>] <Evento> · <função>`, `locked`, `onlyAdminsSpeak`, `countStart 1`, sem comunidade, modo `safe`, limite (350 ou 450), `group.name` sem "#".
6. `group.admins` só com números saudáveis da lista viva; `accountIds` só da casa (nunca 5005 nem contingência); um único criador em `accountCreationIds`.
7. Antifraude: blacklist ligada e conta espiã, antes do primeiro convite.

**Fase 2, conferência**
8. `get-release` lido campo a campo: admins, criador, limite, modo, spawn.

**Fase 3, nascer o #1**
9. Ligar a criação com `margin: 1`, esperar o #1 nascer e **desligar de novo**.
10. `list-actions`: importação com sucesso e GID presente.
11. Testar o link no navegador (curl sem User-Agent engana).
12. Cancelar qualquer `updateGroupInviteCode` que ninguém pediu.

**Fase 4, ajustes no #1 (no mesmo dia)**
13. `update-group-setting-action` com `announcement`, pela conta admin.
14. Nome, foto e descrição por ação de grupo, uma conta só.
15. Admins humanos entram pelo link e são promovidos depois.
16. Conferir admins reais com `check-account-release-compatibility`.

**Fase 5, folga**
17. Grupo #2 (e seguintes) criados pela mesma rotina das fases 3 e 4, com 2 h ou mais entre criações, no máximo 2 por dia, e **nunca nas 48 h antes da live**.
18. Planejar a folga pelo total esperado: número de grupos = inscritos previstos ÷ limite, mais 1.

**Fase 6, registro**
19. Aba GRUPO e NOTAS, `notas.md` do projeto, link curto no Switchy e grupo espelho criado.

**Fase 7, fim do evento**
20. `disabledGroupSpawn: true`, tirar números de outras casas, arquivar a campanha quando os grupos virarem "antigos".

### 6.3 Roteiro: número caiu no meio do evento (meta de 10 min)

1. **0 a 2 min:** confirmar pelo alerta do vigia; uma única leitura de `list-accounts`.
2. **2 a 5 min:** cancelar as ações futuras da conta caída em todas as campanhas (mensagens e trocas de nome). Nunca pausar e retomar.
3. **5 a 8 min:** recriar as ações no emissor 2 da mesma casa, uma conta, GIDs onde ele é admin real; testar num grupo antes.
4. **8 a 10 min:** planilha (NÃO ENVIADO no número caído, linha nova no substituto) e aviso no #mensageria-vigia.
5. Casa sem emissor: ativar a reserva fria (entra pelo link, é promovida por um admin vivo, depois envia).
6. Depois: número caído 24 a 48 h parado, sem reconectar várias vezes. Registro em `licoes-e-incidentes.md`.

Roteiros de chave bloqueada, grupo derrubado ou "cheio falso" e disparo errado: estão no estudo de governança e devem ir para o repositório da empresa como os três processos de contingência atrasados desde 16/10.

---

## 7. Travas automáticas e alertas (vigia do n8n e #mensageria-vigia)

Em ordem de prioridade. As 4 primeiras antes de 08/01.

| # | Trava | Como | Alerta |
|---|---|---|---|
| 1 | Saúde das contas | 1 leitura de `/accounts` a cada 10 a 15 min, com `/rate-limit/status` antes | vermelho se `suspended: true`, `lastDisconnectReason` novo ou `reachoutTimelock`; listar as ações agendadas da conta |
| 2 | Ação agendada em conta caída | cruzar `list-actions scheduled=true` com as contas suspensas | vermelho na hora; cancelar automático após 5 min sem resposta humana |
| 3 | Casa com poucos números | contar saudáveis por casa | vermelho se uma casa tiver menos de 2 emissores |
| 4 | Campanha perigosa | ler campanhas a cada hora (respeitando 5 min entre `GET /releases`) | amarelo: criação ligada, criador banido ou vazio, zero admins, conta banida associada, modo "normal" |
| 5 | Disjuntor de cascata | se um número de uma campanha for banido | desligar a criação automática daquela campanha e cancelar trocas de link automáticas |
| 6 | Orçamento da chave | contador central de chamadas | amarelo ao chegar a 70% do teto; vermelho em `isBlocked` ou `violationCount > 0`, com corte geral |
| 7 | Ritmo por número | somar entradas e criações do dia por número | amarelo perto do teto (60 entradas, 2 criações); vermelho no primeiro 429/428 |
| 8 | Reconexão | número que voltou a `connected` sem suspensão | aviso para recolocar nas campanhas da casa (com 20 s entre alterações) |
| 9 | Porta fechada | sendhook de entradas | amarelo se um grupo ativo ficar 30 min sem entrada em horário de convite, ou estiver "cheio" abaixo do limite |
| 10 | Envio sem linha | ação do SendFlow sem `ID NA FERRAMENTA` na planilha | amarelo com o autor |
| 11 | Quedas simultâneas | 2 ou mais números caindo no mesmo minuto | vermelho com o horário, para investigar a causa comum (madrugadas de 16 e 18/12 perto de 01h20) |

Regra do vigia: ele é o único que consulta o SendFlow em rotina. Pessoas e scripts consultam só o necessário para a ação do momento.

---

## 8. Alternativas e diversificação (o que testar em 2027)

Conclusão **[E]**: não existe ferramenta segura para grupo grande. Grupzap, Grupos Inteligentes, Simplí, Z-API, Whapi, Evolution e WPPConnect usam a mesma conexão não oficial. Diversificar **números e canais**, não trocar de ferramenta.

| Opção | Custo | Risco | Recomendação |
|---|---|---|---|
| SendFlow (atual) | Lite R$ 1.500, Standard R$ 3.000, Black R$ 5.000 por 6 meses (plano atual não conferido) | alto (não oficial) | **manter** como principal; negociar aditivo (seção 9) |
| Régua crítica pela Infobip Utilidade | R$ 0,08 por entregue | baixo | **fazer já**: "está começando" e link da sala também em 1:1 |
| Canal do WhatsApp por marca (HT, Seminário/Elaine, ALP) | zero | baixo (oficial, não queima número) | **testar em janeiro**; link na página de obrigado; não mede quem viu |
| Contingência fria fora do SendFlow (Grupzap Starter ou instância Evolution) | R$ 97/mês ou servidor | alto, mas isolado | **testar no 1º trimestre** com 1 a 2 números admin nos grupos principais; só ativar se a conta ou a chave do SendFlow cair. Evolution como leitor tem veto anterior do Bruno: retomar a decisão |
| Groups API oficial da Meta | por mensagem; exige conta oficial (selo) | baixo | **não** para lançamento (8 pessoas); avaliar para mentoria e Diamante |
| Meta Verified em 1 número | assinatura mensal | baixo | teste de 60 dias contra 1 número de controle; hoje é anedota |
| Comunidades | zero | alto (mesma automação) | não adotar (padrão atual "sem comunidade") |
| Estoque de chips | chip + aparelho por número | — | orçar a queima: ~30 banimentos em 6 semanas de evento |

---

## 9. Plano de ação

### 9.1 Agora até 20/12 (antes do recesso)

| Ação | Dono |
|---|---|
| Desligar a criação automática nas 6 campanhas (com 60 s entre alterações) | Marcos (ou Claude com ordem dele) |
| Tirar 1832, 1223, 1410 e 2536 da ht-34 e do Método Perfeito Informes; tirar o 1832 de criador | Marcos |
| Configurar admins na congresso-thb-2026-12; passar [antigos] Segredos para `safe` | Marcos |
| Reconectar o 5975 por QR (no aparelho) | dono do aparelho do 5975 |
| Confirmar no aparelho se o 6933 está vivo e de qual casa é | Marcos |
| Voltar a foto do 0541 para a Elaine após o HT34 e tirá-lo das campanhas do Marcio | Marcos |
| Comprar chips novos: 2 Elaine, 2 Marcio, 1 contingência, 1 criador por casa. Começar a quarentena de 14 dias **já**, para ficarem prontos por volta de 06/01 | Marcos (compra), Arthur (aprovação) |

### 9.2 Recesso (21/12 a 06/01)

| Ação | Dono |
|---|---|
| Celulares dos números em quarentena abertos e com conversa real a cada 2 ou 3 dias | quem guarda cada aparelho |
| Ligar no vigia as travas 1, 2, 3 e 4 (seção 7) | Marcos (n8n) |
| Criar a aba NUMEROS (dono, casa, papel, idade, aparelho, status, histórico de quedas) e preencher | Marcos |
| Pedido por escrito ao SendFlow: conexão oficial ou não, o que faz o modo `safe`, regra atual do bloqueio da chave, troca automática de link, criação em cadeia de 06/12 e 16/12, quedas de 01h20, IP por conta, mais de uma chave por conta, DPA e suboperadores | Marcos |
| Baixar e versionar Termos e Política em PDF | Marcos |
| Conferir plano, vencimento e logins do painel | Marcos |
| Resolver os conflitos de documento (seção 6.1) na skill `criar-grupo-sendflow`, em `criar-grupos-sendflow.md` e no gp-operacoes (já previsto para 28 a 30/12 em `estruturacao-2027.md`) | Marcos |
| Escrever os 3 processos de contingência no repositório da empresa | Marcos, revisão do Arthur |
| Conferir a conta do ALP/Diamante (uma leitura de contas) | Marcos |

### 9.3 Antes do HT de 08/01

| Ação | Dono |
|---|---|
| Campanha do HT pelo processo da seção 6, criador dedicado, grupos de folga criados até 05/01 | Marcos |
| Associar o 6536 de novo às campanhas do Marcio, como emissor (20 s entre alterações) | Marcos |
| Grupo espelho do HT e do Congresso THB, links no Switchy | Marcos |
| Régua crítica do HT também na Infobip Utilidade | Marcos |
| Operador de turno do HT nomeado | Marcos com Arthur |
| Canal do WhatsApp do HT criado e divulgado na página de obrigado | Marcos |
| Ligar travas 5 a 7 do vigia | Marcos |

---

## 10. Decisões que dependem do Marcos

1. **Manter o SendFlow em 2027?** Recomendo **sim**, com aditivo por escrito no Black (SLA até 22h em dia de evento, preço fixo de número extra, garantia, limites de API).
2. **Tamanho do grupo:** 350 em público frio e 450 em quente? Recomendo **sim** (o fornecedor recomenda 350; menor que isso multiplica criações).
3. **Criação automática desligada por padrão**, folga criada antes e nunca nas 48 h antes da live? Recomendo **sim**: foi a causa das três cascatas.
4. **Quem cria e configura grupo:** equipe no painel (regra do Arthur) ou Claude pela API? Recomendo decidir com o Arthur esta semana; até lá, vale a regra do Arthur.
5. **Orçamento de números:** comprar agora 7 chips com aparelho (2 Elaine, 2 Marcio, 1 contingência, 2 criadores) e prever a queima no orçamento de 2027? Recomendo **sim**.
6. **Regra "grupos da Elaine só 1223/0541":** com o 1223 banido, aceitar números novos com a foto dela? Recomendo **sim**, senão a Elaine fica com um número só.
7. **Separar chaves de API** (n8n, scripts do Marcos, Arthur/JP) e ligar firewall de IP, se o plano permitir? Recomendo **sim**.
8. **Régua crítica duplicada na Infobip Utilidade** (custo ~R$ 0,08 por entregue)? Recomendo **sim** para o "está começando" e o link da sala.
9. **Testar Canal do WhatsApp por marca e uma contingência fria** (Grupzap R$ 97/mês ou Evolution)? Recomendo Canal **sim** em janeiro; contingência fria no 1º trimestre, depois de revisar o veto do Bruno à Evolution.
10. **Teto de entrada:** 60 por número por dia (abaixo dos 90 a 100 medidos)? Recomendo **sim**: os 90 a 100 foram medidos em números maduros e coincidem com o período de quedas.

---

## 11. Fontes

**Externas**
- Termos de Uso do SendFlow v2.0 (21/07/2026): https://sendflow.pro/termo-de-uso
- Política de Privacidade do SendFlow (25/06/2026): https://sendflow.pro/politica-de-privacidade
- Planos: https://sendflow.com.br/#planos e https://lp.sendflow.com.br/
- Swagger da API do SendFlow: https://sendflow.pro/sendapi/swagger.json
- Termos do WhatsApp: https://www.whatsapp.com/legal/terms-of-service
- FAQ contas restritas: https://faq.whatsapp.com/717472490411581
- FAQ apps não oficiais: https://faq.whatsapp.com/1217634902127718
- FAQ dispositivos conectados: https://faq.whatsapp.com/647349420360876
- Regras de grupos e denúncia: https://www.whatsapp.com/communities/learning/enforcingrules
- Groups API da Meta: https://developers.facebook.com/documentation/business-messaging/whatsapp/groups/
- Anúncio de agosto de 2025 (Safety overview): https://about.fb.com/news/2025/08/new-whatsapp-tools-tips-beat-messaging-scams/
- Teto de mensagens sem resposta (out/2025): https://techcrunch.com/2025/10/17/whatsapp-will-curb-the-number-of-messages-people-and-businesses-can-send-without-a-response
- Canais (jun/2025): https://about.fb.com/news/2025/06/helping-you-find-more-channels-businesses-on-whatsapp/
- Práticas de mercado (fornecedores, não oficiais): https://whapi.cloud/blog/pt/how-to-avoid-whatsapp-ban-2026 e https://developer.z-api.io/en/tips/blockednumbernew.md
- Comparativo de ferramentas (escrito por concorrente): https://www.simpli.ia.br/conteudo/simpli-vs-unnichat-vs-sendflow-comparativo
- Grupzap: https://www.grupzap.com/

**Da casa**
- `mensageria/sendflow-contas-e-admins.md`, `mensageria/numeros-nos-grupos-sendflow.md`, `mensageria/criar-grupos-sendflow.md`, `mensageria/licoes-e-incidentes.md`, `mensageria/dossie-whatsapp-meta-unnichat.md`, `mensageria/estruturacao-2027.md`, `mensageria/areas/08-execucao.md`
- `.claude/skills/criar-grupo-sendflow/SKILL.md`
- `notas.md` de `projetos/grupo-participa/elaine/pb-2026-11`, `elaine/sem-07-2026-12`, `prof-marcio/holding-total-2026-11`, `prof-marcio/holding-total-2026-12`, `prof-marcio/webinario-segredos-2026-12`, `prof-marcio/live-0911-2026-11/fechamento.md`
- gp-operacoes: `departamentos/marketing/areas/mensageria/playbook.md`, `ferramentas/sendflow.md`, debriefings de 2026 (seminários, ATM, Imersão HT, Acelera, CNHF, ETHB)
- Memórias: `sendflow-banimentos`, `sendflow-entrada-grupos-ritmo`, `sendflow-envio-seguro`, `sendflow-conferir-conta-antes`, `sendflow-nao-consultar-em-laco`, `sendflow-acesso`, `sendflow-alp-acesso`, `criar-grupo-padrao`, `grupos-elaine-so-1223-0541`, `foto-0541-trocar-depois`
- Cursos: `cursos/formacao-promova-web/notas/08-whatsapp-evolution-parte-1.md` (opinião de comunidade, 2024)
- Leitura ao vivo do SendFlow em 18/12/2026, 17h09 (`list-accounts` e `list-releases`, sem alteração)

**Lacunas que seguem abertas:** protocolo técnico do SendFlow e o que faz o modo `safe`; regra atual do bloqueio da chave; plano e vencimento; estado da conta do ALP; situação real do 6933; admin real em cada grupo; causa das quedas de 01h20; idade e origem de cada chip; evasão e venda atribuída ao grupo no PB, HT34 e Seminário de dezembro.
