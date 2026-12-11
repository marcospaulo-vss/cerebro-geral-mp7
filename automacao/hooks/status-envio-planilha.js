#!/usr/bin/env node
// Gatilho global (todos os projetos): depois de qualquer ação de envio ou agendamento de mensagem,
// obriga o Claude a atualizar na hora a planilha de mensageria do evento (status AGENDADO/ENVIADO/CANCELADO/NÃO ENVIADO).
// Regra do Marcos Paulo (18/11/2026): "o meu maior gargalo é saber se a mensagem saiu ou não".
// Instalado em <perfil>/hooks/status-envio-planilha.js e registrado no settings.json do perfil (PostToolUse).
let raw = '';
process.stdin.on('data', (c) => (raw += c));
process.stdin.on('end', () => {
  let ev = {};
  try { ev = JSON.parse(raw); } catch { process.exit(0); }
  const tool = ev.tool_name || '';
  const inp = ev.tool_input || {};
  const cmd = String(inp.command || '');

  let acao = '';
  if (tool === 'Bash') {
    const envio = /(envia|dispara|disparo|agenda|manda)[-_a-z0-9]*\.(py|sh|js)\b[^|;&]*(--envio|--teste|--agendar|\buma\b)?/i;
    const api = /(\/whatsapp\/1\/message|\/messages-api\/1\/messages|campaign_(create|send)|api_action=campaign|\/broadcasts\b|sendflow.*(send|schedule))/i;
    const agendaMac = /(nohup|caffeinate|launchctl|\bat\b\s+\d).*(agenda|envia|dispara)/i;
    if (envio.test(cmd) || api.test(cmd) || agendaMac.test(cmd)) {
      if (/--contar|--status|--dry|--help/.test(cmd) && !/--envio|--teste/.test(cmd)) process.exit(0);
      acao = 'comando de envio/agendamento no terminal';
    }
  } else if (/^mcp__/.test(tool)) {
    const t = tool.toLowerCase();
    const sf = /sendflow/.test(t) && /(send-|create-broadcast|update-broadcast|delete-broadcast|cancel-actions|pause-actions|resume-actions|delete-actions|edit-action-messages)/.test(t);
    const ac = /activecampaign/.test(t) && /(confirm_campaign_send|confirm_campaign_schedule|unschedule_campaign|cancel_campaign_run|send_whatsapp_template_message|create_sms_broadcast)/.test(t);
    const outros = /(unnichat|manychat).*(enviar|broadcast|send)/.test(t) || /send_whatsapp|enviar_whatsapp/.test(t);
    if (sf || ac || outros) acao = 'envio/agendamento/cancelamento por ' + tool.replace(/^mcp__/, '').split('__')[0];
  }
  if (!acao) process.exit(0);

  const msg = 'REGRA DO MARCOS PAULO (todos os projetos): acabou de acontecer um ' + acao + '. ' +
    'ANTES de responder, atualize AGORA a planilha de mensageria do evento na linha da peça (aba API, E-MAIL, GRUPO, SMS ou LIGAÇÃO): ' +
    'STATUS (AGENDADO com dia/hora, ENVIADO, TESTE OK, CANCELADO ou NÃO ENVIADO com o motivo), HORÁRIO REAL, aceitos/enviados e teste. ' +
    'Se a linha não existe, crie. Registre também no notas.md do projeto. Se não souber qual planilha, pergunte. ' +
    'Na resposta, diga em uma linha que a planilha foi atualizada (aba e linha).';
  process.stdout.write(JSON.stringify({ hookSpecificOutput: { hookEventName: 'PostToolUse', additionalContext: msg }, systemMessage: 'Planilha: atualizar status do envio agora.' }));
});
