"""tipo: script · atualizado: 2026-12-19
PITCH do Dia 2 por API (Infobip 7946): Implementação Assistida. Mesma ordem do grupo_pitch_d2.py: só teste (1203 e Arthur); envio real exige
--ordem. Texto em tom de aviso, sem preço, para tentar Utilidade (R$ 0,08); se a Meta classificar como Marketing, não sai.
Público: planilha de presença (João Pedro), aba POSSÍVEIS COMPRADORES, lida na hora. Quem tem a tag THB fica FORA: o Arthur ainda não
tem link para quem já é Holding Masters. Cada público recebe o link do seu valor (aluno MP x cheio).
Uso: --criar | --status | --links | --contar | --teste api-pit-01 | --enviar api-pit-01 --ordem "<frase dele>" """
import sys; A2 = sys.argv[1:]; sys.argv = ['x']; import os
B0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B0); __file__ = os.path.join(B0, 'ativacao_api.py')
exec(open(__file__).read().split("if __name__ == '__main__':")[0])
import grupo_pitch_d2 as GP
# REGRA 19/12 (Marcos): toda API vai com imagem e botão; sem imagem só com ordem dele.
IMGJ = X + 'api_img.json'
exec('def img_url' + open(os.path.join(B, 'ao_vivo_api.py')).read().split('def img_url')[1].split('\ndef criar_img')[0])
PRES = '1OhY97eMM_1XGOlcWqLJsoBao6Smspdol9Ift-EFYmQ0'; LOGP = X + 'api_pitch.jsonl'
T = {
 'ht34_impl_info_img3': 'Atualização da sua inscrição no Holding Total: as condições da Implementação Assistida, apresentada na transmissão de hoje, já estão disponíveis para consulta.\n\nPara ver, toque em *Ver as condições*.',
 'ht34_impl_info_img4': 'Aviso referente à transmissão de hoje do Holding Total: a página da Implementação Assistida está disponível para os participantes.\n\nPara consultar, toque em *Ver as condições*.',
 # img2 voltou MARKETING 19/12 11h03; refeita em tom de aviso, com a mesma imagem
 # img3 e img4 (texto neutro, arte com perguntas da parceria) voltaram MARKETING 11h31; agora arte neutra
 'ht34_impl_duvida_img5': 'Aviso da sua inscrição no Holding Total: o atendimento aos participantes está aberto hoje, pelo WhatsApp da equipe, para as suas perguntas sobre a transmissão.\n\nPara falar com a equipe, toque em *Falar com a equipe*.',
 'ht34_impl_duvida_img6': 'Atualização da sua inscrição na Imersão Online Holding Total: o seu atendimento com a equipe está liberado hoje. Tenha em mãos o e-mail da sua compra.\n\nPara falar com a equipe, toque em *Falar com a equipe*.',
}
BOT = {n: 'Falar com a equipe' if 'duvida' in n else 'Ver as condições' for n in T}
PE = {'api-pit-01': (['ht34_impl_info_img3', 'ht34_impl_info_img4'], 'ht34-ver-condicoes'), 'api-pit-02': (['ht34_impl_duvida_img5', 'ht34_impl_duvida_img6'], 'ht34-falar-com-a-equipe')}
def slug(cod, nome): s = PE[cod][1]; return s + ('-mp' if nome == 'Método Perfeito' and cod == 'api-pit-01' else '') + '-ap'
def publico():
    r = json.loads(subprocess.run(['python3', '-I', os.path.join(R, 'automacao/planilha-local/planilha.py'), 'ler', PRES, 'POSSÍVEIS COMPRADORES!A2:E1294'], capture_output=True, text=True).stdout)['r']
    out, vis, fora = [], set(), {'THB (sem link ainda)': 0, 'Acelera (valor próprio)': 0, 'sem telefone': 0, 'repetido': 0}
    for x in r:
        x = x + [''] * (5 - len(x)); t = tel(x[3]); tag = x[0].upper()
        if not any(x): continue
        if tag.startswith('THB'): fora['THB (sem link ainda)'] += 1; continue
        if tag.startswith('AH'): fora['Acelera (valor próprio)'] += 1; continue
        if not t: fora['sem telefone'] += 1; continue
        if t[-8:] in vis: fora['repetido'] += 1; continue
        vis.add(t[-8:]); out.append({'nome': re.sub(r'^\s*(MP|HT)\.?\s*-\s*', '', x[1]), 'tel': t, 'base': 'Método Perfeito' if tag.startswith('MP') else 'HT34 #2'})
    return out, fora
