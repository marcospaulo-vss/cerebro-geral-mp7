"""tipo: script
atualizado: 2026-12-03
Links do Meteórico HT34 · onda 1 · grupos · mensagens 2 e 3: um por público e mensagem no Switchy (o.holdingtotal.com.br), mesmo modelo do mt01
(UTM + sck = source|medium|campaign|content|term da planilha Links e UTM's do Victor Hugo), termo mt02-/mt03-. Não recria link que já existe."""
import importlib.util, os
_s = importlib.util.spec_from_file_location('links_mt01', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'mt01', 'links.py')); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
from urllib.parse import quote
SEG, post, ver, DOM = _m.SEG, _m.post, _m.ver, _m.DOM
MSGS = {'mt02': 'primeira-frase', 'mt03': 'faca-a-conta', 'mt04': '2027-vai-trazer', 'mt05': 'a-ultima-turma', 'mt06': 'ainda-nao-me-sinto', 'mt08': 'pensa-em-um-cliente', 'mt09': 'ultimo-lembrete'}
def slug(m, pub): return f"{MSGS[m]}-{SEG[pub][0].split('-')[-2]}-g"
def link(m, pub): return f'https://{DOM}/' + slug(m, pub)
if __name__ == '__main__':
    todos = [slug(m, p) for m in MSGS for p in SEG]; ex = ver(todos)
    for m in MSGS:
        for pub, (_, termo) in SEG.items():
            t = termo.replace('mt01', m); sck = '|'.join(['sendflow', 'grupo', 'holding-total-2026-12', 'chat', t])
            url = f'https://holdingtotal.com.br/chat?utm_source=sendflow&utm_medium=grupo&utm_campaign=holding-total-2026-12&utm_content=chat&utm_term={t}&sck={quote(sck, safe="")}'
            if slug(m, pub) not in ex: post('https://api.switchy.io/v1/links/create', {'link': {'domain': DOM, 'id': slug(m, pub), 'url': url, 'title': f'HT34 · meteórico onda 1 · {m} · grupo · {pub}', 'tags': ['holding-total-2026-12', 'meteorico-' + m]}})
    v = ver(todos); print(len(v), 'links'); [print(k, '→', v[k]['url'][-70:]) for k in sorted(v)[:3]]
