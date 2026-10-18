---
tipo: referencia
dominio: mensageria
dono: Marcos Paulo
status: ativo
atualizado: 2026-10-17
---

# Dossiê WhatsApp: API oficial da Meta, preços, regras, API não oficial e Unnichat (atualizado em 17/10/2026)

Para captação de leads de seminários, lives e lançamentos de um escritório de advocacia, o caminho seguro e sustentável é a API oficial (Cloud API) operada pela Unnichat, que se apresenta como Meta Business Partner e só trabalha com conexão oficial. Há três fatos de outubro de 2026 que você precisa considerar. Primeiro, cada template de marketing entregue no Brasil custa R$ 0,3217 (US$ 0,0625). Segundo, desde 1º/10/2026 a Meta também cobra as mensagens de serviço e os templates de utilidade enviados dentro da janela de 24h. Terceiro, o limite de envio e a qualidade são medidos no nível do portfólio de negócios, ou seja, uma campanha ruim afeta todos os números do portfólio.

## TL;DR

- **Use só a API oficial.** Desde 2019 os termos do WhatsApp proíbem envio em massa e automação por clientes não autorizados, e o WhatsApp já processou empresas brasileiras de disparo. A Unnichat opera apenas na API oficial, cobra a assinatura em reais (R$ 3.000 por semestre ou 6x de R$ 597, até 50 mil contatos) e não cobra taxa por disparo. As tarifas da Meta são pagas à parte.
- **Custo no Brasil (tabela da Meta, vigente desde 1º/07/2026, sem mudança para o Brasil em 1º/10/2026).** Marketing custa R$ 0,3217 e utilidade/autenticação custam R$ 0,0350 por mensagem entregue. Um disparo de 10.000 mensagens de marketing sai por cerca de R$ 3.217. Os mesmos 10.000 como utilidade custam cerca de R$ 350. As conversas que entram por anúncio Click-to-WhatsApp ficam gratuitas por 72h.
- **Para não queimar o número:** tenha opt-in explícito que mencione o nome do escritório, segmente a base, use utilidade apenas para confirmações e lembretes neutros de inscrições já feitas, monitore a qualidade e o erro 131049 (limite de marketing por usuário) e suba o volume aos poucos, respeitando o limite do portfólio (250, 2.000, 10.000, 100.000 e ilimitado).

## 1. Meta: API oficial (WhatsApp Business Platform / Cloud API)

### 1.1 O que é e qual versão existe hoje
- **Cloud API** é a API hospedada pela Meta e, hoje, a única implementação disponível. A **On-Premises API** deixou de aceitar novos cadastros em 1º/07/2024 e foi desligada em 23/10/2025. Essa data vem de fontes secundárias (BSPs como Qiscus e Turn.io), mas a própria documentação da Meta marca a On-Premises como "sunsetting" e orienta a migração para a Cloud API.
- **WhatsApp Business App vs API.** O app é gratuito, feito para operação manual e com listas de transmissão limitadas. A API serve para automação, integrações, templates e escala, e cobra por mensagem.
- **Coexistência.** É possível usar o mesmo número no WhatsApp Business App e na Cloud API ao mesmo tempo, com o histórico sincronizado. A documentação oficial de throughput fixa em **20 mensagens por segundo** os números em coexistência. Fontes secundárias (respond.io) apontam que chamadas, grupos, listas de transmissão e mensagens temporárias do app não funcionam do lado da API.
- **Meta Business Agent Platform.** Foi lançada em 1º/07/2026: é o agente de IA da própria Meta, cobrado por token desde 1º/08/2026.

### 1.2 Como acessar
- **Estrutura.** Portfólio de negócios (Meta Business Suite) → conta WhatsApp (WABA, que guarda números e presença) → conta de mensagens (templates e faturamento) → app. A documentação de 2026 passou a separar "WhatsApp account" de "Messaging account".
- **Verificação do negócio.** É o atalho mais rápido para subir de 250 para 2.000 no limite de envio, e também eleva o teto de números registrados de 2 para 20.
- **Templates por conta.** Portfólio não verificado: até 250 templates por conta de mensagens. Portfólio verificado e com display name aprovado: até 6.000.
- **BSP/Tech Provider.** Plataformas como a Unnichat conectam o número via cadastro incorporado (embedded signup). O parceiro também pode fazer a verificação do negócio por você, o que conta como caminho de escala.
- **Número.** Depois de registrado na Cloud API, o número não pode mais ser usado no WhatsApp comum (Messenger). Só administradores do portfólio podem excluir um número, e não é possível excluir números que enviaram mensagens pagas nos últimos 30 dias.

