---
tipo: referencia
atualizado: 2026-12-15
---

# Telas

A página abre numa tela de projetos (2 cartões grandes no centro, antigos pequenos no canto). Só o Seminário tem painel ligado. Dentro do projeto, menu à esquerda com 15 abas. Identidade do Seminário: #ff7400, #612c00, #141b22, #f1f1f0, fonte Neuetra; sombra laranja, pouca leitura, muita interação. Tudo que é clicável ganha contorno e brilho laranja ao passar o mouse.

| Aba | O que mostra | Fonte |
|---|---|---|
| **Visão geral** | Topo: anel de dias para o 1º encontro, faixa de dias clicável (abre o horário e o que fazer no dia) e a próxima live. Linha de avisos (abre a lista numa janela; cada aviso tem "Já vi" e "Marcar como resolvido" com o que foi feito, e o botão "Ver histórico de avisos" abre o histórico em janela própria; a linha do topo só conta os abertos). Histórico de envios (cada envio abre a peça na aba do canal; feitos, agendados e pendentes; filtro hoje, ontem, 7 dias ou um dia; por canal; só disparos, nunca automação). Caminho do lead (inscrição, API, leitura, botão, grupo) com os números de baixo centralizados. Gráfico acumulado de inscrições e entradas. Acontecendo agora: aba Tudo com cada lead em colunas Inscrição, API, E-mail e Grupo (linha cheia = fez, tracejada = não fez); abas Inscrições, API, E-mail e Grupo. Saúde do sistema (inscrições, planilha, API, e-mail, grupos, link do grupo). Inscrições, API, E-mail e Grupos abrem a lista completa em formato de planilha (só nome e horas), com busca por nome e filtros; o e-mail mostra cada e-mail enviado e a confirmação pessoa por pessoa. Resumo de API, e-mail e grupos. Disparos programados por fase | todas |
| **Aprovação** | canal em cima, fases à esquerda, fluxograma à direita; prévia, aprovar, ajuste, reprovar, cancelar, observação. Peça ENVIADA continua visível | tabela Revisao + planilha |
| **API** | Fluxo (nós: gatilho, template, botões), Disparos (A/B/C), Número e templates | Infobip + planilha |
| **E-mail** | Onboarding (fluxo vertical 653 e 654 com o assunto que está **no ar** no AC; versão nova só na Aprovação), Disparos, Números por e-mail com último envio | AC + planilha |
| **Grupos** | Mensagens e Ver o grupo no visual do WhatsApp para computador (balões, data, ✓✓, troca de nome e descrição como aviso do sistema, "Somente administradores podem enviar mensagens"), só o grupo que o link abre; Disparos; Métricas; Números e links; administradores | SendFlow + planilha GRUPO |
| **Ligação / SMS** | disparos dos canais, no mesmo modelo | planilha |
| **Agenda** | calendário e diário de disparos | planilha |
| **Verba** | já gastou, agendado, vai gastar, sobra (CONFIG), simulador | planilha VERBA/CONFIG + Infobip |
| **Análise** | comparação por envio; motivo provável é hipótese (só A/B confirma) | Infobip + setembro.json |
| **Métricas** | dia em 4 linhas, meta e ritmo, inscritos dentro e fora do grupo, custo por resultado | todas |
| **Materiais / Conteúdo** | roteiros, pauta, encontros, oferta, prazos | planilha MATERIAIS + roteiros |
| **Pessoas** | quem tem acesso, papel, último acesso | tabela acesso |
| **Atualização** | de quanto em quanto tempo cada dado chega, resposta do servidor | medição da tela |

**HT34 (Holding Total), desde 15/12 (v18):** menu enxuto com 6 abas. Visão geral (enviados e não saídos de hoje, gasto e agendado, ativação dos compradores, por canal, histórico de envios, próximos envios), Ativação, Disparos (Grupo · API · E-mail: peças da planilha por dia, com situação, números, custo, motivo e links), Automações (API: recuperação e pós-compra + fluxograma; E-mail: ActiveCampaign), Agenda e Verba (gasto, agendado, livre, métricas dos envios por canal, cada gasto da API). Disparo e automação ficam separados. A tabela acima é a do Seminário.

## Gosto do Marcos Paulo (vale para projetos novos)

- Fluxo e caminho, nunca árvore de pastas. Estações à esquerda e fluxograma à direita em toda aba com fases.
- Visual limpo: sem número que ele já sabe (ex.: inscritos por dia até o evento), sem bloco grande de aviso; avisos em uma linha que abre.
- Histórico é de **disparo** (API, e-mail, grupo, SMS), não de automação.
- Grupo tem que parecer o WhatsApp de verdade.
- Insight pronto ("faça isso") sempre com o motivo.
