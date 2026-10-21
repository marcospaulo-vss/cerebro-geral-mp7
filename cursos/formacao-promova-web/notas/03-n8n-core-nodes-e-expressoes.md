---
tipo: nota-de-curso
curso: formacao-promova-web
faixa: "#F154 a #F183"
atualizado: 2026-10-21
---

> Parte do [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp|dossiê de automações n8n + WhatsApp]]. Lida das transcrições automáticas: termos corrigidos, o que não tem fonte está marcado como duvidoso. As ideias aplicadas são sugestões, não falas do professor.

# Notas 03: n8n Core Nodes e Expressões (#F154–#F183)

## 1. Resumo da faixa

Duas partes. A primeira (#F154–#F167) é o módulo "Fundamentos dos Core Nodes": nodes nativos sem integração que o professor usa em todo workflow. Ele insiste numa mentalidade de programador: normalizar os dados logo na entrada, descartar o que não vai usar (cada node grava seu payload no Postgres, então payload grande custa memória, CPU e disco), nomear e documentar tudo e terminar com marcador de "pronto". Cobre Edit Fields (Set), Rename Keys, Loop Over Items, If, Switch, Split Out, Limit, Filter, Sort, Remove Duplicates, Wait, Stop and Error e NoOp.

A segunda (#F168–#F183) é o módulo de "Extensões de Expressões": `$json`, referência a nodes anteriores, as expressões globais (`$ifEmpty`, `$if`, `$now`, `$today`) e os métodos de string e número (formatar, medir, cortar, quebrar, checar, limpar, extrair, validar, converter, arredondar). A ideia central é que um pouco de código de uma linha, dentro de um campo, resolve o que antes pedia Code node ou gambiarra. Tudo vale para quem não programa.

Pouco aqui é integração com WhatsApp, mas quase tudo serve para tratar payload de webhook (Hotmart, Evolution API, Infobip), higienizar lead, rotear por regra e controlar ritmo de disparo.

## 2. Capacidades concretas

### Core Nodes

- **Edit Fields (Set), modo manual**: monta um payload novo a partir do que chegou. Arrasta o campo, escolhe o tipo (string, number, boolean, array, object) e o n8n converte. Por padrão só sai o que foi mapeado, então serve como "normalizador" e filtro de campos. #F156
- **Dot notation no Set**: nome de campo `pedido.numero` ou `cliente.email` cria objetos aninhados (organiza em `pedido` e `cliente` e evita ambiguidade). Vem ligado por padrão. O professor prefere "flat" (tudo na raiz), mas reconhece que o mercado pede aninhado. #F156
- **Include Other Input Fields**: opções `All`, `Selected` (lista separada por vírgula) e `All Except` (tudo menos os campos listados). Permite alterar só um campo (ex.: converter tipo) sem remapear o resto, ou remover só campos específicos. #F156
- **Rename Keys**: só renomeia campo (nome atual → novo). Ideal quando o payload já chega tipado, como o do Hotmart. #F156
- **Pin data / dado fixado**: cola um payload de exemplo no node inicial para testar o workflow sem gerar pedido real (não sujar produção). Hábito recomendado desde o primeiro node. #F156
- **Ícones de tipo no esquema**: `A` texto, `#` número, checkbox boolean, calendário data, lista array, quadradinho objeto. Ajuda a ver o tipo antes de comparar. #F156, #F158
- **Loop Over Items (antigo Split In Batches)**: com batch size 1, processa um item por vez por dentro do laço; o último node do laço volta para a entrada do loop; a saída "Done" continua o fluxo. Usos: respeitar rate limit (HTTP 429), desafogar CPU/memória com centenas de itens, deixar o fluxo mais legível. Dá para encadear dois loops (ex.: enviar a um sistema, depois a outro). #F157
- **If**: duas saídas (true/false). Várias condições combinadas com AND (todas verdadeiras) ou OR (basta uma). #F158
- **Operadores do If por tipo**: String (exists, does not exist, is empty, equals, contains, starts with, ends with, regex, negações); Number (igual, maior, menor, maior/menor ou igual); Date & Time (igual, antes, depois, e variações; data só com data, data-hora só com data-hora); Boolean (true/false); Array (existe, vazio, contém, **length** igual/maior/menor); Object (existe, vazio). #F158
- **Checar autenticidade do webhook com If**: comparar o cabeçalho com o token do webhook da plataforma (exists ou equals). Se falhar, ramo false alerta ou para. #F158
- **Switch (v2/v3)**: roteamento por várias regras, uma saída por regra (equivalente a vários Ifs encadeados). Opções: Rename Output (nomear cada saída), **Fallback Output** (quem não casou com nenhuma regra, renomeável), Ignore Case, Less Strict Type Validation (ligado por padrão, tolera null onde esperava texto). A v3 agrupa regra e saída visualmente. #F159
- **Split Out**: pega um array dentro de um item e vira N itens (um por elemento). Pode incluir os outros campos do pedido em cada item. Substitui a antiga ação do Item Lists. #F160
- **Limit**: mantém só os N primeiros ou os N últimos itens. #F161
- **Filter**: igual ao If, mas descarta o que não passa (mostra "kept/discarded"). Serve de barreira de segurança e de redução de volume. #F162
- **Sort**: modos Simple (um ou vários campos, ascendente/descendente, em cascata), **Random** (embaralha) e Code (função de comparação em JS). #F163
- **Sorteio e escolha aleatória com Sort Random + Limit 1**: sorteia um lead entre N inscritos, atribui dono aleatório a lead (listando donos por API), escolhe uma saudação entre variações. #F163
- **Remove Duplicates**: remove repetidos por todos os campos, todos exceto, ou um campo específico (fica a primeira ocorrência). #F164
- **Wait**: pausa por segundos, minutos, horas ou dias. Enquanto espera o workflow sai da memória; um "tick" do processo principal reativa quando vence. Seguro para esperas longas (dias). #F165
- **Stop and Error**: encerra a execução com erro e mensagem customizada, para falha de regra de negócio (frete zerado, número sem WhatsApp, token inválido). Aparece como erro na lista de execuções. #F166
- **NoOp (Do Nothing)**: node que não faz nada. Reserva lugar e marca "workflow concluído". #F167

### Expressões

- **`{{ }}` e modo Expression**: campo em modo "Fixed" é texto literal; em "Expression" é avaliado (JavaScript). Sem as chaves duplas não roda. Fundo verde = avaliou sem erro, vermelho = erro ou ainda não executado. #F169
- **`$json`**: dados do item de entrada do node imediatamente anterior. Digitar `$json.` lista os campos com o tipo ao lado. #F169
- **Referência a node anterior**: `$('NomeDoNode').item.json.campo` (arrastar já escreve). Variantes: `.all()` (array com todos), `.first()`, `.last()`, `.item.keys` e `.item.json` / valores. `item` é o item corrente do loop. #F170
- **`$ifEmpty(valor, padrão)`**: devolve o padrão se o valor for vazio ou null. Preenche "não informado", "-", "N/A" ou um responsável padrão. #F171
- **`$if(condição, seTrue, seFalse)`**: if ternário de uma linha; devolve texto, número, boolean ou array. Cria campos derivados (ex.: `sistemaNovo = id > 400`). #F172
- **`$now` e `$today`**: `$now` traz data, hora e fuso do workflow; `$today` vem com hora zerada. Servem para carimbar lead, medir duração (início/fim de backup) e preencher campo de data ausente. Respeita o fuso configurado no workflow. #F173
- **Strings, caixa e formato**: `toLowerCase`, `toUpperCase`, `toTitleCase` (nome próprio), `toSentenceCase`, `toSnakeCase` (não remove acento). Encadeáveis. #F174
- **`trim`, `trimStart`, `trimEnd`**: tiram espaços das pontas (evita erro em URL e e-mail). #F174
- **`length`**: tamanho do texto em caracteres (conta espaço e quebra de linha); resultado é número. Para limite de SMS, tamanho de senha, validação de token. #F175
- **`split("@")`**: quebra string em array (separar usuário e domínio do e-mail, query string, UTM). #F176
- **`slice(0, 150)`**: corta no tamanho máximo ("hard limit") para respeitar limite de API ou de coluna. #F176
- **`includes`, `startsWith`, `endsWith`**: booleanos que checam trecho do texto. Rotear por domínio de e-mail, por DDI/DDD. #F177
- **Limpeza (sanitização)**: `removeTags` (remove HTML), `removeMarkdown`, `replaceSpecialChars` (tira acento e caracteres especiais) e `trim`. #F178
- **Extração**: `extractUrl` (acha link num texto), `extractEmail` (acha e-mail num texto), `extractDomain` (domínio de e-mail ou URL). Retornam string. #F179
- **Validações `is...`**: `isDomain`, `isEmail`, `isEmpty`, `isNotEmpty`, `isNumeric`, `isUrl`. Todas devolvem boolean (criar campo booleano para guardar). #F180
- **Conversões**: `toNumber` (genérico, pode truncar decimais, já vimos 171,50 virar 171), `toInt`, `toFloat`, `toDecimal`, `toDate`, `toBoolean` (aceita 0/1). Recomendado `toFloat` para dinheiro. #F181, #F182
- **Aritmética em número**: `isEven`/`isOdd` e afins; **`round`, `ceil`, `floor`** (só em float; converter antes). #F182, #F183

## 3. Padrões e boas práticas do professor

- **Normalizar na entrada**: o primeiro node depois do gatilho tipa, organiza e descarta campos. Cada sistema manda de um jeito (Tray manda tudo string, Hotmart manda número como número; webhook não tem padrão, API tem). #F155, #F156
- **Menos dado em cada node**: payload enxuto economiza memória, CPU e banco (cada execução de node fica salva no Postgres). Importa em instalação com centenas de milhares de execuções por semana. #F155
- **Pensar em longo prazo**: a ferramenta é difícil de trocar; ele tem quatro instalações e sofre para unificar. Padronizar nomes, domínios e estrutura desde o início. #F155
- **Nomear todo node**: nome sem espaço, acento ou traço, em camelCase (referência por expressão fica limpa). Só renomeia os nodes de integração e de modelo. #F156, #F170
- **Marcador de fim (NoOp)**: workflow com NoOp no final = concluído; sem ele = em obra. Também reserva espaço para integração futura. #F167
- **Rate limit**: tem API que dá 429 se passar de ~60 por minuto, e a janela é por rajada, não média. O professor teve o IP da VPS bloqueado pelo Hotmart por não espaçar chamadas. Solução: Loop Over Items + Wait entre iterações. #F157
- **Wait não trava o servidor**: workflow esperando não ocupa worker; pode esperar horas ou dias sem problema. #F165
- **Wait processa lote, não item**: com 5 itens entrando, o Wait roda uma vez e solta os 5 juntos. Para espaçar item a item, colocar o Wait dentro de um Loop Over Items (batch 1). #F165
- **Em fila (um item por execução)**, o Wait fica na sequência normal do fluxo; fila e Wait andam juntos para segurar processamento. #F165
- **Falhar de forma explícita**: validar regra de negócio e usar Stop and Error em vez de seguir ou ignorar. "Usuário assustado faz menos bobeira." Evita avisar cliente de pedido com dado errado. Ele promete tratamento de erro em curso posterior. #F166
- **Validar antes de agir**: ex.: consultar a Evolution se o número tem WhatsApp, e se não tiver, parar com erro "WhatsApp inexistente". #F166
- **Só considerar venda após o prazo de reembolso**: ele registra no CRM o evento `PURCHASE_COMPLETE` (fim da garantia) em vez de `PURCHASE_APPROVED`, e usa o `APPROVED` só para boas-vindas. #F158
- **Roteamento por domínio de e-mail para entregabilidade**: Gmail sai por conta Workspace, o resto por Amazon SES (truque de taxa de entrega). #F158, #F159, #F177
- **Desconfiar de pegadinhas de tipo**: Remove Duplicates quebra com campo que mistura texto e null; resolvido com `$ifEmpty` antes. #F164
- **Aprender documentação**: ele não cobre todos os métodos (a lista cresce a cada release), só os de uso comum; o resto está na documentação oficial. #F168
- **Hard limit combinado com o cliente**: cortar em vez de estourar o limite da API ou do campo no banco. #F176

## 4. Ideias aplicadas ao Marcos Paulo

1. **Porteiro de webhook (Hotmart/Infobip/SendFlow)**
   Gatilho: webhook chega. Passos: If ou Filter confere o cabeçalho com o token → Edit Fields mantém só nome, telefone, e-mail, evento e valor → Switch por evento. Resultado: nada entra no fluxo sem autenticar, payload enxuto, ramos separados por tipo de evento.

2. **Normalizador de lead da live**
   Gatilho: lead entra por formulário, planilha ou ActiveCampaign. Passos: `trim` + `toTitleCase` no nome, `toLowerCase` + `trim` no e-mail, `isEmail` para validar, `$ifEmpty` para campos vazios, `toString` do telefone com DDI → Remove Duplicates por telefone. Resultado: base limpa antes de subir para o disparo de API.

3. **Rota de canal por qualidade do contato**
   Gatilho: lead normalizado. Passos: Switch com regras (tem e-mail válido / só tem telefone / sem nenhum) e Fallback para revisão manual. Resultado: quem tem e-mail vai para a régua do AC; só telefone vai para a lista de API; sem contato cai numa aba de pendências.

4. **Rota por domínio de e-mail**
   Gatilho: envio de e-mail transacional ou de lembrete. Passos: `extractDomain` → Switch (gmail, outlook/live, outros) → conta de envio diferente por ramo. Resultado: melhor entregabilidade em e-mail de lembrete da live.

5. **Disparo espaçado com anti-ban**
   Gatilho: lista de leads para API oficial ou Evolution. Passos: Loop Over Items (batch 1) → HTTP de envio → Wait de 1 a 3 segundos (ou aleatório) → volta ao loop; respeitar limite por minuto. Resultado: evita 429 e bloqueio de IP/número e dá previsibilidade ao ritmo.

6. **Variação de mensagem sem repetição (anti-spam)**
   Gatilho: antes de cada envio em grupo ou 1 a 1. Passos: lista de 5 aberturas por turno (bom dia/boa tarde/boa noite) → Sort Random → Limit 1 → monta a mensagem. Resultado: textos levemente diferentes por contato, útil na régua de lembrete.

7. **Sorteio ao vivo para a live**
   Gatilho: manual no fim da live. Passos: puxa inscritos presentes (ActiveCampaign/planilha) → Remove Duplicates → Sort Random → Limit 1 (ou N) → envia mensagem ao ganhador e avisa o grupo. Resultado: sorteio transparente, registrado na execução.

8. **Atribuição aleatória de dono de lead no CRM**
   Gatilho: lead novo no CRM. Passos: lista os usuários → Sort Random → Limit 1 → atualiza o dono. Resultado: distribuição rotativa (obs.: respeitar a regra de que ele saiu do Comercial; serve só como padrão de projeto).

9. **Controle de grupo de WhatsApp por tamanho**
   Gatilho: Schedule a cada X minutos. Passos: lê participantes do grupo (SendFlow/Evolution) → If com `length` do array de membros ≥ limite → true abre o próximo grupo / troca o link; false segue. Resultado: link de entrada sempre apontando para grupo com vaga.

10. **Extrator de link e e-mail de mensagens do grupo**
    Gatilho: mensagem recebida em grupo/privado. Passos: `extractUrl` e `extractEmail` → If existe → registra em planilha ou avisa no Slack. Resultado: captura de links e e-mails soltos.

11. **Cortador de copy para limite de canal**
    Gatilho: copy pronta. Passos: `length` → If > limite do template/SMS → `slice` ou desvio para versão curta. Resultado: evita rejeição de template por tamanho.

12. **Stop and Error como alarme de qualidade do disparo**
    Gatilho: antes do disparo de API. Passos: valida se existe template aprovado, se o telefone é numérico (`isNumeric`), se a lista tem o mínimo de contatos → Stop and Error com mensagem. Resultado: erro visível na lista de execuções (ligar a um workflow de erro com alerta no Slack).

13. **Carimbo de horário para o bloco de notas do projeto**
    Gatilho: qualquer ação do fluxo. Passos: `$now` formatado + resultado → append na aba NOTAS da planilha. Resultado: log automático do que rodou e quando.

14. **Janela "falta 1 hora" por Wait**
    Gatilho: inscrição confirmada. Passos: Wait até uma data/hora (ou dias) → conferir se ainda é válida → If → envia template. Resultado: lembretes agendados por lead sem ocupar servidor. (duvidoso: o aula só mostra espera por tempo; "esperar até data" foi apenas citado como possibilidade do node, conferir no próprio n8n)

15. **Compra confirmada só após garantia**
    Gatilho: webhook de vendas. Passos: If/Switch por evento (aprovado → boas-vindas, completo → confirma no CRM e libera comissão/relatório). Resultado: números de venda sem reembolso.

## 5. Limites e pegadinhas

- **Sem as chaves `{{ }}` a expressão não roda**; com campo em "Fixed" o texto é literal. Era bug de versão antiga ao arrastar. #F169
- **Versão do n8n importa**: no v1 antigo o If comparava texto com número e dava falso se não usasse expressão; no atual há validação por tipo. Em instalação antiga, cuidado. Node Item Lists foi desfeito em nodes separados (Split Out, Limit, Sort, Remove Duplicates). #F158, #F160
- **"Maior que" exclui o próprio valor** (149 > 149 = falso). Usar maior ou igual. #F158
- **Comparar texto com número** fica vermelho; converter no Set antes (normalização). Data só compara com data, data-hora com data-hora; misturar dá negativo. #F158
- **Igual é case sensitive** e sensível a espaço e acento (Hotmart manda em maiúsculo). Usar Ignore Case no Switch ou normalizar antes. #F158, #F159
- **Exists ≠ Is Empty**: um campo pode existir com null. #F158
- **Comparação numérica de tamanho**: `length` devolve número; comparar com texto "2" dá erro. #F158
- **Wait roda uma vez por lote**, não por item. Sem Loop Over Items, 25 segundos viram 5. #F165
- **Remove Duplicates falha com tipos mistos** (texto e null no mesmo campo). Resolver com `$ifEmpty` antes. #F164
- **Switch "Send Data to All Matching Outputs"**: o professor admite que não entendeu a utilidade. #F159 (duvidoso)
- **`toNumber`/`toInt` truncam decimal** (171,50 → 171); usar `toFloat` para dinheiro. `round`/`ceil`/`floor` só em número. #F181, #F182, #F183
- **`toSnakeCase` mantém acento**; para remover acento usar `replaceSpecialChars`. `toTitleCase` capitaliza também "da", "de". #F174, #F178
- **`$json` só vale para o node imediatamente anterior**; para nodes mais atrás usar `$('Nome')...`; nome com espaço ou acento atrapalha. #F169, #F170
- **Loop Over Items só ajuda em volume**: para poucos itens é opcional e é mais organização do que desempenho. #F157
- **Rate limit tem punição**: pode ser temporária (1 minuto) ou bloqueio de IP até pedir liberação (aconteceu com o Hotmart). #F157
- **Payload gigante consome banco**: se não enxugar, 200–300 mil execuções por semana crescem de forma exponencial. #F155
- **Fuso do workflow**: `$now` e `$today` seguem o fuso configurado no workflow, não o do servidor; conferir Brasil. #F173
- **Node que não existe ainda**: não havia node de criar array (professor diz que viria). #F163 (duvidoso quanto a data)
- **Promessas sem fonte**: "o n8n deve incluir tratamento de null no Remove Duplicates em breve" e "pode vir node para manipulação de texto nativo" são previsões do professor. (duvidoso)
