---
tipo: referencia
atualizado: 2026-11-26
---

# Dados

## Tabela do painel (`sem_07_painel`, 5pmeWE93C18XDlhE)

Uma linha por chave: `chave`, `valor` (JSON), `quando` (Brasília).

| Chave | Quem grava | Conteúdo |
|---|---|---|
| `avisos` | ação `aviso` do painel | histórico de avisos marcados: id (resumo do texto), aviso, causa, situação (visto, resolvido, aberto), o que foi feito, quem e quando. Um aviso marcado some da linha do topo; se o texto mudar (ex.: outro número), volta como novo |
| `ac` | coleta 2 min (`coleta_ac.js`) | campanhas do evento (enviados, abertos, cliques, devolvidos, último envio), automações 653 e 654, pessoas na lista 732, `em` (hora da confirmação por pessoa, pelo resumo do número; não vai à tela) |
| `ac_dia` | coleta 2 min | total de cada e-mail na 1ª leitura do dia (envios por dia = marco seguinte − marco do dia) |
| `leads`, `nomes` | ONBOARDING · LEADS (`coleta_leads.js`) | contagem por hora e origem, últimos 40 (hora, origem, nome, resumo); `nomes` = resumo → duas palavras do nome |
| `planilha` | coleta 10 min (`coleta_lenta.js`) | linhas de todas as abas de canal |
| `saude`, `templates`, `link`, `cliques` | coleta | número 1864 e saldo; templates da Infobip; link do grupo; cliques do Switchy |
| `listas`, `verba`, `lives`, `materiais`, `numeros`, `metas` | coleta 10 min | abas de mesmo nome |
| `grupos_sf`, `grupo_base`, `convites`, `equipe` | PAINEL · grupos | grupos do SendFlow, base de pessoas, convites, números da equipe |
| `liga` | painel (administrador) | chaves liga/desliga {api, email} lidas pelo onboarding |
| `agg` | PAINEL · dados | resumo pronto para a tela (cache curto) |
| `layout:*`, `proj:*` | ações | posição dos cartões; cadastro dos projetos da tela inicial |

## Outras tabelas

| Tabela | ID | Para quê |
|---|---|---|
| Entregas | xjbrpGTAUXlRHHh5 | uma linha por mensagem da Infobip (status, custo, código). **Não registra testes** |
| Envios, Cliques, Sairam, Grupo | r1mS8Olu7WP5j1T8, AFTWMJ6gH3zqCHt3, 932K3I6K72cv8HFO, 96lANiELSLkkpP7O | envios do onboarding, botões, pedidos de saída, entradas e saídas do grupo |
| Revisao | sQ0vVFrDOqkN21bw | histórico só de acréscimo das aprovações; estado recalculado por `revisao_lib.js` |
| acesso | Jug3CxLxO5WnzYq2 | usuários (senha em scrypt), sessões e links só como hash |
| grupos | wNSJCOy7yWg1JUaV | fila e leituras do SendFlow |
| tabelas | 5mqgLtfbaYhZe10l | chave `tabelas`: listas completas das janelas da Saúde do sistema (inscritos, entregas da API, confirmação de e-mail, entradas e saídas do grupo), só nome, horas e situação. Gravada pelo `agrega.js` a cada recálculo e lida só quando alguém abre a janela (pedido `tabelas=1`) |

## Planilha de mensageria

`1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE`. Abas API, E-MAIL, GRUPO, LIGAÇÃO, SMS no mesmo modelo (seções por dia; colunas A–J: etapa, data, horário, peça, link, público, copy, status, enviados, entregues...). Colunas que o sistema usa além disso: R (template/número: código `api-NN` puxa a Infobip na hora), T (texto da mensagem de grupo; texto do novo nome ou descrição nas linhas "AÇÃO · ..."), U (lista), W (estratégia), Y (ID DA PEÇA, chave da aprovação), Z e AA (revisão), AC e AD (grupos antigos). Abas de apoio: NOTAS (histórico, `anota.py`), CONFIG (sobra de verba), LISTAS, VERBA, LIVES, MATERIAIS, NÚMEROS, REVISÃO.

Status possíveis: PROGRAMADO, AGENDADO, TESTE OK, ENVIADO, NÃO ENVIADO, CANCELADO (e REVISÃO, PENDENTE, APROVADO no planejamento).

## Privacidade

O resumo do número é `sha256('sem07' + últimos 8 dígitos)`, 10 caracteres. Serve para cruzar inscrição, API, e-mail e grupo sem que o telefone saia do n8n. A tela recebe só nome e horas. Quem entra no grupo com outro número não cruza.