### 1.3 Templates (modelos de mensagem)
- **Categorias:** Marketing, Utilidade e Autenticação. "Serviço" não é categoria de template: é a resposta livre (sem template) dentro da janela de 24h.
- **Marketing** cobre conscientização, vendas, retargeting, promoção de app e relacionamento. A Meta também classifica como marketing os templates **mistos** (utilidade com promoção) e os de **conteúdo vago** (por exemplo, só "{{1}}" ou "Parabéns!").
- **Utilidade** precisa cumprir dois critérios ao mesmo tempo: (1) não ter nenhum conteúdo promocional ou persuasivo e (2) ser específica do usuário ou pedida por ele (pedido, conta, serviço, transação) **ou** essencial/crítica. Pesquisas de satisfação genéricas não são aprovadas como utilidade.
- **Autenticação** exige template da biblioteca da Meta com botão de OTP (copiar código ou one-tap). Não aceita URL, mídia ou emoji, e os parâmetros têm no máximo 15 caracteres.
- **Recategorização.** Desde 9/04/2025, um template enviado como Utilidade que a Meta entenda ser Marketing é **aprovado já como Marketing**, sem rejeição. Desde 1º/07/2024 existe também uma revisão recorrente dos templates aprovados, com aviso de 1 dia antes da troca de utilidade para marketing. Para empresas que receberam advertência por abuso, a troca é **instantânea** desde 16/04/2025. Em caso de abuso persistente, todos os templates de utilidade da conta podem virar marketing e a criação de novos templates de utilidade fica bloqueada. Você pode pedir revisão em até 60 dias.
- **Responsabilidade.** A Meta avisa que, ao usar um template, a empresa aceita a cobrança da categoria vigente naquele momento.
- **Recursos de template:** variáveis, cabeçalho de mídia, botões, carrossel e Flows. **Não detalhei** os limites de caracteres por componente porque não consultei a página oficial específica sobre isso.

### 1.4 Janela de 24h, entry points gratuitos e quem inicia a conversa
- **Janela de atendimento (CSW).** Cada mensagem do usuário abre ou renova uma janela de 24h. Dentro dela, a empresa pode enviar mensagens livres (texto, mídia, interativas). Fora dela, só template.
- **Free Entry Point (FEP).** Se o usuário chega por um **anúncio Click-to-WhatsApp** ou pelo **botão de CTA de uma Página do Facebook**, usando o app Android ou iOS (desktop e web não contam), e a empresa responde dentro de 24h, abre-se uma janela de **72h** em que **todas** as mensagens são gratuitas, inclusive templates. A Meta confirmou que essa regra continua valendo depois de outubro de 2026, mas mensagens do Meta Business Agent continuam pagando tokens.

### 1.5 Limites de mensagens e throughput
- **Definição.** O limite é o número de usuários **únicos** que você pode alcançar **fora** da janela de atendimento em 24h móveis. Desde 7/10/2025 ele vale para o **portfólio de negócios** e é compartilhado por todos os números. Um número sozinho pode consumir o limite inteiro.
- **Níveis:** 250 (portfólio novo), 2.000, 10.000, 100.000 e ilimitado.
- **Como chegar a 2.000** (basta um dos caminhos): verificar o negócio; pedir que o parceiro verifique; ou entregar 2.000 mensagens fora da janela, para usuários únicos, em 30 dias, usando templates de alta qualidade.
- **Escala automática.** A partir de 2.000, o limite sobe um nível em até 6h se a qualidade estiver alta e se você tiver usado pelo menos metade do limite nos últimos 7 dias.
- **Consulta.** No WhatsApp Manager (Ferramentas da conta > Limites de mensagens) ou via API, no campo `whatsapp_business_manager_messaging_limit`. O campo `messaging_limit_tier` foi descontinuado.
- **Throughput.** O padrão é 80 mensagens por segundo por número, com upgrade automático para até 1.000 mps. Para isso, o portfólio precisa estar no nível ilimitado, o número precisa ter alcançado 100 mil ou mais usuários únicos em 24h e a qualidade deve ser média ou alta. Números em coexistência ficam em 20 mps. Mandar muitas mensagens para o mesmo usuário gera erro de *pair rate limit*.

### 1.6 Qualidade, limite por usuário e erros comuns
- **Quality rating** (verde, amarelo ou vermelho): é guiado por bloqueios, denúncias e engajamento. Segundo a política da Meta, os sistemas reduzem a taxa de envio de empresas que mantêm qualidade baixa por um período prolongado.
- **Limite de marketing por usuário ("healthy ecosystem").** A Meta limita quantos templates de marketing cada pessoa recebe, somando todas as empresas. A regra é dinâmica e leva em conta o engajamento do usuário. A Meta **não publica um número fixo**, e o "~2 por dia" que circula em blogs não tem confirmação oficial. Se o usuário responde, abre-se uma janela de 24h, e os templates de marketing enviados dentro dela não contam para o limite.
- **Erros mais comuns.** Segundo a página oficial "WhatsApp error codes" da Meta for Developers, 131026 é "Unable to deliver message", 131056 é "Too many messages sent from the sender phone number to the same recipient", 130429 é "Cloud API message throughput has been reached", 130472 é mensagem "not sent as part of an experiment" e 368 é conta "restricted or disabled for violating a platform policy". Os significados de 131047, 131050, 132001 e 131042 vêm de fontes secundárias:

