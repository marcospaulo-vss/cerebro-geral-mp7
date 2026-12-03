"""tipo: script
atualizado: 2026-12-03
Versões em Utilidade dos templates de API do Meteórico HT34 (a copy do arquivo voltou Marketing em 31 de 36, 03/12 11h35; ordem do Marcos: "transformar todas em utilidade").
Formato que passa (memória recuperacao-por-etapa-utilidade): tom de aviso sobre algo que a pessoa já tem, sem pergunta de venda, sem dinheiro, 1 botão.
Rodada 1 (sonda): por mensagem, A = imagem + texto, B = só texto, com o link da base 01. O formato que voltar UTILITY vira um template por base.
Uso: python3 utilidade.py --sonda | --bases <A|B> | --status"""
import json, sys, time
from templates import req, FROM, IMG, slug, CJ, L1
C = json.load(open(CJ))
T = {'mt01': 'Olá, {{1}}. Aviso: o vídeo "Seu primeiro cliente de holding está a uma mensagem de distância" foi liberado para você. Nele eu mostro como começar a conversa sobre holding com a lista de contatos que já está no seu celular.\n\nToque em Abrir a conversa para assistir.\n\nProf. Marcio',
     'mt02': 'Olá, {{1}}. Atualização do conteúdo liberado para você: a segunda parte já está disponível. Nela eu mostro qual é a primeira frase para iniciar a conversa sobre holding com um cliente da sua carteira.\n\nToque em Abrir a conversa para assistir.\n\nProf. Marcio',
     'mt03': 'Olá, {{1}}. Atualização do conteúdo liberado para você: a terceira parte já está disponível. Nela eu mostro como identificar, na sua carteira, os clientes com imóvel em nome da pessoa física.\n\nToque em Abrir a conversa para assistir.\n\nProf. Marcio'}
def st(m, b, img):
    s = {'body': {'text': T[m], 'examples': ['Maria']}, 'buttons': [{'type': 'URL', 'text': 'Abrir a conversa', 'url': f'https://{L1.DOM}/{slug(m, b)}'}], 'type': 'MEDIA' if img else 'TEXT'}
    if img: s['header'] = {'format': 'IMAGE', 'example': IMG[m]}
    return s
def sobe(n, s): print(n, str(req('POST', f'/whatsapp/2/senders/{FROM}/templates', {'name': n, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': s}))[:90]); time.sleep(2)
if '--sonda' in sys.argv:
    for m in T:
        sobe(f'holding_total_2026_12_{m}_util_a', st(m, '01', True)); sobe(f'holding_total_2026_12_{m}_util_b', st(m, '01', False))
if '--bases' in sys.argv:
    f = sys.argv[sys.argv.index('--bases') + 1]
    for c in C.values(): sobe(f"holding_total_2026_12_{c['msg']}_b{c['base']}_u2", st(c['msg'], c['base'], f == 'A'))
if '--status' in sys.argv:
    s, d = req('GET', f'/whatsapp/2/senders/{FROM}/templates')
    for t in sorted(d.get('templates', []), key=lambda t: t['name']):
        if '_util_' in t['name'] or t['name'].endswith('_u2') and '_mt0' in t['name']: print(t['name'], t.get('status'), t.get('category'))
