---
tipo: nota
curso: claude-code-architect
tema: padrão Ultron, interface que só enfileira, runner com claude -p e skill, prévia confirm=false e confirmação humana, nasce pausado, orçamento dito antes, dado deduzido só grava depois de confirmado, ID de processo, bugs consolidados com logs, o que não copiar
fonte: gravações F06, F07, F12, F13, F15, F22, F23, F24, F27, F28 (relatórios lidos em 2026-10-20)
atualizado: 2026-10-20
---

# 11. Operação autônoma e gate humano

O "Ultron" é o assistente do Bruno: uma interface de voz e painel que pede a times de agentes para criar e analisar campanhas. A promessa de "agência que trabalha sozinha 24/7" é marketing (duvidoso). O que vale é o desenho das travas: a interface não executa, toda escrita passa por prévia e confirmação, e o que gasta nasce pausado. Onde está o resto:

- O caso de tráfego (Meta e Google Ads, campanha em pausa, gate financeiro, cron): [[cerebros_referencias/Bruno_Bracaioli/frameworks/07-meta-team-agents-trafego]].
- Política de trava em ação com efeito real e conselhos a não adotar: [[cerebros_referencias/Bruno_Bracaioli/frameworks/09-seguranca-e-limites]].
- Tools de MCP de escrita, leitura antes de escrita e descrição da tool: [[cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp]].
- Skill que nasce de execução validada: [[cerebros_referencias/Bruno_Bracaioli/frameworks/03-skills-superpoderes]].
- O equivalente na Mensageria (prévia antes do disparo): [[cerebros_referencias/Bruno_Bracaioli/frameworks/10-mensageria-meta-e-whatsapp]].

## O que é

- **Três camadas (F07, F19, F28).** Interface (voz e painel, "só uma interface"), orquestração (function calling e fila de jobs com status no banco) e execução (Claude Code numa VM rodando `claude -p "/skill-do-cliente"` com o MCP da plataforma).

```text
Voz ou painel -> LLM do front com tools (function calling)
  -> requisição para o runner -> fila de jobs (status no banco)
     -> claude -p "/skill-campanha-cliente-X"  (skill + MCP)
        -> campanha criada PAUSADA -> status volta ao painel -> humano ativa
```
(reconstruído da fala de F28, conferir na documentação atual)

- **A interface só enfileira (F28).** O assistente do front não tem ferramenta de leitura de dados nem executa: só chama a função que põe o pedido na fila. A análise é outra skill e outra fila. Menor privilégio aplicado à interface.
- **Prévia e confirmação na própria tool (F07, F15).** A mesma ferramenta de escrita é chamada primeiro com `confirm=false` e devolve tudo que vai acontecer (nome, conta, orçamento); o humano confirma; só então vem a chamada com `confirm=true`. Leitura é livre. É a confirmação desenhada dentro da ferramenta, não só a permissão `ask` do Claude Code.
- **Nasce pausado (F06, F13, F17, F22, F24, F25).** "Ação com dinheiro nasce pausada": a campanha é criada sem gasto e a ativação é um passo separado e manual.
- **Orçamento dito antes (F13, F28).** O assistente resume cliente, tipo, status e orçamento e pede "o sinal" antes de criar.
- **Dado deduzido pela IA só grava depois de confirmado (F27).** O classificador do modo automático barrou uma escrita baseada em dado que o Claude tinha inferido e exigiu confirmação. Regra que fica: o que a IA deduziu (página, pixel, conta, valor) é proposta até o humano confirmar.
- **Ler de ponta a ponta antes de escrever (F27).** Em conta nova, listar páginas, pixels e campanhas antes de qualquer criação, e gravar o cadastro do cliente uma vez.
- **ID do processo (F06, F13).** Cada pedido enfileirado devolve um ID para consultar o andamento, e o orquestrador avisa término ou erro explicado.
- **O agente avisa quando o fluxo não é atômico (F15).** Se a criação tem várias etapas que podem falhar no meio, o agente diz antes.
- **Consolidar bugs com logs (F14, F15).** Depois de uma sessão de uso real, pedir "consolide os bugs com logs completos", salvar em `docs/bugs/<sistema>.md` e corrigir na oficina (Claude Code). "No logs, no crime": toda execução de skill ou agente grava log (F14).
- **Rota de cada cliente novo (F28).** Sessão local, erro e ajuste, skill, deploy no runner, função no front.

## Quando usar