| Código | Significado | O que fazer |
|---|---|---|
| 131049 | "This message was not delivered to maintain healthy ecosystem engagement" (limite de marketing por usuário) | A Meta orienta "wait at least 24 hours before resending the template message"; não reenviar em loop, reduzir a frequência |
| 131047 | Janela de 24h fechada | Enviar um template |
| 131026 | Mensagem não entregável (número sem WhatsApp, versão antiga etc.) | Limpar a base |
| 131050 | O usuário parou de receber marketing da empresa | Respeitar o opt-out |
| 131056 | Pair rate limit (muitas mensagens para o mesmo usuário) | Espaçar os envios |
| 130429 | Limite de throughput atingido | Reduzir a taxa |
| 130472 | Usuário faz parte de um experimento da Meta | Não há ação |
| 132001 | Template inexistente ou não aprovado | Revisar o template |
| 131042 / 368 | Problema de pagamento / violação de política | Regularizar o pagamento ou abrir revisão |

### 1.7 Marketing Messages API (antiga MM Lite)
- É a API dedicada a marketing. Desde 1º/07/2025 aplica as mesmas tarifas de marketing da Cloud API. Em 2026 ganhou o recurso **"max price" (beta)**, que permite definir um preço máximo por entrega (por mil entregas), com multiplicadores opcionais por país.
- **Não verifiquei** em fonte oficial a lista atual de otimizações e métricas de clique. Fontes secundárias citam otimização de entrega e métricas de leitura e clique.

### 1.8 Opt-in
- A Business Messaging Policy diz que você só pode contatar alguém se: (a) a pessoa forneceu o número ou o nome de usuário; e (b) você recebeu opt-in confirmando que ela quer receber mensagens ou ligações **da sua empresa**. A empresa é a única responsável pelo método de opt-in e por cumprir a lei local.
- Desde a atualização de novembro de 2024, o opt-in **não precisa ser específico para o WhatsApp**. Ele pode ser genérico, desde que deixe claro que a pessoa está aceitando receber comunicações e cite o nome da empresa.
- Você deve respeitar qualquer pedido de opt-out ou bloqueio, feito no WhatsApp ou fora dele, e remover a pessoa da lista.
- A Meta recomenda colher opt-ins separados por categoria (avisos vs. ofertas) e um opt-in à parte para ligações.

### 1.9 Outros recursos
- **Webhooks.** Informam status, preço por mensagem (`pricing.category`, `billable`), mudanças de categoria de template (`template_category_update`), mudança de faixa de volume (`VOLUME_BASED_PRICING_TIER_UPDATE`, desde 1º/10/2025) e alertas de conta.
- **WhatsApp Flows.** Formulários e telas dentro do chat. A Unnichat os usa como "páginas de captura" no WhatsApp.
- **Calling API.** Exige limite de pelo menos 2.000. Desde 19/12/2025 permite até 100 chamadas iniciadas pela empresa por usuário por dia. A cobrança é própria e o pedido de permissão para ligar é cobrado como mensagem.
- **Catálogos e pagamentos:** existem, mas não se aplicam diretamente ao seu caso. **Grupos via API:** não encontrei confirmação oficial de gestão de grupos para o seu uso. Ferramentas de grupo do mercado brasileiro funcionam por API não oficial.
- **Política de IA (2026).** A partir de **15/01/2026**, os Business Solution Terms proíbem que "AI Providers" (LLMs, assistentes de IA de uso geral) usem a plataforma quando a IA é a **funcionalidade principal**. Contas novas criadas a partir de 15/10/2025 já estavam sujeitas à regra. Bots de IA para tarefas do próprio negócio (atendimento, triagem, agendamento) continuam permitidos. Na prática, o agente de IA do escritório deve se limitar aos serviços e eventos do escritório e não funcionar como um "ChatGPT jurídico" aberto. Existe ainda uma política de preços específica para AI Providers, em vigor desde 16/02/2026 e atualizada em 12/05/2026, cujo detalhe não verifiquei.

## 2. Meta: custos e preços