def envia(cod, teste, ordem=''):
    ts = templates(); tpl = next((n for n in PE[cod][0] if (ts.get(n, {}).get('status'), ts.get(n, {}).get('category')) == ('APPROVED', 'UTILITY')), None)
    if not tpl: sys.exit(f'{cod}: nenhum template APPROVED/UTILITY, não saiu')
    bulk = f'ht34-{cod}' + ('-teste-' + time.strftime('%H%M%S') if teste else '')
    if not teste and os.path.exists(LOGP) and bulk in open(LOGP).read(): sys.exit('já enviado: ' + bulk)
    tst = [{'nome': n, 'tel': open(D + f).read().strip(), 'base': b} for n, f in (('Marcos', 'teste_1203'), ('Arthur', 'teste_arthur')) for b in (GP.OF if teste and cod == 'api-pit-01' else ['HT34 #2'])]
    Q = tst if teste else publico()[0] + tst
    if not teste: open(LOGP, 'a').write(json.dumps({'bulk': bulk, 'estado': 'iniciado', 'ordem': ordem}, ensure_ascii=False) + '\n')
    ms = [{'from': FROM, 'to': p['tel'], 'content': {'templateName': tpl, 'language': 'pt_BR', 'templateData': {'header': {'type': 'IMAGE', 'mediaUrl': img_url('api-pit-02b' if cod == 'api-pit-02' else cod)}, 'body': {'placeholders': [(p['nome'] or '').strip().split(' ')[0].title() or 'tudo bem']}, 'buttons': [{'type': 'URL', 'parameter': slug(cod, p['base'])}]}}} for p in Q]
    st, r = ib('POST', '/whatsapp/1/message/template', {'bulkId': bulk, 'messages': ms}); g = [m['status']['groupName'] for m in r.get('messages', [])] if isinstance(r, dict) else []
    reg = {'bulk': bulk, 'http': st, 'template': tpl, 'alvo': len(Q), 'aceitos': sum(x in ('PENDING', 'DELIVERED') for x in g), 'hora': time.strftime('%d/%m %H:%M:%S')}
    if not teste: open(LOGP, 'a').write(json.dumps(reg) + '\n')
    print(json.dumps(reg), '' if st == 200 else str(r)[:300])
if '--criar' in A2:
    ja = templates()
    for n, t in T.items():
        if n in ja: print(n, 'já existe'); continue
        s = slug('api-pit-02' if 'duvida' in n else 'api-pit-01', 'HT34 #2')
        r = ib('POST', f'/whatsapp/2/senders/{FROM}/templates', {'name': n, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'body': {'text': 'Olá, {{1}}. ' + t, 'examples': ['Maria']}, 'header': {'format': 'IMAGE', 'example': img_url('api-pit-02b' if 'duvida' in n else 'api-pit-01')}, 'buttons': [{'type': 'URL', 'text': BOT[n], 'url': SW + '{{1}}', 'example': SW + s}], 'type': 'MEDIA'}})
        print(n, r[0], (r[1].get('status'), r[1].get('category')) if r[0] < 300 else str(r[1])[:250])
if '--links' in A2:
    for n in GP.OF: GP.cria_link(slug('api-pit-01', n), GP.destino(n, 'API-INFOBIP'), f'HT34 pitch API · api-pit-01 · {n}', 'api')
    GP.cria_link(slug('api-pit-02', ''), GP.SUP, 'HT34 pitch API · api-pit-02 · equipe', 'api')
if '--status' in A2:
    ts = templates(); [print(n, ts.get(n, {}).get('status'), ts.get(n, {}).get('category')) for n in T]
if '--contar' in A2:
    q, f = publico(); import collections; print(len(q), dict(collections.Counter(p['base'] for p in q)), 'fora:', f)
if '--teste' in A2: envia(A2[A2.index('--teste') + 1], True)
if '--enviar' in A2:
    o = A2[A2.index('--ordem') + 1] if '--ordem' in A2 else ''
    if len(o) < 8: sys.exit('PITCH só sai com a ordem dele: passe --ordem "<frase do Marcos>"')
    envia(A2[A2.index('--enviar') + 1], False, o)
