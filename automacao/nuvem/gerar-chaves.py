#!/usr/bin/env python3
"""tipo: script
atualizado: 2026-12-01

Roda no Mac. Junta as chaves de ~/.config que os scripts usam e monta o bloco
que vai colado em claude.ai/code > ambiente > Environment variables.

- Não mostra nenhum valor na tela: grava o bloco num arquivo fora do git e copia para a área de transferência.
- Depois de colar no claude.ai, apague o arquivo (o caminho aparece no fim).

Uso, da raiz do repo:  python3 -I automacao/nuvem/gerar-chaves.py <pasta-de-saída>
"""
import base64, io, json, os, subprocess, sys, tarfile

CFG = os.path.expanduser('~/.config')
# só o que os scripts de mensageria usam; fica de fora: backups, logs, chave bloqueada, Hostinger e YouTube
ARQUIVOS = [
    'infobip/api_key', 'infobip/remetente_1864', 'infobip/remetente_2976', 'infobip/remetente_7946', 'infobip/teste_1203',
    'n8n/api_key', 'switchy/api_key',
    'sendflow/api_key', 'sendflow/api_key_alp', 'sendflow/admins-equipe.json',
    'activecampaign/api_key', 'activecampaign/base_url', 'activecampaign/api_key_alp', 'activecampaign/api_url_alp', 'activecampaign/test_email',
    'manychat/api_key', 'manychat/api_key_alp',
    'unnichat/api_key_6933', 'unnichat/api_key_7957',
    'painel/sem-07', 'painel/sem-07-reler', 'painel/ht34',
    'planilha/ponte', 'planilha/atualizador',
    'builderall/api_key', 'builderall/base_url',
]

saida = sys.argv[1] if len(sys.argv) > 1 else '.'
buf = io.BytesIO()
faltam = []
with tarfile.open(fileobj=buf, mode='w:gz') as t:
    for a in ARQUIVOS:
        p = os.path.join(CFG, a)
        if os.path.isfile(p): t.add(p, arcname='config/' + a)
        else: faltam.append(a)
b64 = base64.b64encode(buf.getvalue()).decode()

linhas = [f'MP7_CONFIG_B64={b64}']
for k in ('INFOBIP_BASE_URL', 'INFOBIP_API_KEY'):
    v = os.environ.get(k) or (open(os.path.join(CFG, 'infobip/api_key')).read().strip() if k == 'INFOBIP_API_KEY' else '')
    if v: linhas.append(f'{k}={v}')
    else: faltam.append(k)
bloco = '\n'.join(linhas) + '\n'

# cabeçalhos dos conectores que pedem chave (para colar em claude.ai > Customize > Connectors > Request headers)
cab = []
d = json.load(open(os.path.join(os.environ.get('CLAUDE_CONFIG_DIR', os.path.expanduser('~')), '.claude.json')))
for nome, s in (d.get('mcpServers') or {}).items():
    if s.get('type') == 'http' and s.get('headers'):
        for h, v in s['headers'].items(): cab.append(f'{nome} · {s["url"]} · {h}: {v}')

os.makedirs(saida, exist_ok=True)
arq = os.path.join(saida, 'chaves-nuvem.txt')
with open(arq, 'w') as f:
    f.write('# 1) Cole as linhas abaixo em claude.ai/code > ambiente > Environment variables\n')
    f.write(bloco)
    f.write('\n# 2) Cabeçalhos dos conectores (Request headers), um por conector\n')
    f.write('\n'.join(cab) + '\n')
    f.write('\n# APAGUE ESTE ARQUIVO depois de colar.\n')
os.chmod(arq, 0o600)
subprocess.run(['pbcopy'], input=bloco.encode())
print(f'{len(ARQUIVOS) - len([x for x in faltam if "/" in x])} arquivos de chave no pacote · {len(bloco)} caracteres · copiado para a área de transferência')
print('faltando:', ', '.join(faltam) or 'nada')
print('arquivo:', arq)
