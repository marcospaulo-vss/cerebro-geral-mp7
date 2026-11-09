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
  const ehEnvioMcp = /^mcp__.*(sendflow|send_flow).*__send-|^mcp__.*activecampaign.*(confirm_campaign_send|confirm_campaign_schedule|send-a-whatsapp)|^mcp__unnichat.*__(send-|activate-automation)/i.test(tool);
  const ehEnvioBash = tool === 'Bash' && /(envia-[\w-]+\.py[^\n]*--envio|agenda-[\w-]+\.py|\/whatsapp\/1\/message\/template)/.test(cmd);
  if (!ehEnvioMcp && !ehEnvioBash) return;
  const aviso = [
    'GATILHO DA PLANILHA: acabou de sair ou de ser agendado um envio.',
    'Agora, antes de responder, atualize a planilha de mensageria do evento (PB: 1lE29JOLNUyfqk8FaZxGtcQYPtm0UeTOoqnUZajB916M; confirme o evento se houver dúvida)',
    'pela ponte (automacao/planilha-local/planilha.py): na aba do canal (API, GRUPO, E-MAIL, LIGAÇÃO), a linha da peça com HORÁRIO REAL, TESTE, STATUS',
    '(AGENDADO ou ENVIADO), números (aceitos/enviados, entregues, lidos) e observação; se a peça não tiver linha, crie.',
    'Registre também na aba NOTAS e no notas.md do projeto. Métricas que chegam depois (entregues, leitura) atualize quando conferir de novo.',
    'Se o envio falhou ou saiu parcial, marque isso na planilha e avise o Marcos Paulo.',
  ].join(' ');
  process.stdout.write(JSON.stringify({ hookSpecificOutput: { hookEventName: 'PostToolUse', additionalContext: aviso } }));
});
