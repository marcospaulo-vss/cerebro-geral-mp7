"""tipo: script · atualizado: 2026-12-10
Quinta 10/12, régua NOVA do Arthur (artefato "Mensageria Onda 3 HT34", peças com selo "Aprovado pelo Arthur"), depois do cancelamento das 11h.
Texto palavra por palavra do artefato, só "aula" trocada por "vídeo". Horário no múltiplo de 3 anterior. Imagem descrita pelo Arthur virou GIF no padrão
(fonte/met/gera-gif.js, met_grupo_qui_1200_v2). Contas conferidas 10/12 11h43: 1410 e 5975 ok (1832, 2536 e 3994 banidos).
  --teste PECA...    manda no Contingência (0541)        --agendar PECA...   agenda de verdade (registro em ~/.local/share/ht34/onda3_qui_v2.jsonl)"""
import json, os, sys, time
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import onda3_qui as Q
LG, FIM = Q.LG, Q.FIM
B1, P1, P2 = ('https://r.timeholdingbrasil.com.br/tres-celulas-2027-' + x for x in ('bv', 'p1', 'p2'))
GIF = {'ant1200': 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/ef1ed342-80a0-4759-8f40-2c5d3d58b63a/met_grupo_qui_1200_v2.mp4'}
P = {  # peca: (canal, hora, mensagens)
 'ant1200': ('ant', '11:57', f"""Meus amigos, nos vídeos desta semana eu mostrei que *a holding familiar de hoje não é mais a de dois anos atrás*, que *o fisco mudou de comportamento* e foi atrás de quem faz no improviso, e que, mesmo assim, a oportunidade nunca foi tão grande: *holding continua sendo um oceano azul* para quem trabalha com método.

*Amanhã, às 9h*, eu explico no grupo dos alunos o que mudou no modelo de três células e, logo depois, abro *um convite só para quem estiver lá dentro*. *A porta fecha amanhã às 8h30.*

{LG}

{FIM}"""),
 'exc1300': ('exc', '12:57', f"""Meus amigos, quero contar uma história antes de amanhã.

Em agosto, em São Paulo, no encontro presencial do Time Holding Brasil, a gente sentou com membros dos maiores escritórios de holding familiar do país. E o que a gente levou para aquela mesa não foi teoria, foi o que a gente viu acontecer este ano com as holdings feitas no improviso, principalmente nas operações de fiscalização dos estados.

Dali saíram *duas alterações no método*. *Amanhã, às 9h*, eu conto aqui quais são e o que elas mudam no trabalho de quem faz holding. Logo depois, abro *um convite que preparei só para quem está neste grupo*.

{FIM}"""),
}
REG = os.path.expanduser('~/.local/share/ht34/onda3_qui_v2.jsonl')
def ja(p): return os.path.exists(REG) and any(json.loads(l).get('peca') == p and json.loads(l).get('acao') for l in open(REG))
def anota(d): os.makedirs(os.path.dirname(REG), exist_ok=True); open(REG, 'a').write(json.dumps(d) + '\n')
def msgs(p):
    t = P[p][2]
    if p in GIF: return [{'type': 'videoMessage', 'message': {'video': {'url': GIF[p]}, 'gifPlayback': True, 'caption': t}}]
    return [{'type': 'extendedTextMessage', 'message': {'text': t}}]
def iso(h): return f'2026-12-10T{h}:00-03:00'
if __name__ == '__main__':
    a = sys.argv; ps = [x for x in a[2:] if x in P]
    if a[1] == '--teste':
        ms = [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · HT34 · quinta 10/12 · régua nova do Arthur*'}}]
        for p in ps: ms += [{'type': 'extendedTextMessage', 'message': {'text': f'— {"GRUPOS ANTIGOS" if P[p][0] == "ant" else "GRUPO EXCLUSIVO"} · {P[p][1]} —'}}] + msgs(p)
        print('teste', Q.post({'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['KQXPt5wwslHavxEWlJJ7'], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': ms}}))
    if a[1] == '--agendar':
        for p in ps:
            canal, h, _ = P[p]
            if canal == 'exc':
                if ja(p): print('já', p); continue
                r = Q.post({'releaseId': Q.REL_EXC, 'accountsFrom': 'accounts', 'accounts': [Q.C1410], 'to': {'type': 'groups', 'ids': Q.GIDS_EXC}, 'data': {'messages': msgs(p)}, 'scheduledTo': iso(h),
                            'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}}})
                anota({'peca': p, 'acao': r.get('id'), 'agendado': iso(h), 'r': str(r)[:200]}); print(p, h, r.get('id') or r, flush=True)
            else:
                for conta, alvos in ((Q.C5975, Q.A5975), (Q.C1410, Q.A1410)):
                    for rid, (nome, gids) in alvos.items():
                        k = f'{p}-{rid}'
                        if ja(k): print('já', k); continue
                        r = Q.post({'releaseId': rid, 'accountsFrom': 'accounts', 'accounts': [conta], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': msgs(p)}, 'options': Q.OPT, 'scheduledTo': iso(h)})
                        anota({'peca': k, 'nome': nome, 'grupos': len(gids), 'acao': r.get('id'), 'agendado': iso(h), 'r': str(r)[:200]}); print(k, nome, len(gids), h, r.get('id') or r, flush=True); time.sleep(20)
