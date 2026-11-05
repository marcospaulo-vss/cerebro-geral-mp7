---
tipo: estudo
atualizado: 2026-11-05
---

# Janela de 24h: mensagem normal no lugar de template

Volta para [[mensageria/CONTEXT]]. Preços e regras gerais: [[mensageria/dossie-whatsapp-meta-unnichat]].

## Regra

- Cada mensagem do lead abre ou renova 24h. Dentro delas vale mensagem normal (texto, imagem, vídeo, botões). Fora, só template; o envio volta com erro 131047.
- Abre a janela: texto digitado, resposta rápida, reação, áudio. Clique em botão de link não abre, porque nada volta para o WhatsApp.
- Sem limite de envio: o limite de mensagens só conta o que sai fora da janela.

## Custo

- Desde 01/10/2026 a Meta cobra a mensagem normal, com 1.000 grátis por mês por número, depois no valor de Utilidade (R$ 0,035 no Brasil, segundo BSPs). Utilidade dentro da janela também passou a ser cobrada.
- O PB paga R$ 0,0816 por entregue na Infobip. A diferença de R$ 0,0466 para a tarifa da Meta pode valer também para mensagem normal: falta medir.
- Economia máxima da cota grátis: cerca de R$ 80 por mês por número. O ganho não é custo.

## O que se ganha

Sem aprovação da Meta, sem risco de virar Marketing, copy com urgência, troca de link na hora, botão de link direto e sequência de mensagens.

## Tamanho real no PB (medido em 05/11)

Da Live 4, com cerca de 15,3 mil por envio, em quase 24 h: 202 mensagens recebidas no 2976, de 170 pessoas (1,1% da base). Tirando 41 SAIR e respostas automáticas de outras empresas, cerca de 120 pessoas. Os templates atuais têm botão de link, por isso quase ninguém abre a janela.

## Como abrir mais janelas

1. Botão de resposta rápida no template da manhã ("Quero o link da live"), molde que já passou como Utilidade: ver [[template-utility]].
2. Quem tocar recebe mensagem normal com o link, e as de falta 1 hora e ao vivo do mesmo dia.
3. A mensagem das 19h30 traz botão de resposta rápida ("Quero o link de amanhã"): quem tocar segue com janela até a live seguinte.
4. Quem não tocar segue no template.

Referência de tamanho: cliques em link de 2% a 5% nos avisos e 12,8% no ao vivo da Live 4. Taxa de resposta rápida ainda não medida no PB.

Anúncio Click-to-WhatsApp abre janela grátis (até 7 dias, segundo a Meta), só para quem entra pelo anúncio.

## O que falta para rodar

- [ ] Registrar toda mensagem recebida no 2976 em tabela do n8n. Hoje o fluxo de botões descarta o que não começa com `PB_`.
- [ ] Separar a lista no minuto do envio: janela aberta recebe mensagem normal, o resto recebe template, e erro 131047 cai para template.
- [ ] Medir o preço real: uma mensagem normal e um template no 1203, com o outro número parado, lendo o saldo antes e depois.
- [ ] Manter SAIR e filtrar respostas automáticas de outras empresas.

## Riscos

Mensagem normal em excesso gera bloqueio e derruba a qualidade do número. Janela é por pessoa: conferir a hora da última mensagem na hora do envio, nunca antes.
