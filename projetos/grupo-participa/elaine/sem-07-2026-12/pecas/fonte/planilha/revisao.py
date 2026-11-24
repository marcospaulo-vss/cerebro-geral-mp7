#!/usr/bin/env python3
# 24/11: colunas de revisão (Y a AD) em API, E-MAIL, GRUPO, LIGAÇÃO e SMS; etapa AQUECIMENTO; faltam 5 a 1 no GRUPO e no E-MAIL; abas REVISÃO e MATERIAIS; LIVES de aquecimento.
# As linhas e abas foram criadas antes pelo conector. Só preenche o que está vazio. Uso, da raiz: python3 -I <este arquivo>
import json, subprocess
M = '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE'
def pl(op, *a):
    r = subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', op, M, *[x if isinstance(x, str) else json.dumps(x, ensure_ascii=False) for x in a]], capture_output=True, text=True)
    j = json.loads(r.stdout or '{"ok":false}')
    if not j.get('ok'): print('ERRO', op, a[0], r.stdout[:300], r.stderr[-200:])
    return j.get('r')
D = lambda i: 'https://docs.google.com/document/d/' + i + '/edit'
GR = {'CPL 1': {'Nome e descrição': '1baRFbHesk3Km6sI_Nmr7QTSHDjnysauKOrY8sE76Jr4', 'É hoje': '1Is3Djdlhi4wHHQUaDEpA1LvJFh6ouI6Y825mvFzql4A', 'Vídeo do dia': '17wZawwqc-PuRw9RW6jLiY0DaRVtanbVrcEt_sxwTCPQ', 'Começou': '1gCgwyQfys1O3zLg-MHJN5T3Amow5jvEXk2gAlzcMuJY', '20:10': '1pE-tSHlDUZ0Iuv_Y4rlZWWtss2BxZNFU2bEB_cXEEDg', 'Ainda dá tempo': '1njt4OgLKYKji9-0WygAyXX0k1fCLMpRAtnYlYIdLIpU'},
 'CPL 2': {'Nome e descrição': '16Vcu5BxbcA0P6Nensu6oqpCePC-we3psSVUbBsdSQjQ', 'Vídeo do dia': '1Qp85wCvwltSrcntT06ah7IWLTS0JA-HsTdS_fm0wymQ', 'Falta 1 hora': '128U8EaJRGc9jUIL9itoLRju5gI6nPte1NycKsGngaNc', 'Começou': '179FlyxGLFPYtY6mcKd_L5pGa0qg_7hBIj2TD5PZP49c', '20:10': '1wQ0987XHI-d1ZCWQyEIVh-8VVb7Y33Ly5mJFFBUgEvM'},
 'CPL 3': {'Nome, foto': '1durtaYafS2CBhb7liveTUW3jQZR6UDCoh2NbGRJjNn4', 'Falta 1 hora': '110nWlM8xRkrP_eMn5TA9UHygwBQkVYRkR-0FMXDEw-w', 'Nome do grupo · começou': '1lSb4W5ZghKRD6iyxeppuDh0q8jt3_oJNfet4UbP_1hs', 'Começou': '1HV74Z5QN4TJlpLFmZ_4FKBrPTYFdr_5dD-Zq25IDyl0', '20:10': '1yb9r98VITt1JBB4QkS44R7tKtPa_VqFyrzSTHiaXswA', 'Ainda dá tempo': '1tFh7225TRo2RyL-8y7a1jQmKpfsDIjgR24YoFVcKXkM', 'Abertura da Sessão': '1NiBZvo5LgWv3UvTB6mknTBdlVR5dOuu11WThOJwW_ek'},
 'CPL 4': {'Nome e descrição': '1RRDZZZmhzWHhhG2g3_2MH7XUUdpEcka9aT6KRHnbn5U', 'Assista com a família': '15HU6TJnolt44y9swHEzfFzN4X6IXR5vTSYmwx56kc24', 'Falta 1 hora': '17-S7beKEu5S1L5H3gDRJZrgeypMw4DAHbXd-nYL-LOU', 'Começou': '1wzFm4dMZhjOv7fr7QgAFRHVcvtYrH23KJ_5JUqbKUxs', '20:10': '1xCwq2KDpHS9S-bh2Bf19vMjKvlYcQWpb8A7R6rn5o2g', 'Abertura da Sessão': '1eN4QYrMFpgn6kLPfeC39S9rj-jhcZyqduDmsQ45CEk0'},
 'CPL 5': {'É hoje': '1ix0jt2pPdNNfE9EWJnZ3ex80eAGQGiFUGlRfe8Xn39Q', 'A sala está aberta': '1v7FU6x_fXnnJdylh1aWSFp9tGuk_A0N09DUzuEXjZqE', 'Começou': '1IU_w7m1Tql34EbaTyXq-GKtad5vINamLqjMpYQuxoNw'}}