### 2.1 Modelo atual
- Desde **1º/07/2025** a Meta cobra **por mensagem de template entregue**, conforme a categoria e o código do país do destinatário. O modelo por conversa foi descontinuado.
- **Desde 1º/10/2026** passaram a ser cobradas também (1) as **mensagens de serviço** (respostas livres dentro da janela), pelo mesmo valor de utilidade e autenticação no mercado e **sem desconto por volume**, e (2) os **templates de utilidade enviados dentro da janela**, que eram gratuitos desde julho de 2025.
- **Cota gratuita de serviço.** Vários BSPs (respond.io, Saysimple, Letsbot, que diz ter consultado a página da Meta em 23/09/2026) informam **1.000 mensagens de serviço grátis por mês por número**, sem acumular para o mês seguinte. A página oficial que consultei não detalha essa cota, então trate-a como provável, mas confirme no WhatsApp Manager. Templates de utilidade dentro da janela **não** entram nessa cota.
- **Continua gratuito:** mensagens dentro da janela FEP de 72h e mensagens enviadas pelo usuário.
- **Calendário de preços.** A Meta só altera tarifas no 1º dia de cada trimestre (jan, abr, jul, out), com aviso de pelo menos 1 mês para mudança de tarifa, 3 meses para recursos novos de preço e 6 meses para mudança de modelo.

### 2.2 Tabela Brasil (por mensagem entregue)

| Categoria | BRL | USD | Desconto por volume | Situação em 17/10/2026 |
|---|---|---|---|---|
| Marketing | R$ 0,3217 | US$ 0,0625 | Não | Cobrado sempre, exceto na FEP |
| Utilidade | R$ 0,0350 | US$ 0,0068 | Sim | Cobrado fora da janela; dentro da janela, cobrado desde 1º/10/2026 |
| Autenticação | R$ 0,0350 | US$ 0,0068 | Sim | Cobrado |
| Autenticação internacional | Não se aplica ao Brasil na tabela consultada | Não se aplica | Não se aplica | Sem tarifa específica encontrada |
| Serviço | R$ 0,0350 | US$ 0,0068 | Não | Cobrado desde 1º/10/2026 (cota gratuita informada por BSPs) |

Fontes: o valor de US$ 0,0068 para utilidade e autenticação no Brasil está na própria documentação da Meta (exemplo de custo de 10.000 mensagens no Brasil). Os valores em BRL e o de marketing em USD vêm de vários BSPs que reproduzem o rate card oficial (WizeBot, Umbler, Getkanal, que leu a calculadora da Meta em 07/10/2026). Segundo a WizeBot, a conversão para BRL foi exata (USD × 5,1472).

**Faixas de volume no Brasil** (reproduzidas pela WizeBot a partir do rate card BRL; confirme no CSV oficial):

| Utilidade/mês | Tarifa | Autenticação/mês | Tarifa |
|---|---|---|---|
| 0 a 250.000 | R$ 0,0350 | 0 a 500.000 | R$ 0,0350 |
| 250.001 a 2 milhões | R$ 0,0333 | 500.001 a 3 milhões | R$ 0,0333 |
| 2 a 17 milhões | R$ 0,0315 | 3 a 5,25 milhões | R$ 0,0315 |
| 17 a 35 milhões | R$ 0,0298 | 5,25 a 10 milhões | R$ 0,0298 |
| 35 a 70 milhões | R$ 0,0280 | 10 a 20 milhões | R$ 0,0280 |
| Acima de 70 milhões | R$ 0,0263 | Acima de 20 milhões | R$ 0,0263 |

As faixas somam o volume de todas as WABAs do portfólio e zeram todo mês. No seu volume, você ficará sempre na primeira faixa.

### 2.3 Faturamento em reais
- Desde **1º/07/2026**, parceiros e clientes diretos com país "Sold-To" = Brasil no Billing Hub podem criar WABAs em BRL, faturadas pelo **Facebook Brasil**.
- **Prazo crítico.** Todas as WABAs elegíveis precisam estar em BRL até **30/06/2027**. A partir de **1º/07/2027**, a Meta deixa de entregar mensagens de WABAs elegíveis que continuarem em outra moeda.
- A cobrança é feita pela Meta Business Suite (Billing). A Unnichat avisa que a cobrança da Meta "continua em dólar" para quem não migrou. Pergunte ao suporte como fazer a migração da sua WABA para BRL.
- **Impostos.** Não encontrei em fonte oficial o detalhamento de tributos sobre a fatura em BRL do Facebook Brasil. Valide com o contador.

### 2.4 Exemplo: 10.000 mensagens no Brasil

| Cenário | Cálculo | Custo Meta |
|---|---|---|
| 10.000 templates de marketing entregues | 10.000 × R$ 0,3217 | R$ 3.217 (cerca de US$ 625) |
| 10.000 templates de utilidade fora da janela | 10.000 × R$ 0,0350 | R$ 350 (cerca de US$ 68) |
| 10.000 utilidade dentro da janela (após 1º/10/2026) | 10.000 × R$ 0,0350 | R$ 350 |
| 10.000 mensagens para leads vindos de CTWA, dentro de 72h | FEP | R$ 0 |

