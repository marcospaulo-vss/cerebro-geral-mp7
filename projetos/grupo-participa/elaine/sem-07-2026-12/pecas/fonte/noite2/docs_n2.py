"""Docs da 2ª noite (08/12), reescritos no MESMO arquivo (regra: nunca doc novo para ajustar copy).
  python3 -I noite2/docs_n2.py ids                 -> peça, docId
  python3 -I noite2/docs_n2.py req <ID> <fim> <rev> -> JSON do documents.batchUpdate (apaga o corpo e escreve ficha, prévia, arte e copy)"""
import sys, os, json, importlib.util as u
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__))
s = u.spec_from_file_location('p2', H + '/pecas.py'); P = u.module_from_spec(s); s.loader.exec_module(P)
s = u.spec_from_file_location('em', H + '/../disparos_email.py'); E = u.module_from_spec(s); s.loader.exec_module(E)
GI = P.GIST
DOC = {'G035':'1K2WKfRt_XyH8CEt0BoTl9eSdAvtI4r6KJOwF_gOSICA','G036':'1N2a9v2gr6TzMoTLdK9FwQ1J_oU2gNt6xOqtNn_D0CNw','G037':'1tDrzAyjtQsYQt2pspvqdZrktsNGpjIK8aIuriDkDWCk',
 'G039':'19Kw3AAhO0XxcQ1A0NoOP3Uw3wrWrtAtOeFbxBlrualg','G040':'1cxQ56BaRXgeppNUJdvp26_wsnKA610HFU3EqKKZQGfA','G041':'1DX04ScY_husCqPunhMPvdnFsMf5_4vg8BUJyNHZejZQ',
 'G042':'1fiMBgBWqMyziKOA3GpYbWpLb8U_CZKML-X5kRNhrqyE','G043':'1m9niDYmttIbJcMYy69qXhz0HVQPU-yzkx7Nr4LBQ0j4','G044':'1aIGdQwe-cq86Zg0LhPe9m4xTPs6iFLjGxBmfo9d6Kjk',
 'G045':'10yon5iV3wdJibculZ4lMsHZ5lPAeakHGzAchRJoLwXk','G046':'1yinYaQBCtv2tnJW5vs5afI66fZ7c3-szDqKuqv5Z73g','G047':'1zvsTAE-vixn0Kv2jIKGmO8YpYGlnQouZadVt_m7F-Y0',
 'A037':'1KZ9IjEQZCn0PST7mXwqyvxVgxxS1XtBPLgOfYxGgD74','A038':'1QYuOrVKDu0uRPpE4Itu8w-yl3WEc0GxkclA1MlAaFfM','A039':'1t1DXnRqgQzjtlA-bjHM4i6HC2xzRmzVetef2e4amjTc',
 'A040':'1WrCjbmFqstwvFu7eNpL70I609cOpMTFENxIZRk1grjk','E017':'1TR43N3qpjCXzIdS7Pi-yjA1RHVs8VEqW9cUMw4LCzVs','E018':'1A7EqJvOz2Vr0BgvSEnuzrdUU0kKGJwQ4XUgIS4wDTwg',
 'E037':'1llssDdZx8-GBE2pC5krF1XIp3aMu676y840ptXnJYzY','E038':'1OCbXLFpfavBi78YmffSd3i7YfvIeGzQbmTQFOMXzyqk'}
