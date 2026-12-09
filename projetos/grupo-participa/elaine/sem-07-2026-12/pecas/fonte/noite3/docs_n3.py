"""Docs da 3ª noite (09/12), reescritos no MESMO arquivo do Drive (pasta CPL 3, criados em 25/11; regra: nunca doc novo para ajustar copy).
  python3 -I noite3/docs_n3.py ids                 -> peça, docId
  python3 -I noite3/docs_n3.py req <ID> <fim> <rev> -> JSON do documents.batchUpdate (apaga o corpo e escreve ficha, prévia, arte e copy)"""
import sys, os, json, importlib.util as u
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__))
s = u.spec_from_file_location('p3', H + '/pecas.py'); P = u.module_from_spec(s); s.loader.exec_module(P)
s = u.spec_from_file_location('em', H + '/../disparos_email.py'); E = u.module_from_spec(s); s.loader.exec_module(E)
GI = P.GIST
DOC = {'G048': '1IFLKPPhnBPsQBAaXmnAuYKpH3IQmLdAjScL2qqtHmWY', 'G049': '1ARcOyuqaGh64crGa3ULoDpaMjWb-r17B8W4e3dWPUgY', 'G050': '19fyteDACQSDMcHiOjoyMrBB8IHiAiklHAmJbLRizbiQ',
 'G051': '1w2Pq8KQb2w8eNM0Cf3DgePQTEHbxg0ShRkeRZMsW5Yw', 'G052': '1QuFQ0CYSrYvk_d4TZ_hY5zbecCYEaf3qsH6CMwVzxxM', 'G053': '1CPP29ylg2hYEj5KOPk9yRbsOi2SKjaB2FX7vxCVsI5A',
 'G054': '18pU9jKeXrGr8QZLlr1ZCK5coLbAlDJDJPlrF2fEYxuo', 'G055': '169P35JlP5AgWJs9HAJb3Vg5bmi46eczcUQ4d1uI1mGI', 'G056': '18Q0C3W-rZiVg1Jauubq8Yo3k6-H8DcrKLfDXVtpo6cI',
 'G057': '1jXqmvns_Xb65xBLj31z5hQXz6SRpUh28h0-WjEgjgJ4', 'G058': '1qA0lgoknElnWkOQl3YTLcDxhjuSEv5KoeeNblIRCfs8', 'G059': '1Z9ixK86EFKk6zkyVZE7CUU69CkMdptll7q0rOolQ8Jo',
 'G060': '1AyvfndEiZogmNRexfruH7yp34Px2yN7JUjmPxeNHZjY', 'G061': '1_AnwVtHm_eh52zqZdCx7h_RXKTl5Wh3qqIXU11z9lCo', 'G062': '1D0uguCiYerJs9Di79fxX0eM09MUHemANsw5NR7ipvOs',
 'G063': '1-UXhmEaKjbfLff0UvoGpZUmWY-FfFjQE64STnrUCReY', 'G064': '1Mr-Vl2bfBcKLkVjlMYA9NRj0X7MkPxZrqJvSbXBUuxQ', 'G065': '1clmRVBq4H342iHi8QCatmTfPSrtRYTe6Ma8oCm0Fbqo',
 'G066': '17JjN8Ew5O7xiG9o5vzBNFtQ5mYtqAK73RlHNsMKlFPg',
 'A041': '1x1FVcPqGnOKU-787Qj358IM2jdRlAQPVxXy5sb-DmgU', 'A042': '1vx7HY6tSUAuiVge8zzmWMN5PqW3oz87iiNzVhZAaRLk', 'A043': '1vuvnN63Ej5HnaeOvTC3iC7T3_HYLnK5iU7EuiIK18Nk',
 'A044': '1GN_GAJHNKCK7o2aHdPID0cu9fI-AjHZm4jPHnu_VXdw', 'A045': '1dtxnk5rApktErQHAS0nDOQihiRGbcihmtnTg_KbROy0', 'A046': '1IELtmhPjLiQE-q08spkomDTviPKBmnGL5wUM1hUMkZw',
 'E019': '1CvnQ1HKL8-cNXq8ooicPwXaRE6AB1hpxhbpPq6HFTpI', 'E020': '15YDPftZF6gvG26lkRVpMuIytr3fT_MxmDcWDioG-B0o', 'E021': '1TNV3vFlLhYPzeXldck4fHu7ZsCUOjLiPVI7MQDdfIDs',
 'E022': '1TfHaLFh3s1ny8p9LruyM6iUqFsjzFjjE4hrRGBvMMFU',
 'E039': '1bV4f74KEQugFTSlS3ou8Y0Ee4f5ByP3RbrIgkWypReU', 'E040': '173VAeqMMnu_hEadlR3WOJnq01vV2Tm7BIRl177JWfI0'}
