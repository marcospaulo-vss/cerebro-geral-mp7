"""tipo: script
atualizado: 2026-12-02
Links do Meteórico HT34 · onda 1 · grupos: um por público, no Switchy (o.holdingtotal.com.br), com UTM e sck no modelo da planilha Links e UTM's do Victor Hugo
(sck = source|medium|campaign|content|term). Destino: holdingtotal.com.br/chat. Não recria link que já existe."""
import json, os, urllib.request
from urllib.parse import quote
SK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip(); DOM = 'o.holdingtotal.com.br'
H = {'Api-Authorization': SK, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}
SEG = {  # público: (slug, termo)
 'Contadores · Curso Nacional': ('lista-de-contatos-cnc-g', 'mt01-cn-contadores'),
 'Advogados · Curso Nacional': ('lista-de-contatos-cna-g', 'mt01-cn-advogados'),
 'Outros · Curso Nacional': ('lista-de-contatos-cno-g', 'mt01-cn-outros'),
 'Contadores · Black Friday': ('lista-de-contatos-bfc-g', 'mt01-bf-contadores'),
 'Advogados · Black Friday': ('lista-de-contatos-bfa-g', 'mt01-bf-advogados'),
 'Outros · Black Friday': ('lista-de-contatos-bfo-g', 'mt01-bf-outros'),
 'Holding Total · atual e anteriores': ('lista-de-contatos-hta-g', 'mt01-ht-atual'),
 'Holding Total · antigos': ('lista-de-contatos-htx-g', 'mt01-ht-antigos'),
 'Leads antigos do Marcio e Webnário': ('lista-de-contatos-lw-g', 'mt01-leads-webinario'),
 'ETHB, Clínicas, Prime e Reuniões': ('lista-de-contatos-eth-g', 'mt01-ethb-clinicas-prime'),
 'Captação · LPSG e Técnicas': ('lista-de-contatos-cap-g', 'mt01-captacao-lpsg-tecnicas'),
}
def post(u, b, m='POST'): return json.load(urllib.request.urlopen(urllib.request.Request(u, json.dumps(b).encode(), H, method=m), timeout=60))
def ver(ids): return {l['id']: l for l in post('https://graphql.switchy.io/v1/graphql', {'query': 'query($i:[String!]){links(where:{domain:{_eq:"%s"},id:{_in:$i}}){id url clicks}}' % DOM, 'variables': {'i': ids}})['data']['links']}
if __name__ == '__main__':
    ex = ver([s for s, _ in SEG.values()])
    for pub, (slug, termo) in SEG.items():
        sck = '|'.join(['sendflow', 'grupo', 'holding-total-2026-12', 'chat', termo])
        url = f'https://holdingtotal.com.br/chat?utm_source=sendflow&utm_medium=grupo&utm_campaign=holding-total-2026-12&utm_content=chat&utm_term={termo}&sck={quote(sck, safe="")}'
        if slug not in ex: post('https://api.switchy.io/v1/links/create', {'link': {'domain': DOM, 'id': slug, 'url': url, 'title': f'HT34 · meteórico onda 1 · msg 1 · grupo · {pub}', 'tags': ['holding-total-2026-12', 'meteorico-mt01']}})
    for l in ver([s for s, _ in SEG.values()]).values(): print(l['id'], '→', l['url'])
