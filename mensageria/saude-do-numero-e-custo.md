---
tipo: referencia
dominio: mensageria
dono: Marcos Paulo
status: rascunho
atualizado: 2026-10-19
---

# Saúde do número, custo e registro

Volta para [[mensageria/CONTEXT]]. Números da conta: [[mensageria/infobip-operacao]]. Preço e termo da Meta: [[mensageria/dossie-whatsapp-meta-unnichat]].

**Origem:** Livro de Mensageria, seções 8 e 9 e tabela de benchmarks, do repositório `jotacraq/segundo-cerebro-ias` (lido em 19/10/2026). Amostras pequenas: são referência, **não garantia**. Cada número tem data e contexto na fonte.

## Saúde do número

- **Qualidade vem antes do volume.** Número verde a mil por dia vale mais que vermelho tentando dez mil. Amarelou, reduzir. ✅
- **Tiers:** mil, dez mil, cem mil e ilimitado de contatos por dia. Sobem com qualidade verde e uso do limite. A Meta mede limite e qualidade no nível do **portfólio**: uma campanha ruim afeta todos os números (ver dossiê).
- **Aquecimento de número novo:** dias 1 a 3 com 20 a 50 mensagens para quem responde; semana 1 de 50 a 100 por dia; semana 2 de 100 a 300; semana 3 de 300 a mil, se verde.
- **O que queima o número:** falta de opt-in, bloqueios e denúncias, volume alto em número frio, mensagem idêntica em massa, frequência alta, link suspeito, ignorar opt-out e ferramenta não oficial.
- Repetir Marketing no mesmo dia piora a entrega.
- Ter número reserva aquecido e operar abaixo do tier. Número compartilhado anda devagar.
- **Taxa de resposta é o indicador principal.** Bloqueio, denúncia e opt-out são os contra-indicadores. Meta do operador: entrega acima de 95% e qualidade sempre verde.
- Durante o envio, bloqueio subindo, parar.

## Custo (referência)

| Item | Valor | Contexto |
|---|---|---|
| Utility pela Infobip | R$ 0,08 | Log central, 15/10 |
| Marketing pela Infobip | cerca de R$ 0,49 | idem |
| Utility pelo Unnichat | cerca de R$ 0,05 por entregue | idem |
| Marketing pelo Unnichat | cerca de R$ 0,31 por entregue | idem |
| E-mail e grupos | R$ 0 por mensagem | idem |
| SMS (LigueLead) | R$ 0,07 por disparado | 17/08 |
| 150 mil pela Infobip | R$ 12 mil (Utility) ou R$ 74 mil (Marketing) | previsão de 15/10 |

- **Estimar o custo antes** de disparar e registrar o real depois. O custo real só está no painel da Meta ou em `pricing_analytics`.
- **O custo que falta na planilha está sempre em outra WABA.** Duas diferenças de R$ 1.907 e R$ 3.870 ficaram invisíveis por isso.
- Deduplicar custo por (template, dia) quando dois fornecedores relatam o mesmo tráfego.
- ⚖️ Base de cobrança da Infobip: por entregue ou por enviada. Em aberto. Faixa de 4,5% entre os dois no CNHF.
- Métrica que a API não devolve fica `n/d`, nunca zero. A Meta não devolve falha e a Infobip não devolve clique.

## Benchmarks medidos (outubro de 2026)

| Medida | Valor |
|---|---|
| Entrega de Utility, Unnichat | 88% |
| Entrega de Marketing, mesmo dia | 79%, depois 69% (falha de 8% e 16%) |
| Entrega de Utility com foto, base antiga | 84 a 95% |
| Infobip, convite de 698 aceitos | 564 entregues (81%), 49 na blocklist |
| Clique no botão do convite | 18% em "Prosseguir" |
| E-mail, 1ª hora | 664 enviados, 6 aberturas e 1 clique |
| Conversão clique para entrada no grupo | 39% de advogados, 49% de contadores, 72% de outros |
| Aprovação Utility na Infobip | 5 de 6 versões em cerca de 6 min |
| Janela de 24 h aberta no fim de uma live | 338 de cerca de 7 mil contatos |

## Registro de cada disparo

- Todo disparo vai para o **log central** com custo real ou marcado "(estimado)", e para o hub da campanha.
- O texto registrado é o **realmente enviado**: a copy da planilha é intenção.
- Depois de cada envio: métricas, "Fonte" e "Atualizado em", e regravar em **D+1**.
- ⚖️ Onde mora o log central: área de mensageria do sistema v2 ou planilha Google. Em aberto.
- Medir por canal, mensagem e turma, com link com UTM. Em 2025 as UTMs vieram vazias ou de teste e não houve conversão por mensagem.
