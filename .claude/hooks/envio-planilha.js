#!/usr/bin/env node
// Gatilho do cérebro MP7 (PostToolUse), pedido do Marcos Paulo em 09/11/2026: "coloque um hook para sempre atualizar na planilha".
// Depois de todo envio ou agendamento (API pelos scripts envia-*/agenda-*, SendFlow, ActiveCampaign, Unnichat),
// lembra ao Claude de atualizar na hora a planilha de mensageria do evento.
let raw = '';
process.stdin.on('data', (c) => (raw += c));
process.stdin.on('end', () => {
  let d = {};
  try { d = JSON.parse(raw || '{}'); } catch { return; }
  const tool = d.tool_name || '';
  const cmd = (d.tool_input && d.tool_input.command) || '';
  const ehEnvioMcp = /^mcp__.*(sendflow|send_flow).*__(send-|cancel-actions|pause-actions|resume-actions|delete-action|edit-action-messages)|^mcp__.*activecampaign.*(confirm_campaign_send|confirm_campaign_schedule|unschedule_campaign|cancel_campaign_run|send-a-whatsapp|send_whatsapp_template|create_sms_broadcast)|^mcp__unnichat.*__(send-|activate-automation)|^mcp__manychat.*__manychat_enviar_/i.test(tool);
  const ehEnvioBash = tool === 'Bash' && /((envia|dispara|manda)[\w-]*\.py[^\n]*--(envio|teste)|agenda-[\w-]+\.py|\/whatsapp\/1\/message\/|\/messages-api\/1\/messages|api_action=campaign_(create|send)|\/broadcasts\b|\/sendapi\/actions\/send)/.test(cmd) && !/^\s*(grep|rg|cat|sed -n|head|tail)\b/.test(cmd);
  if (!ehEnvioMcp && !ehEnvioBash) return;
  const aviso = [
    'GATILHO DA PLANILHA: acabou de sair ou de ser agendado um envio.',
    'Agora, antes de responder, atualize a planilha de mensageria do evento (PB: 1lE29JOLNUyfqk8FaZxGtcQYPtm0UeTOoqnUZajB916M; sem-07: 1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE; confirme o evento se houver dúvida)',
    'pela ponte (automacao/planilha-local/planilha.py): na aba do canal (API, GRUPO, E-MAIL, LIGAÇÃO), a linha da peça com HORÁRIO REAL, TESTE, STATUS',
    '(AGENDADO, TESTE OK, ENVIADO, NÃO ENVIADO ou CANCELADO), números (aceitos/enviados, entregues, lidos) e observação; se a peça não tiver linha, crie.',
    'Gere o CSV de quem recebeu (nome, e-mail, número, recebeu, dia, tema), fora do git; no sem-07: python3 -I pecas/fonte/recebidos.py <código> "<tema>" --planilha.',
    'Registre também na aba NOTAS e no notas.md do projeto. Métricas que chegam depois (entregues, leitura) atualize quando conferir de novo.',
    'Se o envio falhou ou saiu parcial, marque isso na planilha e avise o Marcos Paulo.',
  ].join(' ');
  process.stdout.write(JSON.stringify({ hookSpecificOutput: { hookEventName: 'PostToolUse', additionalContext: aviso } }));
});
