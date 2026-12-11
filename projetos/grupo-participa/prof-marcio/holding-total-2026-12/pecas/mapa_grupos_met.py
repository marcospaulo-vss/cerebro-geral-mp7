"""tipo: script · atualizado: 2026-12-08
Mapa dos grupos antigos do Prof. Marcio no SendFlow para o Meteórico da base: em cada campanha, quais grupos têm um número nosso como admin
(só admin consegue mandar em grupo onde só admins falam). Contas: os 10 números do SendFlow (3994, 1410, 6247, 0541, 1223, 6536, 6933, 5975, 1832 e 2536; os três últimos com marca de banido).
Seguro: 1 chamada a cada 15 s, rodízio entre campanhas (nunca 2 chamadas na mesma campanha em menos de 60 s), para no 1º 429/bloqueio.
Só associa conta a campanha com criação automática desligada (senão a conta nova poderia virar criadora de grupo).
Saída fora do git: ~/.local/share/ht34/mapa_met.json. Uso: python3 -I mapa_grupos_met.py"""
import json, os, sys, time, urllib.request, urllib.error
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); B = 'https://sendflow.pro/sendapi'
OUT = os.path.expanduser('~/.local/share/ht34/mapa_met.json')
ACC = {'x8YpV5WExo5QmCjwsxut': '3994', '2a8oyMqu4Gd99qnPSEnw': '1410', 'vVoude95IiyDikOvb9fI': '6247', 
       'KQXPt5wwslHavxEWlJJ7': '0541', 'peZRMKfq0y2dnscMCJ9Q': '1223', 'dv3aXpXXjcVZoYyvcRSU': '5975',
       'EH5lssFywI1uCDVvS30o': '6536', '1ZrbI7gBkvpUXpcJOGN6': '1832', 'Lys05PmXwAZ9nFD5f8v2': '2536', 'hZc6tKgJAGRu0FFasKRf': '6933'}
REL = {'1TiErT1XooO9vVkQpq1x': 'Segredos', 'JqS4mMQsugNWT7sXmq2e': 'HT Antigos', 'LHJPvvC17tbOtjqc7za4': 'Leads', 'Ug2JIHCOL37YrulCTRbb': 'ITBI (meteórico 1)',
       'CiHdZJsQn06SYzGPMhMH': 'BF26 Outros', 'D94OTzpfoK13WeiM3IcM': 'BF26 Advogados', 'ZHCd0RrBGYkUBXAi53FN': 'BF26 Contadores',
       'KFHgyVwFyMlb8avQxDfj': 'HT33 (holding-total-2026-11)', '5v3F4PmH9Yh4YJAxQtUm': 'HT 25/09', 'TrQJUTsZsD6fyHQJxI6N': 'HT 23/08', 'IzsEuQ2IumLG1YIq6I4J': 'HT Fev/26',
       'SuzDdAEfWfQNpE1IG5R3': 'Imersão HT SET26', 'Su3kYMTS52uR39VWa6u6': 'Holding Total Mais', 'k5ko8RhgP9d1IPQA75XO': 'HOLDING+',
       '9NLbrUkpDQ1gTdcne7tX': 'ATM 21/10', 'AXbsJk4udDoFiVZ4nlrX': 'ATM 20/09', 'CMpExtrw1nHZn3xEuMBa': 'ATM ?? (Estudos)', 'bdONTuTbmEjQM9FiY4qP': 'ATM ?? (Aula 02)',
       'R89eeAMF6pccfKbE9RYR': 'Reunião Direto ao Ponto 16/10', 'z9hk2ICG6JEwdhVNX4rN': 'Reunião Exclusiva 19/10', 'DBWKxguGmHkjQOX4C9G3': 'Webinário Antigos',
       'DwnKDXBag0wXDRYOfgFM': 'Técnicas de captação', 'CvMN24mO4CrNtG3aIqfm': 'Holding Masters 26/07', 'YE8vfGnpbHuZPhevpp3e': 'Acelera Holding',
       'oXbYuz4D6XmhRpor0f6Q': 'CNHF AGO26 Outros', 'izSQAE8NGzHHMEO1MLUD': 'CNHF AGO26 Advogados', 'ABZK6WEEczgaCy8gXnsJ': 'CNHF AGO26 Contadores',
       'KAN2mZ8LhdfZaChbh31j': 'Última Live Método Perfeito', 'qPm2UwYZiGE75hU5iN48': 'Método Perfeito Informes', 'Aza66b4GAbVYCmkUn36d': 'Seminário Grupos Antigos - Marcio',
       'DgNq0Zxho4t4u78sTsJJ': 'LPSG Captação', 'LUVcRqXYffALNKqdNSwC': 'LPSG Evento', 'tgx3qy1GRyfk3xYqHllr': 'LPSG Oferta', 'U4CqPNJFxB41IcprdhBw': 'LPSG Encerrados'}