G065_NOME = 'Seminário · Sessão aberta'
u16 = lambda t: len(t.encode('utf-16-le')) // 2
OBS = 'Fonte: roteiro do CPL 3 (24/11); horário estimado pelo minuto da fala. Revisado pelo verificador do padrão da Ana.'
def conteudo(i):
    if i in P.ACAO:
        h, tipo, t = P.ACAO[i]
        return (f'{i} · CPL 3 · 09/12 {h} · ação no grupo', f'Canal: grupos atuais do Seminário, pelo 0541 · Ação: trocar {tipo} (o SendFlow põe o #n sozinho) · Teste: aviso no Contingência · Status: REVISÃO', [], [], t)
    if i == 'G065':
        return (f'{i} · CPL 3 · 09/12 20:20 · ação no grupo · SÓ COM ORDEM', 'Canal: grupos atuais do Seminário, pelo 0541 · Ação: trocar o nome quando a Sessão abrir · Status: SÓ COM ORDEM (oferta)', [], [], G065_NOME)
    if i == 'A046':
        return (f'{i} · CPL 3 · 09/12 20:15 · API · NÃO PREPARADO', 'Canal: API Infobip (1864) · Status: NÃO PREPARADO', [], [],
                'Abertura da Sessão por API não foi preparada: template de oferta vira Marketing (R$ 0,47 por entrega) e a regra é não disparar Marketing. '
                'Quem está na API recebe o Ainda dá tempo das 20h15 (A045), que leva à live, onde a Sessão é apresentada. Se o Marcos quiser API de oferta, preparar à parte, com o custo antes.')
    if i[0] == 'G':
        if i in P.ENQ:
            h, s, *_ = P.ENQ[i]; arte = []
        else:
            h, s, _ = P.GRUPO_TODOS[i]; arte = [GI + P.nome_arq(i) + '.jpg']
        st = 'SÓ COM ORDEM (oferta)' if i in P.OFERTA else 'REVISÃO, aguardando aprovação'
        ant = ' · Também nos grupos antigos (Elaine pelo 0541, Marcio pelo 6247/6536), com link -ga/-gm' if i in P.ANTIGOS else ''
        ficha = (f'Canal: grupos atuais do Seminário, pelo 0541 · Teste: Contingência · Link: o.guardioesdolegado.com.br/{s} (live da 3ª noite) · '
                 + ('Formato: texto + enquete' if i in P.ENQ else 'Arte: GIF (MP4)') + ant + f' · Status: {st}')
        return f'{i} · CPL 3 · 09/12 {h} · grupo', ficha, [GI + f'previa_n3_{i}.jpg'], arte, P.texto_grupo(i)
    if i[0] == 'A':
        h, cod, t, s, _ = P.API[i]
        ficha = f'Canal: API Infobip (1864), inscritos (2.134 hoje às 9h) · Código: {cod} · Template: {t} (APROVADO, Utilidade, {{{{2}}}} = 3ª) · Botão: o.guardioesdolegado.com.br/{s} (YouTube) · Custo: R$ 0,08 por entrega, até R$ 171 · Status: REVISÃO'
        return f'{i} · CPL 3 · 09/12 {h} · API', ficha, [GI + f'previa_n3_{i}.jpg'], [GI + P.nome_arq(i) + '.jpg'], P.texto_api(i, 'Maria')
    e = E.P[i]; h, s = P.EMAIL[i]
    st = 'SÓ COM ORDEM (oferta: preço, prazo e garantias a confirmar)' if i == 'E022' else 'REVISÃO'
    ficha = f'Canal: e-mail ActiveCampaign, inscritos (lista 732) · Assunto: {e[4]} · Pré-cabeçalho: {e[5]} · Botão: {e[6]} → {e[7]} · Status: {st}'
    return f'{i} · CPL 3 · 09/12 {h} · e-mail', ficha, [GI + f'previa_n3_{i}.jpg'], [], E.texto(i)
def req(i, fim, rev):
    tit, ficha, prev, arte, copy = conteudo(i)
    partes = [(tit, 'HEADING_1'), ('Ficha', 'HEADING_2'), (ficha, 'NORMAL_TEXT')]
    if prev: partes += [('Prévia', 'HEADING_2'), ('​', 'IMG0')]
    if arte: partes += [('Arte', 'HEADING_2'), ('​', 'IMG1')]
    partes += [('Copy', 'HEADING_2')] + [(l if l else '', 'NORMAL_TEXT') for l in copy.split('\n')]
    partes += [('Observações da revisão', 'HEADING_2'), (OBS, 'NORMAL_TEXT')]
    q = []
    if fim > 2: q.append({'deleteContentRange': {'range': {'startIndex': 1, 'endIndex': fim - 1}}})
    txt = ''.join(p + '\n' for p, _ in partes)
    q.append({'insertText': {'location': {'index': 1}, 'text': txt}})
    q.append({'updateParagraphStyle': {'range': {'startIndex': 1, 'endIndex': 1 + u16(txt)}, 'paragraphStyle': {'namedStyleType': 'NORMAL_TEXT'}, 'fields': 'namedStyleType'}})
    ims = []; k = 1
    for p, st in partes:
        n = u16(p + '\n')
        if st.startswith('HEADING'): q.append({'updateParagraphStyle': {'range': {'startIndex': k, 'endIndex': k + n}, 'paragraphStyle': {'namedStyleType': st}, 'fields': 'namedStyleType'}})
        if st == 'IMG0': ims.append((k, prev[0], 300))
        if st == 'IMG1': ims.append((k, arte[0], 300))
        k += n
    for at, uri, w in reversed(ims):
        q.append({'deleteContentRange': {'range': {'startIndex': at, 'endIndex': at + 1}}})
        q.append({'insertInlineImage': {'uri': uri, 'location': {'index': at}, 'objectSize': {'width': {'magnitude': w, 'unit': 'PT'}}}})
    return {'documentId': DOC[i], 'requests': q, 'writeControl': {'requiredRevisionId': rev}}
if __name__ == '__main__':
    if sys.argv[1] == 'ids': [print(k, v) for k, v in DOC.items()]
    elif sys.argv[1] == 'req': print(json.dumps(req(sys.argv[2], int(sys.argv[3]), sys.argv[4]), ensure_ascii=False))