Observações: só é cobrada a mensagem **entregue**. Para disparar para 10.000 pessoas únicas em 24h, o portfólio precisa estar no nível 10.000 ou acima. Com limite de 2.000, a base precisa ser escalonada em 5 dias ou mais. Some ao custo da Meta a assinatura da Unnichat (cerca de R$ 500/mês no plano semestral), que não cobra por disparo.

## 3. Regras, políticas e termos

### 3.1 Documentos que regem o uso
WhatsApp Business Messaging Policy, WhatsApp Commerce Policy, WhatsApp Business Terms of Service, WhatsApp Business Solution Terms (onde fica a cláusula de AI Providers), Meta Platform Terms, além dos Termos de Serviço do WhatsApp comum e do WhatsApp Business App.

### 3.2 O que é proibido (Business Messaging Policy)
- **Organizações e usos proibidos:** terrorismo e crime organizado, produtos ilegais e governo/forças de segurança. Partidos, políticos, candidatos e campanhas também são proibidos.
- **Bens e serviços regulados ou restritos:** armas; álcool e tabaco; drogas; produtos médicos e de saúde; espécies ameaçadas; animais vivos (exceto gado); materiais perigosos; moedas reais, virtuais ou falsas (inclusive ICO e opções binárias); partes do corpo; modelos fraudulentos, enganosos ou exploratórios; jogos de azar com dinheiro real; produtos adultos; **serviços de namoro**; **marketing multinível**; empréstimos consignados ou de curto prazo (payday), cobrança de dívidas e fianças. Alguns "setores regulados" têm exceções limitadas, e mensagens sobre setores regulados são proibidas no Business App.
- **Serviços jurídicos não estão na lista de proibidos.** Escritórios podem usar a plataforma. Os riscos para você estão em outro lugar: (a) conteúdo enganoso ou que "exerça pressão indevida" sobre grupos vulneráveis, (b) conteúdo de captação de clientela, e (c) as regras de publicidade da OAB (Provimento 205/2021), que valem por fora das regras da Meta e não foram analisadas neste dossiê.
- **Eventos e infoprodutos:** não há proibição na política da Meta. Toda promoção de evento pago, curso ou lançamento é **marketing**.

### 3.3 Penalidades e recurso
- A escala de penalidades vai de queda de qualidade e redução de taxa, passa por restrições de template (inclusive a perda da categoria utilidade por abuso), restrição de envio e desativação do número, até o banimento da WABA ou do portfólio.
- Não verifiquei em fonte oficial o passo a passo de recurso (appeal). Em geral, ele é feito pelo WhatsApp Manager ou pelo Business Support Home.
- A Unnichat deixa claro que não tem influência sobre as restrições da Meta: "somos apenas uma empresa Parceira da Meta e não temos influência sobre como a Meta decide aplicar as restrições" (resposta no Reclame Aqui em 24/08/2026).

### 3.4 LGPD
Não encontrei material oficial da Meta específico sobre LGPD. A política transfere à empresa a responsabilidade de obter opt-in "em conformidade com as leis aplicáveis". Para o escritório, isso quer dizer: base legal documentada (consentimento com registro de data, origem e texto aceito), finalidade clara, opt-out fácil e nada de listas compradas.

## 4. API não oficial

### 4.1 O que é
São soluções que automatizam uma conta comum do WhatsApp ou do WhatsApp Business, normalmente emulando o WhatsApp Web via QR code. Exemplos: bibliotecas como Baileys, whatsapp-web.js e WPPConnect, gateways como Evolution API e Z-API, e ferramentas de disparo e gestão de grupos.

### 4.2 O que os termos e o WhatsApp dizem
- Os Termos de Serviço proíbem usar o serviço para "comunicações ilegais ou não permitidas, como mensagens em massa, mensagens automáticas, discagem automática e afins". Proíbem também coletar dados (scraping), criar apps não autorizados que interajam com o WhatsApp e usar versões modificadas.
- Na FAQ oficial, o WhatsApp avisa que, **desde 7/12/2019**, toma medidas legais contra quem "pratica ou ajuda outros a praticar" abuso, como mensagens automatizadas ou em massa, "mesmo que a constatação se baseie apenas em informações disponíveis fora da nossa plataforma" (por exemplo, um site anunciando disparo em massa).
- **Escala dos banimentos:** em 06/02/2019, Carl Woog, porta-voz do WhatsApp, disse ao VentureBeat que o WhatsApp bane cerca de 2 milhões de contas por mês, 75% delas sem intervenção humana nem denúncia de usuário. No primeiro relatório mensal para a Índia sob as IT Rules 2021 (15/05 a 15/06/2021), o WhatsApp informou 2 milhões de contas indianas banidas e que mais de 95% desses banimentos se deviam a uso não autorizado de envio automatizado ou em massa (spam); a cobertura do relatório (Deccan Herald e Hindustan Times) cita média global de cerca de 8 milhões de contas banidas por mês.

