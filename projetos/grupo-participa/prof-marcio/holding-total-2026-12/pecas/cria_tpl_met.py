"""tipo: script · atualizado: 2026-12-11
Templates de Utilidade (7946) da API do Meteórico da base (Onda 3 HT34, grupo "Holding em 2027"). Reescritos em tom de aviso
(regra: Marketing vira Utilidade), sem citar Holding Total, botão para sndflw.com/l/holding-2027-ap (link do grupo, medido no SendFlow).
Cobrem as 6 mensagens do artefato do Arthur: convite (ter 18h), vídeo 2 (qua 12h), vídeo 3 (qui 12h), porta fechando (qui 21h e sex 7h).
A fecha_u1 voltou como MARKETING (08/12 18h10); a fecha_u2 é a versão Utilidade (sem conteúdo nem promessa, só o prazo).
Uso: python3 -I cria_tpl_met.py [--status]"""
import json, os, sys, urllib.request, urllib.error
D = os.path.expanduser('~/.config/infobip/')
IB, IK = 'https://8k6q23.api-us.infobip.com', open(D + 'api_key').read().strip()
FROM = open(D + 'remetente_7946').read().strip()
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
LINK = 'https://sndflw.com/l/holding-2027-ap'
G = 'o grupo fechado "Holding em 2027", liberado para alunos e ex-alunos do Prof. Marcio'
TPL = {
 'holding_total_2026_12_met_convite_u1': f'Olá, {{{{1}}}}. Aviso referente ao seu cadastro de aluno: o seu acesso ao grupo fechado "Holding em 2027" está liberado.\n\nNo grupo estão os vídeos sobre as mudanças no modelo de três células. Na sexta, 11/12, às 9h, o Prof. Marcio explica lá o que mudou.\n\nO grupo fecha para novas entradas na sexta, 11/12, às 8h30. Toque em Entrar no grupo para acessar.',
 'holding_total_2026_12_met_video2_u1': f'Olá, {{{{1}}}}. Atualização sobre {G}: o vídeo 2, "O fisco mudou de comportamento", já está disponível.\n\nO grupo fecha para novas entradas na sexta, 11/12, às 8h30. Toque em Entrar no grupo para acessar.',
 'holding_total_2026_12_met_video3_u1': f'Olá, {{{{1}}}}. Atualização sobre {G}: o vídeo 3 já está disponível. Amanhã, 11/12, às 9h, o Prof. Marcio explica no grupo o que mudou no modelo de três células.\n\nO grupo fecha para novas entradas amanhã, às 8h30. Toque em Entrar no grupo para acessar.',
 'holding_total_2026_12_met_fecha_u2': f'Olá, {{{{1}}}}. Informação sobre o seu acesso de aluno ao grupo "Holding em 2027": o prazo de entrada termina na sexta, 11/12, às 8h30.\n\nSe ainda não entrou, toque em Entrar no grupo.',
 'holding_total_2026_12_met_fecha_u1': f'Olá, {{{{1}}}}. Aviso sobre {G}: ele fecha para novas entradas na sexta, 11/12, às 8h30. Às 9h, o Prof. Marcio explica no grupo o que mudou no modelo de três células.\n\nToque em Entrar no grupo para acessar.'}
IMG = 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/0e06ad4f-d173-41cf-8915-ccc777f54fdf/ht34-met-convite-api.jpg'  # GIF parado do convite (artes/gif/met_grupo_1800.jpg)
TPL['holding_total_2026_12_met_convite_u1i'] = TPL['holding_total_2026_12_met_convite_u1']  # mesma copy, com imagem (ordem dele 08/12 18h40)
TPL['holding_total_2026_12_met_video2_u1i'] = TPL['holding_total_2026_12_met_video2_u1']  # com imagem (ordem dele 09/12 10h20: imagem em grupo e API)
IMGI = {'holding_total_2026_12_met_video2_u1i': 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/55ad64a0-adf3-4fae-b35b-c181b4810cdd/ht34-met-video2-api.jpg'}
TPL['holding_total_2026_12_met_sex0703_u1'] = 'Bom dia, {{1}}. Lembrete do grupo dos alunos do Prof. Marcio: a explicação começa hoje às 9h e a entrada no grupo fecha às 8h30. Para entrar, use o botão abaixo.'  # Arthur msg 22 (10/12 15h39), API sex 07h03
TPL['holding_total_2026_12_met_vsl_u1i'] = 'Olá, {{1}}. Aviso do grupo dos alunos do Prof. Marcio: o vídeo das 9h, em que ele explica o que mudou no modelo de três células, segue disponível. Vale assistir do começo.\n\nPara assistir, toque em Assistir ao vídeo.'  # ordem do Marcos 11/12 09h4x: API para a VSL, imagem do grupo 10h33
IMGI['holding_total_2026_12_met_vsl_u1i'] = 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/f9ab67c9-31d1-4684-8410-fabbb3799338/ht34-api-vsl-1000.jpg'
BOTAO = {'holding_total_2026_12_met_vsl_u1i': ('Assistir ao vídeo', 'https://o.holdingtotal.com.br/assista-do-comeco-ap')}
TPL['holding_total_2026_12_met_vsl_u2'] = 'Olá, {{1}}. Informação sobre o seu acesso de aluno: o vídeo do Prof. Marcio publicado hoje, 11/12, às 9h, está disponível na página abaixo.\n\nPara acessar, toque em Acessar o vídeo.'  # vsl_u1i voltou MARKETING 10h00; u2 só texto, tom de aviso
BOTAO['holding_total_2026_12_met_vsl_u2'] = ('Acessar o vídeo', 'https://o.holdingtotal.com.br/assista-do-comeco-ap')
def req(url, b=None):
    r = urllib.request.Request(url, data=json.dumps(b).encode() if b else None, method='POST' if b else 'GET', headers=H)
    return json.loads(urllib.request.urlopen(r, timeout=60).read())
def existentes(): return {t['name']: t for t in req(f'{IB}/whatsapp/2/senders/{FROM}/templates')['templates']}
if __name__ == '__main__':
    ja = existentes()
    for nome, txt in TPL.items():
        if nome in ja or '--status' in sys.argv: continue
        s = {'body': {'text': txt, 'examples': ['Maria']}, 'type': 'TEXT', 'buttons': [{'type': 'URL', 'text': BOTAO.get(nome, ('Entrar no grupo', LINK))[0], 'url': BOTAO.get(nome, ('Entrar no grupo', LINK))[1]}]}
        if nome.endswith('_u1i'): s['type'] = 'MEDIA'; s['header'] = {'format': 'IMAGE', 'example': IMGI.get(nome, IMG)}
        try: d = req(f'{IB}/whatsapp/2/senders/{FROM}/templates', {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': s}); print(nome, 'enviado', d.get('status'), d.get('category'))
        except urllib.error.HTTPError as e: print(nome, 'ERRO', e.code, e.read().decode()[:300])
    ja = existentes()
    for nome in TPL: t = ja.get(nome, {}); print(nome, t.get('status', '-'), t.get('category', '-'))