- Qualquer automação que escreve, envia, publica ou gasta: o desenho prévia, confirmação, pausado e ID vale mesmo sem voz e sem VM.
- Rotina agendada que só lê e relata: dispensa confirmação, mas mantém ID, log e aviso de falha.
- Ao avaliar ferramenta ou fornecedor de automação: perguntar onde fica a confirmação humana e o que nasce pausado.

## Passo a passo: desenhar uma ação com gate humano

1. **Separar leitura de escrita.** Leitura livre; cada escrita é uma tool própria.
2. **Prévia.** A tool de escrita aceita um modo prévia que devolve o que vai acontecer, com valores e destinatários, sem efeito.
3. **Confirmação escrita.** O humano lê a prévia e confirma por texto. Dado que a IA deduziu é mostrado como dedução.
4. **Execução em estado seguro.** O que gasta ou publica nasce pausado ou em rascunho; ativar é outro passo.
5. **Orçamento e teto.** Valor vem de fonte confirmada, nunca da IA; teto por execução e por dia.
6. **ID e log.** Cada execução gera ID consultável e log sem dado pessoal.
7. **Revisão de falhas.** Ao fim do ciclo, bugs consolidados com logs viram correção e, quando o caminho funciona, skill.

## Erros comuns

- Dar à interface poder de ler dados ou executar direto (F28 mostra o contrário).
- Tratar "o modelo entendeu" como confirmação: ele repetiu "pode confirmar" mais de dez vezes até a voz pegar (F28).
- Aceitar o orçamento que a IA deduziu ("até 50 por dia", entendido pela voz, F28).
- Tirar o "cria pausado" no prompt para ficar "todo automático" (ele sugere isso em F24).
- Repetir a tentativa sem teto: o modelo tentou subir o orçamento sozinho oito vezes (F15).
- Testar direto em produção (F28).

## Uso no cérebro do Marcos / Comercial

- **Já existe:** o MCP `comercial` só envia WhatsApp e grava no CRM depois de mostrar o texto e ter o sim, uma mensagem por vez; agentes `comercial-*` só preparam; o fluxo de revisão antes da Infobip manda imagens e copies para aprovação e só sobe depois.
- **Espelho do padrão no Comercial:** prévia é a proposta de resposta ou de campos; "nasce pausado" é o rascunho de régua ou campanha de e-mail; ID e log são o registro do disparo.
- **Propostas (não aplicadas):**
  - Campos que a IA deduz de uma conversa (perfil, objeção, produto) ficam marcados como sugestão até o Marcos confirmar, como já faz `comercial_sugerir_campos`.
  - Ritual de fim de semana na Mensageria: "consolide os problemas do disparo com os logs" em [[mensageria/licoes-e-incidentes]], sem dado de lead.
  - Qualquer runner futuro só de leitura e relatório; escrita fica com o Marcos.

## Não adotar

- **Sessão do Claude logada com assinatura numa VM como base de produção** (F27, F28): expira sem aviso e põe token de alto poder fora da máquina. Para produção, API key ou Agent SDK (ver 07 e 09).
- **"Always allow" e "Yes, don't ask again" nas tools que criam, gastam ou enviam** (F09, F12, F13, F15, F21, F22).
- **Confirmar orçamento ou envio por voz**: reconhecimento falho; envio real só com confirmação escrita (F28).
- **Agente 24/7 que dispara mensagem ou mexe no CRM sem aprovação** (F06, F07, F19).
- **Agente que configura DNS, subdomínio e cria campanha com orçamento sem `ask` e sem teto** (F07).
- **Nome e imagem de personagem com marca registrada no produto** (F28).

## Origem por aula

- F06, F07 (ID de processo, nasce pausado, orquestrador que enfileira, confirm=false e confirm=true): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/08-imersao-aquecimento-mcp-e-ads]]
- F12, F13, F14, F15 (agentes agendados, Ultron por voz, orçamento dito, no logs no crime, bugs consolidados, preview e confirmação, fluxo não atômico): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/08-imersao-aquecimento-mcp-e-ads]]
- F19, F22, F24 (arquitetura com VM e fila, campanha pausada, tirar a trava no prompt): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/09-imersao-agencia-partes-1-a-3]]
- F27, F28 (classificador barra dado inferido, ler antes de escrever, runner com claude -p e skill, interface que só enfileira, confirmação por voz): [[cerebros_referencias/Bruno_Bracaioli/notas_curso/09-imersao-agencia-partes-1-a-3]]