EM = {'CPL 1': ('18O3pnx2QQP_KdqWZxjFUMs7qQdOtgocuo7b3tcRoTcg', '1KBfekAFAHvxsUv6il1-BEPmQcU4S9SkZ2tgB9f6j0w8'), 'CPL 2': ('1ceUOiFbCjGHyFFuv0mKgw_pQYnaYx1KtvKMpw-Xl0aw', '15mtIZQ05YXQWHW09i-GBHOmcQo9bQVMzUEONz_iHNuc'), 'CPL 3': ('1oecfyDM5C_IYoFVlK1ucjUzOYozICEkGfBQ5gRn4I3c', '1oOXk4_0AZkxNTHZE6IbT4U1oxqA2vNQeeTi7KetvclM'), 'CPL 4': ('1iPIQB6kk88_fS-3QWEB-omsfeAxVYhUxf4HARzmjMGw', '19Sk-uB4Gh2lzrlfm4mXwiCO4w2wQOcrGXZdm3dji0UE'), 'CPL 5': ('1c8msFDOwqPGwhs35zswVsNwsI8q1z0_KX9Yptzatezo', '1VQhFgdheu3r_cBEsohweo4oUboTf0Upu5ujr6jUMnR8')}
SM = {'CPL 1': '1M4DXs93i_IWOXXVQCleGnnaYMx35arR4xk4NbVSmHAM', 'CPL 2': '11k0u2FUw5OamkWGFsa_UNqK3U9S4p5T2GOvYQ6wPeBk', 'CPL 3': '14O2yd3m_VJ-6JwsbnPEgoN2NM5JEHfQp1a-kB2-iyTY', 'CPL 4': '1s0d1Dn-cFoZDHaNkzmebqGdJCBpBOG3q1mQ5_E1FvjQ', 'CPL 5': '1CmCAKs9fHWWqBt2BM82NEzyzh7uk1Sc7MMh2ziQeSw8'}
CONT, CONTE, LIGT = '1kpnkZJ1wu8PdSvsuv3dmf8CBW7LLcZ7jFzD-UCV2sTk', '1OLQXvy6SILr_HDTEySQrUiPyWFeHljBvwcqn3sdZCag', '1JXP4Ntw5lhBw-Xm_J8MsTCavdXAxQuwS_ycHDtS5fmM'
def modelo(canal, e, hora, p):
    if canal == 'GRUPO':
        if e.startswith('FALTAM'): return CONT
        g = GR.get(e, {})
        if p.startswith('10 em 10'): return g.get(hora)
        return g.get(p) or next((v for k, v in g.items() if p.startswith(k) and k not in ('Começou',)), None)
    if canal == 'E-MAIL':
        if e.startswith('FALTAM'): return CONTE
        if e == 'AQUECIMENTO': return '1Lqij55zaIo2f1xYxx6x-SKqWxmEaZxFw-rIjK-9JK6Y'
        if e in EM and p == 'É hoje': return EM[e][0]
        if e in EM and p == 'Começou': return EM[e][1]
        if e == 'CPL 3' and p.startswith('Abertura'): return '1Q33nNZb4h3fptwrWq3ichYuQABXyZSfw_5-_e2J6BAo'
    if canal == 'SMS': return SM.get(e)
    if canal == 'LIGAÇÃO': return LIGT
