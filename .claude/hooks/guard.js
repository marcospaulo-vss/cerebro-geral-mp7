#!/usr/bin/env node
// Trava do cérebro MP7 (PreToolUse). Lê o JSON do evento no stdin.
// Sai com 2 e escreve o motivo no stderr para bloquear a ação.
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const input = JSON.parse(fs.readFileSync(0, 'utf8') || '{}');
const tool = input.tool_name || '';
const ti = input.tool_input || {};
const raiz = path.resolve(process.env.CLAUDE_PROJECT_DIR || input.cwd || process.cwd());

function bloquear(motivo) {
  process.stderr.write('BLOQUEADO pela trava do cérebro MP7: ' + motivo + '\n');
  process.exit(2);
}

const norm = (s) => String(s || '').replace(/[\\]/g, '/');

// Texto que a ação vai gravar (Write, Edit, MultiEdit).
function textoGravado() {
  const partes = [ti.content, ti.new_string];
  if (Array.isArray(ti.edits)) ti.edits.forEach((e) => partes.push(e.new_string));
  return partes.filter(Boolean).join('\n');
}

// Caminho alvo da ferramenta, quando houver.
const alvo = norm(ti.file_path || ti.path || ti.notebook_path || '');
const comando = norm(ti.command || '');

// 1. empresa/ só com a branch marcos-paulo (ler ou gravar).
const mencionaEmpresa = /(^|\/)empresa(\/|$)/.test(alvo) || /(^|[\s"'=])(\.\/)?empresa(\/|[\s"']|$)/.test(comando) || /-C\s+\S*empresa/.test(comando);
if (mencionaEmpresa) {
  const pasta = path.join(raiz, 'empresa');
  if (fs.existsSync(path.join(pasta, '.git'))) {
    let ramo = '';
    try {
      ramo = execFileSync('git', ['-C', pasta, 'branch', '--show-current'], { encoding: 'utf8' }).trim();
    } catch (e) {
      bloquear('não consegui conferir a branch de empresa/. Confira com: git -C empresa branch --show-current');
    }
    if (ramo !== 'marcos-paulo') {
      bloquear('empresa/ está na branch "' + ramo + '" e tem que ser "marcos-paulo". Troque de branch antes de ler ou gravar lá.');
    }
  } else if (/^(Write|Edit|MultiEdit)$/.test(tool)) {
    bloquear('empresa/ não existe neste computador. Não crie arquivos lá: ela é o clone do gp-operacoes.');
  }
}

// 2. Gravação: credencial e dado de lead nunca entram nos arquivos.
if (/^(Write|Edit|MultiEdit)$/.test(tool)) {
  const texto = textoGravado();
  const credenciais = [
    [/\bgh[pousr]_[A-Za-z0-9]{30,}/, 'token do GitHub'],
    [/\bsk-[A-Za-z0-9_-]{20,}/, 'chave de API (sk-...)'],
    [/\bxox[abprs]-[A-Za-z0-9-]{10,}/, 'token do Slack'],
    [/\bAKIA[0-9A-Z]{16}\b/, 'chave da AWS'],
    [/\bBearer\s+[A-Za-z0-9._~+\/=-]{24,}/, 'cabeçalho Bearer com token'],
    [/-----BEGIN [A-Z ]*PRIVATE KEY-----/, 'chave privada'],
    [/\b(senha|password|passwd|token|secret|api[_-]?key)\s*[:=]\s*["']?[A-Za-z0-9._\/+=-]{12,}/i, 'senha ou token em texto puro'],
  ];
  for (const [rx, nome] of credenciais) {
    if (rx.test(texto)) bloquear('o texto a gravar tem ' + nome + '. Credencial fica em .env ou nos conectores, nunca em arquivo desta pasta.');
  }
  const dadosDeLead = [
    [/\b\d{3}\.\d{3}\.\d{3}-\d{2}\b/, 'CPF'],
    [/(?<!\d)(\+?55\s?)?\(?\d{2}\)?\s?9\d{4}[-\s]?\d{4}(?!\d)/, 'telefone de celular'],
  ];
  const ehModelo = /(_modelo|\.env\.exemplo|\/\.claude\/hooks\/)/.test(alvo);
  if (!ehModelo) {
    for (const [rx, nome] of dadosDeLead) {
      if (rx.test(texto)) bloquear('o texto a gravar parece ter ' + nome + '. Dado de lead fica no CRM e não entra nestas pastas. Se for um exemplo, troque por um valor fictício sem formato real.');
    }
  }
}

// 3. Bash: nunca executar o que veio dentro de um curso.
if (tool === 'Bash') {
  const interpretador = /(^|[;&|]\s*)(bash|sh|zsh|node|python3?|pwsh|powershell|ruby|perl|source|\.)\s+\S*cursos\/[^ ]*material\//;
  const direto = /(^|[;&|]\s*)\.?\/?\S*cursos\/[^ ]*material\/\S+\.(sh|ps1|js|py|bat|cmd|exe)\b/;
  if (interpretador.test(comando) || direto.test(comando)) {
    bloquear('não se executa nada que veio dentro de um curso (cursos/*/material/). Leia o arquivo primeiro e rode só o que você conferiu.');
  }
}

process.exit(0);
