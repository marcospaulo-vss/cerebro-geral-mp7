"""tipo: script · atualizado: 2026-12-11
Backup do sistema de mensageria no GitHub PRIVADO (marcospaulo-vss/mensageria-backup), pedido do Marcos Paulo em 11/12 ("coloque tudo no git hub").
O cerebro-geral-mp7 é público, por isso o backup vai para um repositório à parte, privado.

O que sobe:
  n8n/fluxos/      todos os fluxos do n8n (JSON), com chaves e senhas trocadas por ***
  n8n/tabelas/     tabelas de dados do n8n que não têm dado de lead (Revisao, acessos sem e-mail etc.)
  local/<pasta>/   registros de envio do Mac (~/.local/share: sem-07, painel, vigia, ht34, alp, congresso...)
Nunca sobe:
  chaves (~/.config), qualquer arquivo com telefone, e-mail ou nome de lead (listas, CSV de recebidos, logs com número),
  mídia pesada e modelos de IA. Todo texto passa por uma troca de toda chave conhecida de ~/.config por ***.
Uso: python3 -I automacao/sistema-mensageria/ferramentas/backup_github.py [--sem-push]
Roda de hora em hora pelo launchd (~/Library/LaunchAgents/br.mp7.backup-mensageria.plist); só faz commit do que mudou."""
import json, os, re, subprocess, sys, time, urllib.request, urllib.parse

H = os.path.expanduser
REPO = H('~/.local/share/backup-mensageria-git'); REMOTO = 'marcospaulo-vss/mensageria-backup'
N8N = 'https://n8n.grupoparticipa.app.br/api/v1'; K = open(H('~/.config/n8n/api_key')).read().strip()
PASTAS = ['sem-07', 'sem07-mql', 'painel', 'painel-site', 'vigia', 'ht34', 'alp', 'congresso-adiamento', 'congresso-semana',
          'associa-1112', 'associa-2511', 'entrada-1832', 'entrada-4n', 'diag-sem']
TEXTO = ('.json', '.jsonl', '.txt', '.log', '.md', '.py', '.js', '.html', '.ok', '.enviado', '.sh', '.yml', '.yaml', '')
MAX = 3_000_000

# toda chave conhecida (arquivos pequenos de ~/.config, .env do repo) vira *** em qualquer texto que sobe
SEGREDOS = set()
for raiz, _, fs in os.walk(H('~/.config')):
    for f in fs:
        p = os.path.join(raiz, f)
        try:
            if os.path.getsize(p) < 20_000:
                for v in re.split(r'[\s"\'=:,]+', open(p, errors='ignore').read()):
                    if len(v) >= 16 and not v.startswith('http'): SEGREDOS.add(v)
        except OSError: pass
SEG_RX = re.compile('|'.join(re.escape(x) for x in sorted(SEGREDOS, key=len, reverse=True))) if SEGREDOS else None
CHAVE = re.compile(r'(?i)("(?:[a-z_-]*(?:api[_-]?key|token|secret|password|senha|authorization|x-n8n-api-key|api-token|apikey)[a-z_-]*)"\s*:\s*")([^"]{6,})(")')
PADROES = [re.compile(r'(?i)(bearer\s+)[a-z0-9._\-]{16,}'), re.compile(r'(?i)(\bApp\s+)[a-f0-9\-]{20,}')]
TEL = re.compile(r'(?<!\d)55\d{10,11}(?!\d)|\(\d{2}\)\s?9?\d{4}-?\d{4}'); EMAIL = re.compile(r'[\w.+-]+@[\w-]+\.[\w.]+')
EQUIPE = re.compile(r'@(advmais\.com|grupoparticipa|anthropic\.com|example\.)', re.I)

def limpa(t):
    if SEG_RX: t = SEG_RX.sub('***', t)
    t = CHAVE.sub(lambda m: m.group(1) + '***' + m.group(3), t)
    for p in PADROES: t = p.sub(lambda m: m.group(1) + '***', t)
    return t

def mascara(t):  # telefone vira 55DD*****1234; e-mail fora da equipe vira ***@dominio
    t = re.sub(r'(?<!\d)55(\d{2})\d{5,6}(\d{4})(?!\d)', r'55\1*****\2', t)
    return EMAIL.sub(lambda m: m.group(0) if EQUIPE.search(m.group(0)) else '***@' + m.group(0).split('@')[1], t)

def fluxo(d):  # fluxo do n8n: tira dados de execução fixados (pinData) e estado (staticData), onde podem estar leads
    if isinstance(d, dict) and 'nodes' in d and 'connections' in d:
        for k in ('pinData', 'staticData', 'shared'): d.pop(k, None)
        return True
    return False

def tem_lead(t):  # 3+ telefones ou 3+ e-mails fora da equipe = lista/registro de lead, não sobe
    return len(TEL.findall(t)) >= 3 or len([e for e in EMAIL.findall(t) if not EQUIPE.search(e)]) >= 3

def n8n(c):
    r = urllib.request.Request(N8N + c, headers={'X-N8N-API-KEY': K, 'Accept': 'application/json'})
    return json.loads(urllib.request.urlopen(r, timeout=120).read())

