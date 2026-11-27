"""tipo: script · atualizado: 2026-11-27
Template de Utilidade do onboarding pós-compra do HT34, remetente 7946: vídeo de onboarding (VSL OBRIGADO HT34, voz do Marcio) no cabeçalho,
passo a passo do acesso à área de membros (check-in) e botão com o link direto https://holdingtotal.obv.io/login.
Só cria e manda para aprovação da Meta; não envia nada. Uso: python3 -I cria_tpl_onboarding.py [--status]"""
import json, os, sys, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
NOME = 'holding_total_2026_12_onb_video_u1'
VIDEO = 'https://drive.usercontent.google.com/download?id=1zNKHz0--foXMASwOqu2qkK3u8JxkLh08&export=download'  # 720p, 6,6 MB (pasta 01.4.2 do HT34)
LOGIN = 'https://holdingtotal.obv.io/login'
TEXTO = ('Olá, {{1}}! Sua inscrição na Imersão Holding Total (18 a 20/12) está confirmada.\n\n'
         'Falta um passo: o seu check-in na área de membros. Só entra na sala ao vivo quem fez esse acesso, então faça agora. No vídeo acima eu mostro tudo em 2 minutos:\n\n'
         '1. Toque no botão abaixo.\n2. Entre com o mesmo e-mail da compra.\n3. Na primeira vez, a senha é 12345678.\n4. Crie a sua senha, assine o acordo e toque em Entrar no grupo.\n\nProf. Marcio')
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