pl('gravar', 'CONFIG!H15', [['REPROVADO']])
pl('gravar', 'API!A21:C26', [['AQUECIMENTO', '', '']] * 6); pl('gravar', "'E-MAIL'!A8:C13", [['AQUECIMENTO', '', '']] * 6)
pl('gravar', 'API!A5', [['="ANTES DO SEMINÁRIO  ·  recuperação, aquecimento e faltam 5 a 1          "&COUNTIF(H7:H36;"ENVIADO")&" de "&COUNTIF(D7:D36;"?*")&" enviadas"']])
pl('gravar', "'E-MAIL'!A5", [['="ANTES DO SEMINÁRIO  ·  recuperação, aquecimento e faltam 5 a 1          "&COUNTIF(H7:H18;"ENVIADO")&" de "&COUNTIF(D7:D18;"?*")&" enviadas"']])
FT = {5: 'Faltam 5 dias', 4: 'Faltam 4 dias', 3: 'Faltam 3 dias', 2: 'Faltam 2 dias', 1: 'Falta 1 dia'}
for i, k in enumerate((5, 4, 3, 2, 1)):
    for aba, n, h in (('GRUPO', 11 + 2 * i, '11:00'), ('E-MAIL', 14 + i, '12:00')):
        l = pl('ler', f"'{aba}'!A{n}:H{n}")[0]
        if l[0] == f'FALTAM {k}' and not l[3]: pl('gravar', f"'{aba}'!C{n}:D{n}", [[h, FT[k]]]); pl('gravar', f"'{aba}'!H{n}", [['PENDENTE']])
        else: print('pulei', aba, n, l[:4])
CAB = ['ID DA PEÇA', 'REVISÃO', 'OBSERVAÇÕES DA REVISÃO', 'MODELO DE SETEMBRO']
for aba, pre, ult in (('API', 'A', 79), ('E-MAIL', 'E', 53), ('GRUPO', 'G', 127), ('LIGAÇÃO', 'L', 17), ('SMS', 'S', 25)):
    v = pl('ler', f"'{aba}'!A1:AD{ult}"); Y = []; n = 0; regra = []
    for i, l in enumerate(v, 1):
        l = l + [''] * (30 - len(l))
        if l[0] == 'ETAPA':
            Y.append(CAB + (['GRUPOS ANTIGOS', 'LINK NOS ANTIGOS'] if aba == 'GRUPO' else ['', ''])); regra.append({'r': f"Y{i}:{'AD' if aba=='GRUPO' else 'AB'}{i}", 'fundo': '#2F2F2F', 'cor': '#FFFFFF', 'negrito': True, 'tam': 9})
            if aba in ('LIGAÇÃO', 'SMS'):
                pl('gravar', f"'{aba}'!T{i}:X{i}", [['ROTEIRO DA LIGAÇÃO' if aba == 'LIGAÇÃO' else 'TEXTO DO SMS', 'CÓDIGO DA LISTA', 'LINK DA ARTE', 'ESTRATÉGIA', 'APRENDIZADO']]); regra.append({'r': f'T{i}:X{i}', 'fundo': '#2F2F2F', 'cor': '#FFFFFF', 'negrito': True, 'tam': 9})
        elif l[1] or l[0] in ('RECUPERAÇÃO', 'AQUECIMENTO', 'CAPTAÇÃO') or l[0].startswith('FALTAM'):
            n += 1; m = modelo(aba, l[0], l[2][:5], l[3]) if l[3] else None
            ant = ('NÃO VAI' if l[3].startswith('Nome') else 'PENDENTE') if aba == 'GRUPO' and l[3] else ''
            Y.append([l[24] or f'{pre}{n:03d}', l[25], l[26], f'=HYPERLINK("{D(m)}";"abrir modelo")' if m else '', l[28] or ant, l[29]])
        else: Y.append([''] * 6)
    pl('gravar', f"'{aba}'!Y1:AD{ult}", Y); pl('formatar', aba, {'regras': regra, 'larguras': [[25, 90], [26, 190], [27, 300], [28, 130], [29, 130], [30, 220]] + ([[20, 320], [21, 110], [22, 130], [23, 160], [24, 200]] if aba in ('LIGAÇÃO', 'SMS') else [])}); print(aba, n, 'peças e vagas')
