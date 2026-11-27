"""tipo: script · atualizado: 2026-11-27
Template de Utilidade do onboarding pós-compra do HT34, remetente 7946: vídeo de onboarding (VSL OBRIGADO HT34, voz do Marcio) no cabeçalho,
convite para assistir ao vídeo (que tem o passo a passo do acesso à área de membros) e botão com o link direto https://holdingtotal.obv.io/login.
Só cria e manda para aprovação da Meta; não envia nada. Uso: python3 -I cria_tpl_onboarding.py [--status]"""
import json, os, sys, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
NOME = 'holding_total_2026_12_onb_video_u2'
VIDEO = 'https://drive.usercontent.google.com/download?id=1zNKHz0--foXMASwOqu2qkK3u8JxkLh08&export=download'  # 720p, 6,6 MB (pasta 01.4.2 do HT34)
LOGIN = 'https://holdingtotal.obv.io/login'
# u1 (27/11 16h20, aprovado 16h37) tinha o passo a passo no texto; ele pediu (27/11 17h15) só o convite para assistir ao vídeo, que já ensina tudo -> u2
TEXTO = ('Olá, {{1}}! Sua inscrição na Imersão Holding Total (18 a 20/12) está confirmada.\n\n'
         'Agora só falta o seu acesso à área de membros, e é por ele que você entra na sala ao vivo. Assista ao vídeo acima: nele está tudo o que você precisa fazer, em 2 minutos.\n\n'
         'Prof. Marcio')
# resposta ao botão "Já fiz o meu acesso" (ordem dele, 27/11): o link do grupo dos compradores. Mensagem de sessão (a pessoa acabou de responder), sem template.
GRUPO = 'https://sndflw.com/i/ht-34'  # campanha holding-total-2026-12 do SendFlow (grupos Imersão Online Holding Total)
RESPOSTA_JA_FIZ = ('Perfeito! Agora o passo mais importante: entre no grupo do WhatsApp da imersão. É por lá que a gente envia todos os avisos e links, inclusive o da sala ao vivo.\n\n'
                   'Entre agora: ' + GRUPO + '\n\nProf. Marcio')
BOTOES = [{'type': 'URL', 'text': 'Acessar a área de membros', 'url': LOGIN}, {'type': 'QUICK_REPLY', 'text': 'Já fiz o meu acesso'}]
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}
def req(m, u, b=None):
    r = urllib.request.Request(IB + u, data=json.dumps(b).encode() if b else None, method=m, headers=H)
    try:
        with urllib.request.urlopen(r, timeout=90) as x: return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:800]
if __name__ == '__main__':
    if '--status' in sys.argv:
        s, d = req('GET', f'/whatsapp/2/senders/{FROM}/templates')
        for t in (d.get('templates', []) if isinstance(d, dict) else []):
            if t['name'] == NOME: print(t['name'], t.get('status'), t.get('category'), t.get('id'))
        sys.exit()
    assert len(TEXTO) <= 1024 and all(len(b['text']) <= 25 for b in BOTOES)
    st = {'header': {'format': 'VIDEO', 'example': VIDEO}, 'body': {'text': TEXTO, 'examples': ['Maria']}, 'buttons': BOTOES, 'type': 'MEDIA'}
    print(req('POST', f'/whatsapp/2/senders/{FROM}/templates', {'name': NOME, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': st}))
