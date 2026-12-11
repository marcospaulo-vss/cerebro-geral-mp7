"""tipo: script · atualizado: 2026-12-11
Depoimentos em vídeo de sexta 11/12 (Meteórico HT34), texto palavra por palavra do artefato do Arthur "Mensageria Onda 3 HT34"
e das mensagens dele no Slack (10/12 17h32, aprovadas). Vídeo = o arquivo do banco de depoimentos citado na peça (Drive), comprimido
para 720p (~2 a 17 MB). URLs em ~/.local/share/ht34/depo_urls.tsv.
Exclusivo (1410): 11h03 Carolina, 13h03 Giorgio, 20h03 Cesar, 22h03 Hazime. Antigos (mesmas campanhas das outras peças ga-, sem BF26/MP):
13h42 Giorgio, 19h36 Cesar, 22h36 Hazime. Variante do grupo do Método Perfeito: pendente (falta ele dizer qual é o grupo).
Uso: --teste | --agendar     Registro ~/.local/share/ht34/onda3_sex_depo.json"""
import json, os, sys, time
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv, _a = sys.argv[:1], sys.argv
import onda3_sex_gifq as Z
sys.argv = _a; S, Q = Z.S, Z.Q
U = dict(l.rstrip('\n').split('\t') for l in open(os.path.expanduser('~/.local/share/ht34/depo_urls.tsv')))
R_ = 'https://r.timeholdingbrasil.com.br/tc-'; G_ = 'https://r.holdingtotal.com.br/ga-'
AV = '_Resultados individuais. Não são promessa de resultado._'
EXC = {
 '1103': ('carolina', f'Meus amigos, quero que vocês conheçam a Carolina, que é advogada em Betim, Minas Gerais. No vídeo ela conta que chegou a *"400 e poucos mil em contratos"*, e o que fez a diferença *não foi um curso, foi o método repetido caso a caso*.\n\n{AV}\n\nO lugar no *Grupo de Orientação 2027* vale para quem se inscrever *até as 19h*: {R_}1103'),
 '1303': ('giorgio', f'Meus amigos, no vídeo de hoje eu fiz uma pergunta: *quanto vale saber captar clientes e fechar contratos de honorários de ticket alto*, de 50, 100 mil reais?\n\nO Giorgio Galego, advogado em Londrina, responde na própria voz: *"Fechamos um agora de R$ 200.000"*, e *"o mínimo foi R$ 57.000"*.\n\n{AV}\n\nEle não chegou nisso num fim de semana, chegou *com método, aplicado contrato a contrato*, e é esse método que eu passo inteiro no Holding Total. O lugar no *Grupo de Orientação 2027* vale *até as 19h*: {R_}1303'),
 '2003': ('cesar', f'Meus amigos, para quem está decidindo agora à noite, ouçam o Cesar, advogado em Alegrete, no Rio Grande do Sul. Ele conta no vídeo um contrato com *"honorários de 240 e poucos mil"*.\n\n{AV}\n\nO lugar no *Grupo de Orientação 2027* vale para quem se inscrever *até as 23h59*: {R_}2003'),
 '2203': ('hazime', f'Meus amigos, para quem ainda não fez a primeira holding e acha que é cedo: a Hazime, advogada em Ponta Porã, no Mato Grosso do Sul, conta no vídeo que *o primeiro contrato dela foi de R$ 45 mil*, e que estava fechando outro de *R$ 100 mil*.\n\n{AV}\n\n*O primeiro é o mais difícil*, e é por isso que ele precisa de método. Faltam menos de duas horas: {R_}2203'),
}
ANT = {
 '1342': ('giorgio', f'Meus amigos, quanto vale saber captar clientes e fechar contratos de honorários de ticket alto, de 50, 100 mil reais?\n\nO Giorgio Galego, advogado em Londrina, responde na própria voz: *"Fechamos um agora de R$ 200.000"*, e *"o mínimo foi R$ 57.000"*.\n\n{AV}\n\nEle não chegou nisso num fim de semana. Chegou *com método, aplicado contrato a contrato*, e é esse método que eu passo inteiro no Holding Total, *de 18 a 20 de dezembro*, ao vivo pelo Zoom: {G_}1342'),
 '1936': ('cesar', f'Meus amigos, para quem vai decidir agora à noite, depois do escritório, ouçam o Cesar, advogado em Alegrete, no Rio Grande do Sul. Ele conta no vídeo um contrato com *"honorários de 240 e poucos mil"*.\n\n{AV}\n\nO Holding Total é *de 18 a 20 de dezembro*, ao vivo pelo Zoom, por *R$ 297 à vista ou 12x de R$ 32*: {G_}1936'),
 '2236': ('hazime', f'Meus amigos, antes de encerrar o dia, uma palavra para quem ainda não fez a primeira holding e acha que é cedo. A Hazime, advogada em Ponta Porã, no Mato Grosso do Sul, conta no vídeo que *o primeiro contrato dela foi de R$ 45 mil*, e que estava fechando outro de *R$ 100 mil*.\n\n{AV}\n\n*O primeiro é o mais difícil*, e é por isso que ele precisa de método. A turma de 18 a 20 de dezembro está com a inscrição aberta: {G_}2236\n\n_Holding Familiar é método, não é improviso._\n\nForte abraço,\nProf. Marcio'),
}
vid = lambda n, t: {'type': 'videoMessage', 'message': {'video': {'url': U[n]}, 'caption': t, 'mimetype': 'video/mp4'}}
PECAS = sorted([(h, 'exc', n, t) for h, (n, t) in EXC.items()] + [(h, 'ant', n, t) for h, (n, t) in ANT.items()])
assert all('aula' not in t.lower() for *_, t in PECAS)
REG = os.path.expanduser('~/.local/share/ht34/onda3_sex_depo.json'); R = json.load(open(REG)) if os.path.exists(REG) else {}
def salva(): json.dump(R, open(REG, 'w'), indent=1)
a = sys.argv
if '--teste' in a:
    ms = [{'type': 'extendedTextMessage', 'message': {'text': '*PRÉVIA 3 · HT34 · SEXTA 11/12 · DEPOIMENTOS EM VÍDEO*\nOrdem de horário. 🟠 GRUPO ATUAL = exclusivo (1410). ⚪ GRUPO ANTIGO = antigos do Marcio (sem os do Método Perfeito). A 1ª linha de cada legenda é só desta prévia.'}}]
    for h, o, n, t in PECAS:
        rot = '🟠 GRUPO ATUAL (exclusivo)' if o == 'exc' else '⚪ GRUPO ANTIGO'
        ms.append(vid(n, f'[PRÉVIA · {h[:2]}h{h[2:]} · {rot} · {n}]\n\n{t}'))
    print('teste', Q.post({'releaseId': 'JdyS5RoWxQk57twFG9Im', 'accountsFrom': 'accounts', 'accounts': ['KQXPt5wwslHavxEWlJJ7'], 'to': {'type': 'groups', 'ids': ['120363409772085182']}, 'data': {'messages': ms},
                           'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 8, 'max': 15}}}))
if '--agendar' in a:
    for h, o, n, t in PECAS:
        if o == 'exc':
            p = 'exc-' + h
            if p in R: continue
            r = Q.post({'releaseId': Q.REL_EXC, 'accountsFrom': 'accounts', 'accounts': [Q.C1410], 'to': {'type': 'groups', 'ids': Q.GIDS_EXC}, 'data': {'messages': [vid(n, t)]}, 'scheduledTo': S.iso(h),
                        'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}}})
            R[p] = r.get('id') or str(r); salva(); print(p, R[p], flush=True); time.sleep(5); continue
        for conta, rid, nome, gids, opt in Z.alvos(h, False):
            p = f'ant-{h}-{rid}'
            if p in R: continue
            r = Q.post({'releaseId': rid, 'accountsFrom': 'accounts', 'accounts': [conta], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': [vid(n, t)]}, 'options': opt, 'scheduledTo': S.iso(h)})
            R[p] = r.get('id') or str(r); salva(); print(p, nome, len(gids), R[p], flush=True); time.sleep(8)