# REVISÃO e MATERIAIS
pl('gravar', 'REVISÃO!A1:J4', [['✅ REVISÃO · Seminário de Estruturação Patrimonial'] + [''] * 9, ['Cada decisão tomada na aba Aprovação do painel, na ordem. O robô grava; não precisa preencher.'] + [''] * 9, [''] * 10, ['QUANDO', 'QUEM', 'DECISÃO', 'CANAL', 'FASE', 'DIA E HORA', 'PEÇA', 'OBSERVAÇÃO', 'SITUAÇÃO', 'ID DA PEÇA']])
T = 'https://app.clickup.com/t/'; DR = 'https://drive.google.com/drive/folders/'; F = lambda i: 'https://drive.google.com/file/d/' + i + '/view'
MT = [['Identidade', 'Brandbook e logos do Seminário', DR + '1yM_ho3Z9CCf3H5hDS0FB83yLf8eh13iF', 'PRONTO', 'Drive', ''],
 ['Identidade', 'Abertura, encerramento, vinheta e cronômetro', T + '17tya50yzvv', 'EM ANDAMENTO', 'Matheus, Ramon e Ana', 'Tarefa no ClickUp'],
 ['Identidade', 'Criativos novos do Seminário', T + '17tya50yzvb', 'A FAZER', 'Ramon', 'Tarefa no ClickUp'],
 ['Roteiros', 'Roteiros dos CPLs 1, 2 e 3', T + '17tya50yn8g', 'A FAZER', 'Ana Vieira', 'A tarefa diz que há versão em gp-operacoes/projetos/2026-12-seminario-elaine/roteiros; a pasta não está no repositório em 24/11'],
 ['Roteiros', 'Lives de aquecimento no Instagram (25/11, 30/11 e 02/12)', T + '17tya50yn8e', 'A FAZER', 'Ana Vieira', 'Tema e título ainda não definidos'],
 ['Roteiros', 'Vídeos do YouTube (26/11, 01/12 e 03/12)', T + '17tya50yn8f', 'A FAZER', 'Ana Vieira', 'Tema e título ainda não definidos'],
 ['Roteiros', 'Salas das lives dos CPLs no YouTube', T + '17tya50yn8b', 'EM ANDAMENTO', 'Gabriel Mello', 'Daqui sai o link de cada encontro'],
 ['Roteiros', 'Slides dos encontros', '', 'NÃO ENCONTRADO', '', 'Nada no Drive nem no ClickUp em 24/11'],
 ['Ligação', 'Roteiros das ligações de setembro (CPL 1, 2 e 3)', D(LIGT), 'MODELO', 'Setembro', 'Citam 20h e o seminário anterior: regravar'],
 ['Ligação', 'Roteiro da ligação do CPL 4', D('1BLHQu5clmldRNiQPj9fISfaTVGFIX5mrppT2_jJKQJI'), 'MODELO', 'Setembro', ''],
 ['Ligação', 'Áudio do CPL 1', F('1ZOyg-lAoBevNSrJJZ9HhkjPtj6_1rfym'), 'MODELO', 'Setembro', ''], ['Ligação', 'Áudio do CPL 2', F('17CalBdkSFkBuwxSlz74QX-5L_TmufXTx'), 'MODELO', 'Setembro', ''], ['Ligação', 'Áudio do CPL 3', F('1kCEg-L2xx9oHbaQ5yV-DCwmPAEC4SznT'), 'MODELO', 'Setembro', ''],
 ['Copies', 'Copies do onboarding (API e e-mail)', DR + '1ojnHwtS5gkNzOGJNQzfu2FsDoRP5D-dr', 'PRONTO', 'Mensageria', 'No ar desde 24/11'],
 ['Copies', 'Grupo: todas as peças de setembro', DR + '1ku_tSRar2_tcnwzU6mE-gzO-witQmn4S', 'MODELO', 'Setembro', ''], ['Copies', 'E-mail: todas as peças de setembro', DR + '1nknS0GXtm4qWwKZl33W37GdGZ1wZ3_rM', 'MODELO', 'Setembro', ''], ['Copies', 'SMS: todas as peças de setembro', DR + '1cwSHOZ_cLd0DU7wYHCYDZkufxelxZI_U', 'MODELO', 'Setembro', ''], ['Copies', 'Contagem regressiva no grupo (faltam 5 a 1)', D(CONT), 'MODELO', 'Setembro', ''],
 ['Controle', 'MENSAGERIA', 'https://docs.google.com/spreadsheets/d/' + M + '/edit', 'PRONTO', 'Mensageria', ''], ['Controle', 'Planilha de leads', 'https://docs.google.com/spreadsheets/d/1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ/edit', 'PRONTO', 'Mensageria', ''], ['Controle', 'Pasta das listas (acesso restrito)', DR + '11fpfizdAOk2rrq6lF6Y862YmzOPe75sI', 'PRONTO', 'Mensageria', ''], ['Controle', 'Página de inscrição', 'https://guardioesdolegado.com.br/ak1', 'CONFERIR', 'Luis Fernando', 'Tarefa pede trocar 20h por 19h30']]
