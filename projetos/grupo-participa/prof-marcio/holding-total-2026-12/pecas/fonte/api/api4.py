"""tipo: script
atualizado: 2026-12-03
API do Meteórico HT34 em 4 disparos, um por dia (03 a 06/12, 19h30), para a lista de 16 mil (bases 01–07, 09, 10 da lista do Victor).
Ordem do Marcos (03/12 17h): "uma hoje, uma amanhã, até domingo, base de 16 mil, aprova os templates, coloca as imagens e agenda".
Texto no formato aviso do cadastro (o único que passou em Utilidade, util_c). Link do botão com sufixo por base ({{1}}), para medir cada base.
Duas versões por dia: _u4i (imagem + texto) e _u4 (só texto). Sai a que voltar UTILITY, preferindo a com imagem; Marketing não sai.
Lista em ~/.local/share/ht34/api_16k.json (fora do git). Log em ~/.local/share/ht34/api4_envio.jsonl.
Uso: python3 api4.py --links | --submeter | --status | --teste <d> | --enviar <d>   (d = 1 a 4)"""
import json, os, sys, time
from urllib.parse import quote
from templates import req, FROM, IMG, L1
DIAS = {1: ('mt01', '2026-12-03', 'lista-de-contatos', 'Primeiro cliente de holding pela lista de contatos', IMG['mt01']),
        2: ('mt02', '2026-12-04', 'primeira-frase', 'A primeira frase para iniciar a conversa sobre holding', IMG['mt02']),
        3: ('mt03', '2026-12-05', 'faca-a-conta', 'Como identificar na sua carteira os clientes com imóvel em nome da pessoa física', IMG['mt03']),
        4: ('mt08', '2026-12-06', 'pensa-em-um-cliente', 'Como escolher o primeiro cliente da sua lista para a conversa sobre holding', IMG['mt01'])}
BASES = ['01', '02', '03', '04', '05', '06', '07', '09', '10']
LISTA = os.path.expanduser('~/.local/share/ht34/api_16k.json'); LOG = os.path.expanduser('~/.local/share/ht34/api4_envio.jsonl')
TESTE = os.path.expanduser('~/.config/infobip/teste_1203')
def texto(d): return f'Olá, {{{{1}}}}. Este é um aviso referente ao seu cadastro com o Prof. Marcio: o material "{DIAS[d][3]}" está disponível para você no link abaixo.\n\nToque em Abrir a conversa para acessar.'
def nome(d, img): return f'holding_total_2026_12_{DIAS[d][0]}_u4' + ('i' if img else '')
def slug(d, b): return f'{DIAS[d][2]}-b{b}-ap'
def estrutura(d, img):
    s = {'body': {'text': texto(d), 'examples': ['Maria']}, 'type': 'MEDIA',
         'buttons': [{'type': 'URL', 'text': 'Abrir a conversa', 'url': f'https://{L1.DOM}/{{{{1}}}}', 'example': f'https://{L1.DOM}/{slug(d, "01")}'}]}
    if img: s['header'] = {'format': 'IMAGE', 'example': DIAS[d][4]}
    return s
def templates():
    s, r = req('GET', f'/whatsapp/2/senders/{FROM}/templates'); return {t['name']: t for t in r.get('templates', [])}
def escolhido(d, T=None):
    T = T or templates()
    for img in (True, False):
        t = T.get(nome(d, img))
        if t and t.get('status') == 'APPROVED' and t.get('category') == 'UTILITY': return nome(d, img), img
    t = T.get(f'holding_total_2026_12_{DIAS[d][0]}_util_c')  # reserva: aviso já aprovado, link fixo da base 01
    if t and t.get('status') == 'APPROVED' and t.get('category') == 'UTILITY': return t['name'], None
    return None, None
def msgs(d, tpl, img, pessoas):
    out = []
    for p in pessoas:
        td = {'body': {'placeholders': [(p['nome'] or '').strip().split(' ')[0].title() or 'tudo bem']}}
        if img is not None: td['buttons'] = [{'type': 'URL', 'parameter': slug(d, p['base'])}]
        if img: td['header'] = {'type': 'IMAGE', 'mediaUrl': DIAS[d][4]}
        out.append({'from': FROM, 'to': p['tel'], 'content': {'templateName': tpl, 'templateData': td, 'language': 'pt_BR'}})
    return out
