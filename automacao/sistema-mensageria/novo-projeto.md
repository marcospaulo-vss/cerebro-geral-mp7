---
tipo: procedimento
atualizado: 2026-11-27
---

# Ligar um projeto novo

1. **Planilha de mensageria** no modelo (`modelo/gerar_modelo.py`; regras em [[mensageria/setup-de-evento]]), com a tag do evento em todo template, lista e automação.
2. **Copiar a pasta** `projetos/grupo-participa/elaine/sem-07-2026-12/painel/` para `projetos/<cliente>/<professor>/<projeto>/painel/`.
3. **Trocar em `sobe_painel.py`:** tag e nomes dos fluxos, ID da planilha (`MENS`), remetente da Infobip, IDs das tabelas (`TAB`: criar tabelas novas no n8n), caminhos dos webhooks (`painel-seminario` → nome do projeto) e as automações do AC.
4. **Trocar em `coleta_ac.js`:** ID da campanha de confirmação e o prefixo das campanhas; em `monta_fluxo.py`, o mapa de e-mails (`no_ar`) e a jornada.
5. **Marca:** logos e fonte do projeto em `painel/marca/`; cores no `:root` de `tela.html`.
6. **Chaves:** nova chave de leitura em `~/.config/painel/<projeto>` e caminho de releitura (`kr`).
7. **Tela inicial:** linha `proj:<id>` na tabela de acesso (nome, datas, cor, logo, link, status).
8. **Subir e testar** ([[operacao]]). Só então convidar a equipe (Pessoas).
9. Registrar o projeto novo no README desta pasta.

## Passo 0 · o que precisa existir antes de criar o sistema (27/11)

Pedido do Marcos Paulo: criar tudo isto **antes** de montar o painel do projeto. Sem esses itens o painel nasce vazio ou com número errado. Use o modelo do Seminário (`sem-07-2026-12`) como referência de cada coisa.

### 1. Planilha de MENSAGERIA do evento (obrigatória)

Google Sheets, nome `<tag> - MENSAGERIA`, gerada por `modelo/gerar_modelo.py`, na pasta do evento no Drive.

| Aba | Para quê no sistema |
|---|---|
| API, E-MAIL, GRUPO, LIGAÇÃO, SMS | uma linha por peça, seções por dia, colunas A–J (etapa, data, horário, peça, link, público, copy, status, enviados, entregues). Além disso: R = código `api-NN` ou template/número; T = texto do grupo ou da ação; U = lista; W = estratégia; Y = ID DA PEÇA (chave da aprovação); Z e AA = revisão; AC e AD = grupos antigos |
| NOTAS | histórico de tudo que foi feito (`anota.py`) |
| CONFIG | lista de status e sobra de verba |
| LISTAS | listas e públicos de cada disparo |
| VERBA | orçamento por canal |
| LIVES | datas, horários e links da sala de cada live |
| MATERIAIS | materiais entregues (link do Drive) |
| NÚMEROS | números de envio e da equipe (só o final) |
| METAS | metas de inscritos, grupo, entregas |
| REVISÃO | aprovação das peças |

Status só destes: PROGRAMADO, AGENDADO, TESTE OK, ENVIADO, NÃO ENVIADO, CANCELADO (no planejamento: REVISÃO, PENDENTE, APROVADO).

### 2. Planilha de LEADS / inscritos (obrigatória)

A que recebe as inscrições (formulário, checkout, página). O sistema só **lê**. Precisa de: nome, telefone, e-mail, data e hora da inscrição, origem/UTM. Mandar o ID e o nome da aba. Acesso restrito (tem dado pessoal).

### 3. Links e IDs das ferramentas

| Item | O que mandar |
|---|---|
| Tag do evento | ex.: `ht34-2026-12` (vai em todo template, lista, automação e link) |
| Infobip | número remetente e os templates já em **Utilidade**, com o código `api-NN` de cada peça |
| ActiveCampaign | conta, lista do evento, automações (confirmação e onboarding), prefixo das campanhas |
| SendFlow | campanha do evento (criada pelo [[mensageria/criar-grupos-sendflow]]), link de entrada |
| Switchy | **um link por peça** com slug camuflado e sufixo do canal (-g, -ap, -e, -s). Sem Switchy o painel não conta clique |
| Links da live | sala (inscrito) e página (não inscrito) de cada dia |
| Drive | pasta do evento › 01.4 DISPAROS › 01.4.2 MENSAGERIA (copies e artes; a coluna COPY só aceita link do Drive) |
| Marca | logo, cores e fonte do evento |

### 4. Pessoas

Quem entra no painel e com qual papel (administrador, aprova, só vê), e as 2 pessoas da aprovação.

Com os itens 1 a 4 prontos e os IDs anotados no README do projeto, siga o passo a passo acima.

## Desde 26/11: projeto novo na mesma tela (modelo: HT34)

A tela é uma só (`tela.html` do Seminário). Projeto novo não copia a tela: ganha uma entrada em `PJS` (datas, fases, logo, cores, sufixo do fluxo de dados), uma tabela própria no n8n e um fluxo de dados próprio que roda o mesmo `agrega.js` sobre ela. Passo a passo e scripts em `projetos/grupo-participa/prof-marcio/holding-total-2026-12/painel/` (`plano.py`, `sobe_ht34.py`, `patch_tela.py`, `patch_tela2.py`, `cores_ht.py`). Depois de mexer na tela, rode `sobe_painel.py` do Seminário (ele sobe a tela única).