def call(m, p, b=None):
    r = urllib.request.Request(B + p, data=json.dumps(b).encode() if b is not None else None, method=m,
                               headers={'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'})
    try: return json.loads(urllib.request.urlopen(r, timeout=180).read())
    except urllib.error.HTTPError as e:
        t = e.read().decode()[:300]
        if e.code in (429,) or 'blocked' in t: print('PARADO', e.code, t, flush=True); salva(); sys.exit(1)
        return {'erro': e.code, 'txt': t}
M = json.load(open(OUT)) if os.path.exists(OUT) else {}
def salva(): json.dump(M, open(OUT, 'w'))
fila = []
for rid, nome in REL.items():
    M.setdefault(rid, {'nome': nome, 'grupos': {}, 'contas': {}})
    if M[rid].get('conf'): pass
    else:
        r = call('GET', f'/releases/{rid}'); time.sleep(15)
        if 'erro' in r: M[rid]['erro'] = r; continue
        acc = r.get('accountIds', []); spawn_off = r.get('group', {}).get('disabledGroupSpawn') is True or r.get('accountAdvancedCreation') is True
        novo = acc + [a for a in ACC if a not in acc] if spawn_off else acc
        if novo != acc:
            call('PUT', f'/releases/{rid}', {'accountIds': novo}); time.sleep(15)
        M[rid]['conf'] = {'contas': [ACC.get(a, a) for a in novo], 'spawn_desligado': spawn_off}; salva()
    for a in ACC:
        if ACC[a] in M[rid]['conf']['contas'] and ACC[a] not in M[rid]['contas']: fila.append((rid, a))
# rodízio entre campanhas
from collections import defaultdict, deque
ult = {}
for passo in ('POST', 'GET'):  # 1º dispara a verificação; 2º lê o resultado novo (a verificação roda em segundo plano)
  por = defaultdict(deque)
  for rid, a in fila:
      if passo == 'GET' and M[rid]['contas'].get(ACC[a], {}).get('fresco'): continue
      por[rid].append(a)
  while any(por.values()):
      for rid in list(por):
          if not por[rid]: continue
          if time.time() - ult.get(rid, 0) < 65: continue
          a = por[rid].popleft(); ult[rid] = time.time()
          r = call(passo, f'/releases/{rid}/account-compatibility/{a}')
          if passo == 'POST' and 'groups' not in r: r = call('GET', f'/releases/{rid}/account-compatibility/{a}')
          q = r.get('updatedAt') or ''; fresco = r.get('state') == 'processed' and q >= time.strftime('%Y-%m-%dT%H:%M', time.gmtime(time.time() - 1800))
          M[rid]['contas'][ACC[a]] = {'estado': r.get('state'), 'quando': q, 'resumo': r.get('summary'), 'erro': r.get('erro'), 'fresco': fresco}
          for G in M[rid]['grupos'].values():
              for k in ('admin', 'part'):
                  if ACC[a] in G[k]: G[k].remove(ACC[a])
          for g in r.get('groups', []) or []:
              G = M[rid]['grupos'].setdefault(g['jid'].split('@')[0], {'nome': g.get('groupName'), 'admin': [], 'part': []})
              if g.get('isAdmin') and ACC[a] not in G['admin']: G['admin'].append(ACC[a])
              elif g.get('isParticipant') and ACC[a] not in G['part']: G['part'].append(ACC[a])
          salva(); print(passo, M[rid]['nome'], ACC[a], r.get('state'), (r.get('summary') or {}).get('groupAdminAmount'), r.get('updatedAt'), flush=True)
          time.sleep(12)
      time.sleep(2)
print('FIM', flush=True)
