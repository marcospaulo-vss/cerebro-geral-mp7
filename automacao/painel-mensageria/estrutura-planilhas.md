---
tipo: spec
dominio: automacao
atualizado: 2026-11-23
status: proposta (aguardando decisões do Marcos Paulo)
---

# Estrutura de planilhas ligadas, modelo para todo evento

Volta: [[automacao/painel-mensageria/README|Painel de mensageria]] (a tela em tempo real; era a onda 1 e 3 de lá). Pedido de 23/11/2026: ligar todas as planilhas, mensageria separada de leads, modelo reaproveitável, pronto para o seminário que começa em cerca de duas semanas.

Métodos usados: [[cerebros_referencias/Matheus_do_Excel/MAPA_MENTAL#Decisões|Matheus]] (uma linha por registro, chave única, lista fechada, painel em uma tela) e [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/07-metodo-integrado-n8n-whatsapp|Promovaweb 07]], caminho A (n8n + o que já existe).

## O que existe e o que atrapalha (conferido em 23/11)

| Achado | Prova | Consequência no desenho |
|---|---|---|
| Modelo copiado não traz a automação junto | Planilha de onboarding do HT33 nasceu da PB-CLAUDEMP7: 7 das 19 abas só têm 1 linha | Fluxo único que lê o cadastro de eventos, em vez de clonar fluxo por projeto |
| 25 fluxos no n8n visíveis para nós, quase todos por projeto, com IDs fixos no código | Lista do n8n | Idem |
| Regravar abas inteiras pela ponte Apps Script falha | `[pb-2026-11] ONBOARDING · CONFERÊNCIA`: 24 erros desde 22/11 22h42; no que foi aberto, o Google recusou a gravação ("Gravar nas abas") | Gravar só o que mudou, pela credencial Google do n8n |
| Leitura de tabela enquanto entra evento falha | `SENDHOOK`, 3 erros de leitura pelo IMPORTDATA; no que foi aberto, a tabela mudou durante a leitura. A captura do evento é outro caminho e não foi afetada nesse erro | Ler por cópia gravada, não a tabela viva |
| Título e cabeçalho no meio dos dados; 6 abas de backup/cópia dentro da MENSAGERIA do PB | Abas e linhas 4 e 5 da API | Base limpa numa aba, visual em outra |
| Status: o menu do PB não tem TESTE OK nem NÃO ENVIADO | CONFIG do PB | Lista única |
| Telefone casado de dois jeitos (13 dígitos no PB, últimos 8 no HT33) | Código dos fluxos | Uma função só; 8 dígitos pode juntar pessoas diferentes |

## Desenho

1 central (para sempre) + 2 por evento. Planilha de leads do Victor Hugo continua só leitura.

| Planilha | 1 linha = | Quem edita | Dado pessoal |
|---|---|---|---|
| **CENTRAL · EVENTOS** | um evento (tag, datas, IDs de tudo) | Marcos Paulo | não |
| **MENSAGERIA · evento** | um disparo | equipe escreve a peça; robô escreve status e número | não |
| **LEADS 360 · evento** | uma pessoa | só o robô | sim: acesso restrito |

### CENTRAL
EVENTOS (cadastro que liga tudo: tag, planilhas, campanhas do SendFlow, remetente Infobip, conta e listas do AC, domínio dos links, preço, ativo sim/não) · DISPAROS (todos os eventos juntos) · HOJE (agendado, saiu, atrasado, não saiu) · SAÚDE (última coleta de cada fonte, vermelho se parou) · LISTAS (status, canais, públicos).

### MENSAGERIA
DISPAROS (base única, com código por peça) · API, E-MAIL, GRUPO, LIGAÇÃO, APP/SMS (visões filtradas, mesmas colunas A–S de hoje) · AGENDA · PAINEL · NOTAS · CONFIG.
Código: `<tag>-<canal>-<nn>`. O mesmo código vai no bulkId, no nome da campanha do AC, no nome da ação do SendFlow e no link do Switchy. É o código que casa o que foi planejado com o que saiu.

### LEADS 360
Colunas: nome, telefone normalizado, e-mail, entrou em, origem/UTM, público · **Grupo:** status, qual, entrou em, saiu em · **API:** onboarding, quantas recebeu, última, situação, motivo da falha, clicou, pediu para sair · **E-mail:** recebeu, abriu, clicou, descadastrou · **Ligação:** resultado · **Resumo:** pode receber API, pode receber e-mail, próxima ação.
Abas: LEADS (base) · MATRIZ (pessoa × disparo, uma letra: E enviado, R recebeu, L leu, C clicou, F falhou) · LISTAS PRONTAS (fora do grupo, recebeu e não entrou, não recebeu nada, sem WhatsApp) · RESUMO.
A MATRIZ evita o histórico em linhas: 22 mil pessoas × 40 disparos são 880 mil células, contra 880 mil linhas.

Chave: telefone 55+DDD+9 dígitos; sem telefone, e-mail. Pessoa repetida vira uma linha.

## Como cada dado chega

| Dado | Fonte | Caminho | Ritmo |
|---|---|---|---|
| Inscrito | planilha do Victor Hugo / AC | n8n lê | 5 a 15 min |
| Entrou/saiu do grupo | SendFlow | sendhook → n8n | na hora |
| API por pessoa | Infobip | log por bulkId, que guarda ~48 h | 15 min |
| E-mail por pessoa | ActiveCampaign | campanha e atividade | 1 h |
| Clique | botão (n8n) = por pessoa; Switchy = só total por link | n8n | 5 min |
| Ligação e SMS | LigueLead | CSV solto numa pasta do Drive até haver API conferida | por disparo |
| Assistiu à live | YouTube não identifica pessoa | só com link individual ou sala com login | fora da v1 |

Caminhos comparados: **IMPORTRANGE/QUERY** só para resumo pequeno entre planilhas · **Apps Script** para menu, formatação e criar o evento novo · **n8n** para tudo que tem lead ou vem de ferramenta · **hook do Claude** para lembrar a linha na hora do envio.

Dado de lead fica na planilha e no n8n, nunca neste repositório.

## Fluxos (6, genéricos)

1 INSCRITOS · 2 GRUPO · 3 API · 4 E-MAIL · 5 CLIQUES · 6 CONSOLIDA + SAÚDE. Todos leem EVENTOS e rodam para cada linha ativa. Só leem e gravam planilha: **nenhum envia mensagem**.

## Ondas

| Onda | Entrega | Aceite |
|---|---|---|
| 0 | Decisões abaixo | respondidas |
| 1 (2 dias) | Modelos CENTRAL, MENSAGERIA e LEADS 360 vazios, menus e status únicos | aprovado no olho |
| 2 (3 dias) | INSCRITOS + GRUPO + CENTRAL, testados com o PB encerrado | total bate com a planilha do Victor Hugo |
| 3 (3 dias) | API + E-MAIL + CLIQUES, MATRIZ e LISTAS PRONTAS | 20 pessoas conferidas à mão nas ferramentas |
| 4 (1 dia) | Botão "novo evento" e cadastro do seminário | evento novo em menos de 30 min |
| 5 (2 dias) | Ensaio com o seminário, SAÚDE, congelar 48 h antes | 1 disparo de teste aparece ponta a ponta |

## Modelo montado (23/11)

Três arquivos `.xlsx` com dados fictícios em `~/Downloads/modelo-planilhas-2026-11/`, gerados por `modelo/gerar_modelo.py` + `modelo/calcular.js` (xlsxwriter e HyperFormula). 6.531 fórmulas sem erro; os números por disparo da LEADS 360 batem com a MENSAGERIA. Parte da onda 1; falta a aprovação dele e o Apps Script. A AGENDA ficou fora: a aba HOJE da CENTRAL faz o papel.
Código da peça é valor fixo, nunca fórmula (ordenar a linha mudaria o código). Linha que sai vira CANCELADO, não é apagada: apagar faria o PRÓXIMO CÓDIGO repetir (a coluna ALERTA acusa).

## No Google Sheets (23/11)

Pasta privada https://drive.google.com/drive/folders/1XQ5GM3qUSVSZcALQbWMShcc4Jhwm_nDA (dona: conta do conector do Drive; marcospaulo@ com edição; mais ninguém).

- 1 CENTRAL: 1XRxvBXmMdbQODeqefruvtexK4rsBx0nIpkGJObKvIqs
- 2 MENSAGERIA: 1B8S8iOnQnQfxjLzTABUfgZfT_5xlY5j5QgwF3UKMBEY
- 3 LEADS 360: 1Z2dFBslN89w92UvR1i2AZ9HZ7ExjnllaDHshLPrang8

Conferido no Sheets: 6.531 fórmulas iguais ao esperado, 0 erros; cores (amostras) e menus de DISPAROS ativos; teste de mudar status refletiu na aba API e no ALERTA (desfeito). IDs cruzados em CONFIG e EVENTOS, links nos LEIA-ME e aba PAINEL AO VIVO na CENTRAL (IMPORTRANGE, pede "Permitir acesso" uma vez; o #REF! até lá é esperado). Locale pt_BR: fórmula por API usa `;`. Fuso mudado para São Paulo.
Para a planilha real: fazer cópia na conta dele e conferir o compartilhamento. A LEADS 360 real nunca em pasta aberta.

## Decisões pendentes

1. Qual seminário (nome, professor, data): não achei em `projetos/`, no ClickUp (uma busca) nem no gp-operacoes (última versão de homologação baixada: 04/11).
2. Quem vê a LEADS 360.
3. Leitura na planilha de leads do seminário (Victor Hugo).
4. Parar a CONFERÊNCIA do PB, evento encerrado em 18/11.
5. Credencial Google no n8n (ele cria na tela) e espaço das Data Tables (a doc atual diz 200 MiB por instância; versões antigas, 50 MB: conferir a nossa).