def envia(d, pessoas, bulk):
    tpl, img = escolhido(d)
    if not tpl: print(json.dumps({'dia': d, 'erro': 'nenhuma versão aprovada em Utilidade: não enviado'})); return 0, 0, None
    ok = rej = 0
    for i in range(0, len(pessoas), 500):
        for t in range(5):
            s, r = req('POST', '/whatsapp/1/message/template', {'bulkId': bulk, 'messages': msgs(d, tpl, img, pessoas[i:i + 500])})
            if s == 200: break
            time.sleep(5)
        else: print('lote falhou', i); continue
        for m in r.get('messages', []):
            if m['status']['groupName'] in ('PENDING', 'DELIVERED'): ok += 1
            else: rej += 1
        time.sleep(1)
    return ok, rej, tpl
if __name__ == '__main__':
    a = sys.argv
    if '--links' in a:
        ids = [slug(d, b) for d in DIAS for b in BASES]; ex = L1.ver(ids)
        for d in DIAS:
            for b in BASES:
                if slug(d, b) in ex: continue
                t = f'{DIAS[d][0]}-b{b}'; sck = '|'.join(['infobip', 'api', 'holding-total-2026-12', 'chat', t])
                url = f'https://holdingtotal.com.br/chat?utm_source=infobip&utm_medium=api&utm_campaign=holding-total-2026-12&utm_content=chat&utm_term={t}&sck={quote(sck, safe="")}'
                L1.post('https://api.switchy.io/v1/links/create', {'link': {'domain': L1.DOM, 'id': slug(d, b), 'url': url, 'title': f'HT34 · meteórico onda 1 · {DIAS[d][0]} · API 16 mil · base {b}', 'tags': ['holding-total-2026-12', 'meteorico-' + DIAS[d][0], 'api']}})
        print(len(L1.ver(ids)), 'de', len(ids), 'links')
    if '--submeter' in a:
        T = templates()
        for d in DIAS:
            for img in (True, False):
                if nome(d, img) in T: continue
                s, r = req('POST', f'/whatsapp/2/senders/{FROM}/templates', {'name': nome(d, img), 'language': 'pt_BR', 'category': 'UTILITY', 'structure': estrutura(d, img)})
                print(nome(d, img), s, str(r)[:160]); time.sleep(2)
    if '--status' in a:
        T = templates()
        for d in DIAS:
            for img in (True, False):
                t = T.get(nome(d, img), {}); print(nome(d, img), t.get('status'), t.get('category'))
            print('  dia', d, DIAS[d][1], '→', escolhido(d, T)[0])
    if '--teste' in a:
        d = int(a[a.index('--teste') + 1]); tel = open(TESTE).read().strip()
        print(envia(d, [{'nome': 'Marcos', 'tel': tel, 'base': '01'}], f'ht34-api4-d{d}-teste'))
    if '--enviar' in a:
        d = int(a[a.index('--enviar') + 1]); bulk = f'ht34-api4-d{d}'
        if os.path.exists(LOG) and any(json.loads(l).get('bulk') == bulk for l in open(LOG)): sys.exit('já enviado: ' + bulk)  # nunca reenviar
        pessoas = json.load(open(LISTA)); tel = open(TESTE).read().strip()
        pessoas = [p for p in pessoas if p['tel'] != tel] + [{'nome': 'Marcos', 'tel': tel, 'base': '01'}]  # 1203 recebe junto com a base
        r = envia(d, pessoas, bulk)
        if r[0]: open(LOG, 'a').write(json.dumps({'bulk': bulk, 'dia': d, 'msg': DIAS[d][0], 'aceitos': r[0], 'rejeitados': r[1], 'template': r[2] if len(r) > 2 else None, 'quando': time.strftime('%d/%m %H:%M:%S')}) + '\n')
        print(json.dumps({'bulk': bulk, 'aceitos': r[0], 'rejeitados': r[1]}))