u16 = lambda t: len(t.encode('utf-16-le')) // 2
def conteudo(i):
    if i[0] == 'G':
        h, s, _ = P.GRUPO[i]
        tit = f'{i} · CPL 2 · 08/12 {h} · grupo'
        ficha = f'Canal: grupos atuais do Seminário (1223/0541) · Teste: Contingência · Links: o.guardioesdolegado.com.br/{s} (live) e /resumo-{s} (central) · Arte: GIF (MP4) · Status: REVISÃO, aguardando aprovação'
        return tit, ficha, [GI + f'previa_n2_{i}.jpg'], [GI + P.nome_arq(i) + '.jpg'], P.texto_grupo(i)
    if i[0] == 'A':
        h, cod, t, r, s, _ = P.API[i]
        tit = f'{i} · CPL 2 · 08/12 {h} · API'
        ficha = f'Canal: API Infobip (1864), inscritos · Código: {cod} · Template: {t} (em análise, Utilidade); reserva aprovada: {r} · Botões: o.guardioesdolegado.com.br/{s} (YouTube) e /resumo-{s} (central) · Custo: R$ 0,08 por entrega · Status: REVISÃO'
        return tit, ficha, [GI + f'previa_n2_{i}.jpg'], [GI + P.nome_arq(i) + '.jpg'], P.texto_api(i, 'Maria') + '\n\n— Texto reserva (template aprovado) —\n' + P.texto_api(i, 'Maria', reserva=True)
    e = E.P[i]; h, s = P.EMAIL[i]
    tit = f'{i} · CPL 2 · 08/12 {h} · e-mail'
    ficha = f'Canal: e-mail ActiveCampaign, inscritos · Assunto: {e[4]} · Pré-cabeçalho: {e[5]} · Botão: {e[6]} → {e[7]} · Status: REVISÃO'
    return tit, ficha, [], [], E.texto(i)
def req(i, fim, rev):
    tit, ficha, prev, arte, copy = conteudo(i)
    partes = [(tit, 'HEADING_1'), ('Ficha', 'HEADING_2'), (ficha, 'NORMAL_TEXT')]
    if prev: partes += [('Prévia', 'HEADING_2'), ('​', 'IMG0')]
    if arte: partes += [('Arte', 'HEADING_2'), ('​', 'IMG1')]
    partes += [('Copy', 'HEADING_2')] + [(l if l else '', 'NORMAL_TEXT') for l in copy.split('\n')]
    q = []
    if fim > 2: q.append({'deleteContentRange': {'range': {'startIndex': 1, 'endIndex': fim - 1}}})
    txt = ''.join(p + '\n' for p, _ in partes)
    q.append({'insertText': {'location': {'index': 1}, 'text': txt}})
    q.append({'updateParagraphStyle': {'range': {'startIndex': 1, 'endIndex': 1 + u16(txt)}, 'paragraphStyle': {'namedStyleType': 'NORMAL_TEXT'}, 'fields': 'namedStyleType'}})
    ims = []; k = 1
    for p, st in partes:
        n = u16(p + '\n')
        if st.startswith('HEADING'): q.append({'updateParagraphStyle': {'range': {'startIndex': k, 'endIndex': k + n}, 'paragraphStyle': {'namedStyleType': st}, 'fields': 'namedStyleType'}})
        if st == 'IMG0': ims.append((k, prev[0], 300, 560))
        if st == 'IMG1': ims.append((k, arte[0], 300, 375 if i[0] == 'G' else 300))
        k += n
    for at, uri, w, hh in reversed(ims):
        q.append({'deleteContentRange': {'range': {'startIndex': at, 'endIndex': at + 1}}})
        q.append({'insertInlineImage': {'uri': uri, 'location': {'index': at}, 'objectSize': {'width': {'magnitude': w, 'unit': 'PT'}}}})
    return {'documentId': DOC[i], 'requests': q, 'writeControl': {'requiredRevisionId': rev}}
if __name__ == '__main__':
    if sys.argv[1] == 'ids': [print(k, v) for k, v in DOC.items()]
    elif sys.argv[1] == 'req': print(json.dumps(req(sys.argv[2], int(sys.argv[3]), sys.argv[4]), ensure_ascii=False))
    elif sys.argv[1] == 'novo': t, f, p, a, c = conteudo(sys.argv[2]); print(json.dumps({'titulo': t, 'ficha': f, 'copy': c}, ensure_ascii=False))
