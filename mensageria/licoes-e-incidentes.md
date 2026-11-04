---
tipo: referencia
dominio: mensageria
dono: Marcos Paulo
status: rascunho
atualizado: 2026-10-23
---

# Lições, incidentes e segurança da mensageria

Volta para [[mensageria/CONTEXT]]. Regras que vieram destes incidentes: [[mensageria/fluxo-de-disparo]], [[mensageria/template-utility]] e [[mensageria/n8n-mensageria]].

**Origem:** Livro de Mensageria, skills e relatório de segurança do repositório `jotacraq/segundo-cerebro-ias` (lidos em 19/10/2026). Os incidentes são do **time do João Pedro e do Grupo Participa**, não do Marcos Paulo. Ficam aqui para não repetir o erro.

## Incidentes que custaram caro

| Data | O que aconteceu | Regra que nasceu |
|---|---|---|
| 16/10 | A API da Infobip ignorou o horário agendado: 383 mensagens "ao vivo" saíram 28 minutos antes (cerca de 168 entregues, 144 não entregues) | Provar o agendamento com 1 destinatário antes do volume |
| 18/08 | Lembrete cobrado como Marketing: R$ 2.062 a mais | Lembrete assume Marketing e o custo é avisado antes |
| 13/10 | Legenda quebrada em 36 grupos (cerca de 16 mil pessoas) | Testar no grupo de teste pelo próprio SendFlow e só enviar após o ok |
| 14/10 | Carimbo da campanha interna na arte, enviado a 8 grupos | Ler a imagem final antes de hospedar |
| 17 a 18/10 | Formulário quebrado por cerca de 2 dias: 58 leads perdidos | Teste de ponta a ponta no dia do disparo |
| 08/10 | Rajada de webhooks do ActiveCampaign derrubou o Supabase principal | Fila entre o webhook e o banco |
| 13/10 | Webhook do Unnichat respondia "Success", mas o telefone não chegava: 67 leads perdidos | Status HTTP não prova entrega |
| 18/10 | Templates pausados depois de cerca de 7 mil envios: lotes 4 a 6 não saíram | Acompanhar `FIRST_PAUSED` e ter template de reserva |
| 18/10 | Sem saldo aprovado na Infobip, o disparo foi desviado ao Unnichat | Conferir saldo antes de volume |
| jul | Uma chamada do `analyze-groups` do SendFlow tirou a conta de grupos | Nunca rodar `analyze-groups` |
| 31/07 | Trocar o grupo ativo derrubou o ingresso: cerca de 440 leads perdidos | Conferir a coorte do dia após toda troca |

Resultado de 18/10 (base semanal): 21.636 envios, 10 entradas no grupo e R$ 1.589 gastos, cerca de R$ 159 por entrada.

**Do próprio Marcos Paulo:** os incidentes do ATM do Prof. Marcio (19 a 23/10/2026), com a regra de cada um, estão em [[projetos/grupo-participa/prof-marcio/atm-2026-10/fechamento|Fechamento do ATM Marcio]], seção 4.

## Regras de operação que se repetem

- **Teste em produção trava o efeito externo** (e-mail, WhatsApp), não só a linha do banco. Sete e-mails reais já foram enviados a cliente num teste.
- **"Verde" não é prova.** Status 200 e "enviado" não provam entrega. Conferir o relatório.
- **Conferir o contador** antes de confirmar um envio ("Será enviado para um total de N"). Um broadcast sem filtro vai para a base inteira.
- Pergunta de sim ou não se responde primeiro. Ação paralela não pedida só com aviso.
- **A rotina de lições:** erro corrigido vira uma linha com a regra, a prova e a fonte. O que se repete ganha 🔁 e sobe de posição.

## Segurança

- **Credencial não entra no repositório nem no chat.** No time do João Pedro, chaves coladas em conversa já levaram a rotação de service_role do Supabase, da chave do Resend, da Infobip e do n8n.
- Webhooks sem segredo aceitam qualquer chamada. Novos nascem com segredo no cabeçalho.
- Cofre cifrado (age) com um único destinatário é ponto único de falha.
- Scripts com **IP de servidor e login `root`** versionados são mapa de ataque. Não copiar.
- Dado de lead (telefone, e-mail) não vai para repositório, nem em campanha.
- Varredura de segredo antes do commit com barreira que o desenvolvedor **não** consiga desligar sem registro.
- **Neste Mac:** chaves da Infobip e do n8n estão em `~/.config/`, com permissão só do usuário, fora do git. Foram coladas no chat em 19/10/2026: rotacionar depois da configuração.

## Para decidir (⚖️ em aberto nas fontes)

Chave do cruzamento de público (telefone ou e-mail), "jamais Marketing" ou "Marketing na última mensagem do dia", botão de resposta rápida no Unnichat, tom de voz de template e de grupo, onde mora o log central e a base de cobrança da Infobip. (Agendamento pela API da Infobip e botão na Infobip já foram esclarecidos em 19/10.)