### 4.3 Casos no Brasil
- O WhatsApp processou Yacows, Kiplix, Deep Marketing e Maut por violação dos termos e uso da marca no TJSP (Processo 1028987-25.2020.8.26.0100, juiz Eduardo Palma Pellegrinelli). A liminar saiu em abril de 2020 e, segundo a decisão publicada pelo Conjur, obriga as rés à abstenção de desenvolver, distribuir, promover, operar, vender e oferecer serviços de envio de mensagens em massa pelo WhatsApp.
- As ações contra Autland e VB Marketing foram ajuizadas em 09/11/2020 e as liminares concedidas em 11/11/2020: as empresas ficaram proibidas de vender disparo em massa e de usar a marca em até 24h, sob multa diária de R$ 50 mil (Canaltech e Tecnoblog).
- O Jota levantou várias ações com liminares favoráveis ao WhatsApp.
- Esses casos atingiram **fornecedores**. O risco para o **usuário** é perder o número de vez, e um escritório que contrata disparo não oficial também se expõe por associação.

### 4.4 Comparativo

| Critério | API oficial (Cloud API via Unnichat) | API não oficial (QR code / WhatsApp Web) |
|---|---|---|
| Custo por mensagem | R$ 0,3217 (marketing) / R$ 0,035 (utilidade/serviço) | Zero da Meta, só a ferramenta |
| Permissão | Autorizada pela Meta | Viola os Termos de Serviço |
| Risco de banimento | Baixo se houver opt-in e qualidade; penalidade graduada | Alto e imprevisível; banimento definitivo sem recurso efetivo |
| Escala | Até ilimitado; 80 a 1.000 mps | Limitada pela detecção antispam |
| Estabilidade | Infraestrutura da Meta | Quebra com atualizações do WhatsApp |
| Templates, botões, Flows, carrossel | Sim | Não oficialmente |
| Grupos | Não confirmados para o seu uso | Sim (principal motivo de uso) |
| Métricas de entrega e preço | Webhooks oficiais | Parciais |
| Conformidade / LGPD | Opt-in documentável, opt-out nativo | Frágil |
| Risco jurídico | Baixo | Ações da Meta contra fornecedores; risco reputacional |

**Recomendação:** não misture. Se algum dia quiser usar grupos por ferramenta não oficial, faça isso em outro número e **fora do portfólio** da WABA oficial, já sabendo que esse número pode ser perdido.

## 5. Unnichat

### 5.1 Empresa e conexão
- A razão social é **UNNICHAT LTDA**, CNPJ 61.733.337/0001-00, e-mail equipe@unnichat.com.br. Foi criada pelo fundador do SendFlow, Luiz Santos. O produto foi lançado em pré-venda pela SendFlow em 2025 e é vendido via Hotmart.
- **Grafias.** "Unnichat" e "UnniChat" são a mesma empresa. **Atenção:** "Unichat Live" (unichat.live) é **outra empresa**, um chatbot white label que existe desde 2017.
- **Conexão.** A Unnichat trabalha só com a **API oficial**. A Política de Uso diz: "O Unnichat é um parceiro oficial da API do WhatsApp Business da Meta". As landing pages afirmam: "somos reconhecidos oficialmente como Meta Business Partner", com link para o diretório de parceiros da Meta. **Não confirmei** se ela é Tech Provider ou BSP de WhatsApp. O link do selo aponta para a categoria "campaign_management". Pergunte ao comercial qual é o status exato.

### 5.2 Funcionalidades (confirmadas nas páginas oficiais)
- Envio de mensagens em massa (campanhas) pela API oficial, com templates.
- Automação de Instagram (Direct, comentários, respostas a stories).
- **Unni CRM** com pipelines ilimitados e movimentação automática.
- **Flows no WhatsApp** (captura, formulários, pesquisas).
- Templates de automação prontos.
- **Agentes de IA** treináveis, sem limite de quantidade, para WhatsApp e Instagram.
- Multiatendimento com atribuição automática, avaliação do atendimento e dashboards.
- Integrações ilimitadas via API e webhooks. A API pública (unnichat.com.br/api/api-docs) cobre contatos, CRM, tags, campos personalizados e disparos.
- **Não confirmados em fonte oficial:** integrações nativas nomeadas com Hotmart, Kiwify, Eduzz, ActiveCampaign e Google Sheets; gatilhos por tag (a API tem tags, mas não verifiquei o gatilho); randomizador; recuperação de carrinho nativa; central de ajuda pública. **Grupos de WhatsApp:** não são oferecidos, segundo um comparativo de concorrente (fonte secundária), o que é coerente com o uso exclusivo da API oficial.

