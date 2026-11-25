#!/usr/bin/env node
// Gatilho do cérebro MP7 (UserPromptSubmit), pedido do Marcos Paulo em 25/11/2026:
// "sempre que eu te pedir alguma coisa que vai ser enviado, precisa estar na planilha".
// Antes: lembra o caminho da peça quando o pedido fala de copy ou disparo. O depois é do envio-planilha.js.
let raw = '';
process.stdin.on('data', (c) => (raw += c));
process.stdin.on('end', () => {
  let d = {};
  try { d = JSON.parse(raw || '{}'); } catch { return; }
  const t = String(d.prompt || '');
  if (/^\s*<?(task-notification|system-reminder|cross-session)/i.test(t) || /\[SYSTEM NOTIFICATION/.test(t)) return;
  const peca = /\b(c[oó]p(y|ia|ias|ies)|e-?mails?|apis?|sms|template|mensage(m|ns)|disparos?|r[eé]gua|liga[cç][aã]o|grupos?)\b/i;
  const acao = /\b(mont\w*|cri\w+|escrev\w*|fa[cçz]\w*|envi\w+|mand\w+|dispar\w+|agend\w+|program\w+|test\w+|cancel\w+|paus\w+)\b/i;
  if (!peca.test(t) || !acao.test(t)) return;
  const msg = [
    'GATILHO DO ENVIO (pedido do Marcos Paulo, 25/11): se este pedido cria ou muda uma peça que vai ser enviada, faça sem ele repetir:',
    '1) linha na planilha de MENSAGERIA do evento (aba do canal) com dia, hora, público, link da copy no Drive, arte, status e código api-NN/email-NN;',
    '2) copy com a fala do especialista, UM motivo (o que o tema muda na vida da pessoa) e UMA ação (comentar na live, reagir);',
    '3) só inscritos, se for live; nada sai sem prévia e ordem explícita;',
    '4) depois do envio: status e números na linha, CSV de quem recebeu (nome, e-mail, número, recebeu, dia, tema; fora do git; no sem-07: pecas/fonte/recebidos.py), aba NOTAS, notas.md e GitHub.',
    'Se for só pergunta, ignore.',
  ].join(' ');
  process.stdout.write(JSON.stringify({ hookSpecificOutput: { hookEventName: 'UserPromptSubmit', additionalContext: msg } }));
});