pl('gravar', f'MATERIAIS!A1:F{4+len(MT)}', [['📁 MATERIAIS · Seminário de Estruturação Patrimonial'] + [''] * 5, ['Tudo o que existe para este Seminário e o que ainda falta. Aparece na aba Materiais do painel.'] + [''] * 5, [''] * 6, ['GRUPO', 'MATERIAL', 'LINK', 'SITUAÇÃO', 'COM QUEM', 'OBSERVAÇÃO']] + MT)
for a, u, larg in (('REVISÃO', 'J', [[1, 130], [2, 140], [3, 130], [4, 90], [5, 110], [6, 120], [7, 240], [8, 340], [9, 150], [10, 90]]), ('MATERIAIS', 'F', [[1, 110], [2, 330], [3, 260], [4, 130], [5, 170], [6, 380]])):
    pl('formatar', a, {'regras': [{'r': f'A1:{u}1', 'fundo': '#612C00', 'cor': '#FFFFFF', 'negrito': True, 'tam': 14}, {'r': f'A2:{u}2', 'fundo': '#FFF1E5', 'cor': '#612C00', 'tam': 10}, {'r': f'A4:{u}4', 'fundo': '#2F2F2F', 'cor': '#FFFFFF', 'negrito': True, 'tam': 9}], 'larguras': larg, 'congelar': 4})
v = pl('ler', 'LIVES!A5:H30'); tem = {(l[0], l[1]) for l in v}; n = 5 + sum(1 for l in v if l[0])
L = [['AQUECIMENTO', d, '', 'Tema a definir', '', 'Instagram', 'A CONFIRMAR', 'Data da tarefa 17tya50yn8e; horário e tema pendentes (Ana)'] for d in ('25/11/2026', '30/11/2026', '02/12/2026')] + [['VÍDEO', d, '', 'Tema a definir', '', 'YouTube', 'A CONFIRMAR', 'Data da tarefa 17tya50yn8f; tema pendente (Ana)'] for d in ('26/11/2026', '01/12/2026', '03/12/2026')]
L = [x for x in L if (x[0], x[1]) not in tem]
if L: pl('gravar', f'LIVES!A{n}:H{n+len(L)-1}', L)
print('ok')