### 5.3 Planos e preços (17/10/2026)

| Item | Valor/condição |
|---|---|
| Plano Unnico (página atual) | R$ 3.000 por semestre ou 6x de R$ 597, até 50 mil contatos |
| Inclui | 1 conta de WhatsApp API, 1 perfil de Instagram, 3 atendentes, automações e integrações ilimitadas, CRM, suporte premium |
| Upgrades (contas, perfis, atendentes) | Existem, mas o preço não é público |
| Oferta "October Black" (página ativa) | 6x de R$ 497,92 ou R$ 2.500 por semestre, até 100 mil contatos, com bônus (implementação "Funil API", R$ 594 em créditos, 1 conta, perfil, atendente ou 100 mil contatos extras) |
| Tarifas da Meta | Pagas à Meta, à parte. A Unnichat não cobra por disparo ("Sem custos extras nos disparos") |
| Programa Partners (agências) | Desconto de 10% (2 a 5 clientes), 20% (6 a 15) ou 30% (mais de 15); contrato mínimo de 6 meses; a agência faz o suporte de 1º nível |

Para a sua agência, o programa Partners vale a pena: com 2 ou mais escritórios clientes, você já tem desconto e passa a gerenciar as contas.

### 5.4 Termos, política de uso e suporte
- **Política de Uso do WhatsApp API Oficial** (atualizada em 16/02/2025):
  - **Permite** atendimento, notificações transacionais e campanhas promocionais "com consentimento do usuário".
  - **Nichos permitidos:** e-commerce, prestadores de serviços, educação, saúde, tecnologia e marketing. Advocacia se encaixa em "prestadores de serviços".
  - **Nichos proibidos:** jogos de azar e apostas (inclusive rifas e sorteios pagos), armas, conteúdo adulto, ilegais, pirâmides financeiras, substâncias controladas ou medicamentos sem registro na Anvisa.
  - **Exige** consentimento explícito, opt-out fácil e que o cliente saiba que tipo de mensagem vai receber.
  - **Penalidades:** advertência, bloqueio temporário das funções de API e "suspensão ou encerramento da conta sem ressarcimento".
- **Licença e reembolso** (posição da empresa no Reclame Aqui, 2025 e 2026): licença de software **semestral** com renovação automática. O parcelamento não é mensalidade. O prazo de reembolso é de **14 dias** após a contratação.
- **Termos de Uso e Política de Privacidade:** não consegui ler o texto integral (as páginas são renderizadas em JavaScript). Leia antes de assinar, principalmente as cláusulas sobre banimento e dados.
- **Suporte:** em português, todos os dias das 9h às 20h, inclusive feriados, por chat na plataforma. **Não há SLA formal publicado.**
- **Reputação:** no Reclame Aqui (01/04 a 30/09/2026), 4 reclamações, 75% respondidas, tempo médio de resposta de 56 dias, sem reputação definida. A amostra é pequena, mas o tempo de resposta destoa do "suporte ultra rápido" anunciado.

### 5.5 Tutoriais e novidades
- **Tutoriais:** há um vídeo oficial "Como Conectar a API Oficial do WhatsApp ao Unnichat", com Luiz Santos, e o "Guia Completo da API Oficial da Meta" para download (janelas, templates, estratégias de custo). Também está anunciado um curso de API oficial ("em breve"). Não encontrei central de ajuda escrita com tutoriais de templates ou erros.
- **Novidades 2025 e 2026:** programa Partners para 2026; páginas em inglês e espanhol (expansão para a LATAM); live "O 1º Ano do UnniChat", em que a empresa divulga "+1.140 empresas" e "+R$ 132,8 milhões em compras aprovadas" (números da própria empresa, sem verificação); redução do limite do plano padrão de 100 mil para 50 mil contatos.

## 6. Boas práticas e checklist para captação de eventos

### 6.1 Boas práticas da Meta aplicadas
- Opt-in explícito com o nome do escritório e o tipo de mensagem ("avisos sobre o seminário" e, separado, "novidades e eventos").
- Segmente: mande marketing só para quem interagiu recentemente. O limite por usuário pune quem não engaja.
- Frequência: no máximo 1 template de marketing por pessoa por dia, e normalmente bem menos. Distribua os envios ao longo do dia.
- **Copy de utilidade que se mantém utilidade:** confirmação de inscrição e lembrete com dados específicos da inscrição da pessoa (nome do evento, data, horário, link de acesso), sem oferta, sem "vagas limitadas", sem CTA de venda. Qualquer pitch transforma o template em marketing. Isso é uma leitura das diretrizes oficiais e cabe à Meta classificar caso a caso.
- Convite para um evento novo, oferta de curso ou lançamento é sempre marketing. Não tente disfarçar: a reincidência leva à perda da categoria utilidade na conta inteira.