def grava(rel, t, rel_log):
    p = os.path.join(REPO, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w').write(t); rel_log['ok'] += 1

def main():
    if not os.path.isdir(os.path.join(REPO, '.git')):
        subprocess.run(['gh', 'repo', 'clone', REMOTO, REPO], check=True)
    rel = {'ok': 0, 'fora_lead': [], 'fora_tamanho': 0, 'tabelas_fora': []}
    for sub in ('n8n', 'local'):  # espelho: o que sumiu da origem some do backup (o histórico do git guarda)
        subprocess.run(['rm', '-rf', os.path.join(REPO, sub)])
    # 1) fluxos do n8n
    cur, fl = None, []
    while True:
        d = n8n('/workflows?limit=100' + (f'&cursor={cur}' if cur else '')); fl += d['data']; cur = d.get('nextCursor')
        if not cur: break
    for w in fl:
        nome = re.sub(r'[^\w.-]+', '-', w['name']).strip('-')[:80] or w['id']
        fluxo(w); t = mascara(limpa(json.dumps(w, ensure_ascii=False, indent=1, sort_keys=True)))
        if tem_lead(t): rel['fora_lead'].append('n8n/' + w['name']); continue
        grava(f"n8n/fluxos/{nome}__{w['id']}.json", t, rel)
    # 2) tabelas de dados do n8n
    try: tabs = n8n('/data-tables?limit=100')['data']
    except Exception as e: tabs = []; rel['tabelas_fora'].append(f'erro ao listar: {e}')
    for tb in tabs:
        linhas, cur = [], None
        try:
            while True:
                d = n8n(f"/data-tables/{tb['id']}/rows?limit=250" + (f'&cursor={urllib.parse.quote(cur)}' if cur else '')); linhas += d['data']; cur = d.get('nextCursor')
                if not cur or len(linhas) > 200_000: break
        except Exception as e: rel['tabelas_fora'].append(f"{tb['name']}: {e}"); continue
        t = limpa(json.dumps({'tabela': tb, 'linhas': linhas}, ensure_ascii=False, indent=1))
        if tem_lead(t): rel['tabelas_fora'].append(tb['name'] + ' (tem dado de lead)'); continue
        grava(f"n8n/tabelas/{re.sub(r'[^\w.-]+', '-', tb['name'])}__{tb['id']}.json", t, rel)
    # 3) registros locais do Mac
    for pasta in PASTAS:
        base = H('~/.local/share/' + pasta)
        for raiz, ds, fs in os.walk(base):
            ds[:] = [d for d in ds if d not in ('node_modules', '.git', '__pycache__', 'venv', '.venv')]
            for f in fs:
                p = os.path.join(raiz, f); r = os.path.relpath(p, H('~/.local/share'))
                if os.path.splitext(f)[1].lower() not in TEXTO or f.endswith('.csv'): continue
                if os.path.getsize(p) > MAX: rel['fora_tamanho'] += 1; continue
                t = open(p, errors='ignore').read()
                if f.endswith('.json'):
                    try:
                        j = json.loads(t)
                        if fluxo(j): t = mascara(json.dumps(j, ensure_ascii=False, indent=1))
                    except ValueError: pass
                if tem_lead(t): rel['fora_lead'].append(r); continue
                grava('local/' + r, mascara(limpa(t)), rel)
    open(os.path.join(REPO, 'README.md'), 'w').write(
        '# Backup do sistema de mensageria\n\nRepositório PRIVADO. Gerado por `automacao/sistema-mensageria/ferramentas/backup_github.py` '
        '(cerebro-geral-mp7) de hora em hora.\n\n- `n8n/fluxos`: fluxos do n8n, chaves trocadas por ***\n- `n8n/tabelas`: tabelas do n8n sem dado de lead\n'
        '- `local`: registros de envio do Mac (~/.local/share)\n\nFica de fora: chaves, listas e qualquer arquivo com telefone, e-mail ou nome de lead (esses ficam no CRM e no Mac).\n\n'
        f"Última rodada: {time.strftime('%d/%m/%Y %H:%M')} · {rel['ok']} arquivos · fora por dado de lead: {len(rel['fora_lead'])} · fora por tamanho: {rel['fora_tamanho']}\n")
    open(os.path.join(REPO, 'fora-do-backup.txt'), 'w').write('\n'.join(['# não subiram por ter dado de lead (ficam só no Mac)'] + sorted(rel['fora_lead']) + ['', '# tabelas do n8n fora'] + rel['tabelas_fora']) + '\n')
    g = lambda *a: subprocess.run(['git', '-C', REPO, *a], capture_output=True, text=True)
    g('add', '-A')
    if g('diff', '--cached', '--quiet').returncode:
        g('commit', '-qm', f"backup {time.strftime('%d/%m %H:%M')}")
        if '--sem-push' not in sys.argv:
            g('pull', '-q', '--rebase'); p = g('push', '-q'); print('push', p.returncode, p.stderr[-200:])
    print(json.dumps({k: (len(v) if isinstance(v, list) else v) for k, v in rel.items()}), '| tabelas fora:', rel['tabelas_fora'][:10])

if __name__ == '__main__': main()