### 6.2 Checklist operacional (Unnichat + Cloud API)
1. Verificar o negócio no portfólio (o limite vai para 2.000 e o teto de números para 20).
2. Manter um portfólio exclusivo para o escritório, sem misturar clientes da agência no mesmo portfólio, já que limite e qualidade são compartilhados.
3. Migrar a WABA para BRL antes de 30/06/2027 e cadastrar um método de pagamento.
4. Na landing page do seminário: checkbox de opt-in com o nome do escritório, registrando data, origem e texto.
5. Captar pelo próprio WhatsApp com anúncio Click-to-WhatsApp e Flow de inscrição: 72h grátis para confirmar, lembrar e nutrir.
6. Templates: 1 de utilidade para confirmação, 1 de utilidade para lembrete com link, 1 de marketing para o convite. Submeter com antecedência.
7. Antes de cada disparo: conferir o limite do portfólio, a qualidade (verde) e os templates aprovados na categoria certa.
8. Disparar em lotes, começando pelos mais engajados. Acompanhar 131049, 131026 e bloqueios. Pausar se a qualidade cair para amarelo.
9. Opt-out: palavra "SAIR" ou botão "Não quero receber", com tag de supressão automática.
10. Respostas dentro da janela: lembrar que, desde 1º/10/2026, são cobradas (provavelmente depois de 1.000 grátis por número por mês). Prefira respostas mais completas e menos fragmentadas.
11. IA: agente restrito a dúvidas sobre o evento e o escritório, sem consultoria jurídica aberta e sem chatbot de uso geral.
12. Revisar a copy com as regras de publicidade da OAB.

## 7. Pontos de atenção e riscos
- **Custo novo de atendimento** desde 1º/10/2026: revise orçamento e automações que mandam muitas mensagens curtas.
- **Recategorização silenciosa:** um template de utilidade pode virar marketing e multiplicar o custo cerca de 9 vezes. Monitore o webhook ou os avisos.
- **Portfólio compartilhado:** um cliente da agência pode derrubar o limite e a qualidade dos outros se estiverem no mesmo portfólio.
- **Prazo do BRL:** depois de 1º/07/2027, as mensagens de WABAs não migradas deixam de ser entregues.
- **Unnichat:** licença semestral com reembolso só em 14 dias, sem SLA formal, preços de upgrade não divulgados, status de parceria (BSP ou Tech Provider) a confirmar.
- **Informações não confirmadas em fonte oficial** e sinalizadas ao longo do texto: cota de 1.000 mensagens de serviço, data exata do desligamento da On-Premises, códigos de erro 131047, 131050, 132001 e 131042, número do limite por usuário, integrações nativas da Unnichat.

## 8. Glossário
- **WABA:** WhatsApp Business Account, a conta que contém os números.
- **Portfólio de negócios:** antigo Business Manager; é onde ficam os limites, a verificação e as faixas de volume.
- **BSP / Tech Provider:** parceiro autorizado que conecta empresas à API.
- **Template:** mensagem pré-aprovada, obrigatória fora da janela.
- **CSW:** janela de atendimento de 24h aberta por mensagem do usuário.
- **FEP:** janela gratuita de 72h aberta por anúncio CTWA ou CTA de Página.
- **CTWA:** anúncio Click-to-WhatsApp.
- **Messaging limit:** número de usuários únicos alcançáveis fora da janela em 24h.
- **Throughput (mps):** mensagens por segundo.
- **Quality rating:** nota verde, amarela ou vermelha baseada em bloqueios, denúncias e engajamento.
- **131049:** erro de limite de marketing por usuário.
- **Coexistência:** o mesmo número no Business App e na API.
- **Flows:** formulários interativos nativos do WhatsApp.
- **MM API:** Marketing Messages API, a API dedicada a marketing.
- **Meta Business Agent:** IA da Meta para atendimento, cobrada por token.
- **API não oficial:** automação de conta comum via WhatsApp Web, que viola os termos.

## Nota sobre fontes
As principais fontes oficiais usadas foram:
- **Meta for Developers:** Pricing on the WhatsApp Business Platform; Pricing for non-template messages; Messaging Limits; Throughput; Template categorization; Get opt-in; Business phone numbers; Calling; changelog.
- **WhatsApp Business:** Business Messaging Policy e o PDF "Best practices for marketing messages".
- **Unnichat:** lp.unnichat.com.br (lp, lp-black-b, partners, download-guia, retro); a Política de Uso do WhatsApp API Oficial; perfil e respostas oficiais no Reclame Aqui.
- **Fontes secundárias** (BSPs, imprensa, Conjur, Canaltech, TechCrunch) foram usadas só como complemento e estão sinalizadas no texto.
