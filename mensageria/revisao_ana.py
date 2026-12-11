"""Verificador de copy no padrão da Ana Vieira (guia: mensageria/revisao-ana.md). Aponta o que ela costuma corrigir, antes de mandar para revisão.
Uso: python3 -I mensageria/revisao_ana.py arquivo.txt | -t "texto" | --sem07 (copies da 3ª noite do Seminário: grupo, API, e-mail e ações)"""
import re, sys

REGRAS = [
    # (regra do guia, regex, mensagem)
    (4, r'tem tela, exemplo e número', 'expressão estranha (cortada 3 vezes pela Ana)'),
    (8, r'\bdo outro jeito\b', '"de outro jeito"'),
    (6, r'\b(duas|três|quatro|cinco|seis) (famílias|histórias|casos)\b', 'quantidade que pode não bater com a noite; a Ana tira ("famílias")'),
    (1, r'(?m)^(TV ou computador|Papel e caneta|Celular no silencioso)[^.]*[,.]', 'frase sem verbo: diga o que fazer ("Assista…", "Separe papel e caneta…", "Deixe o celular…")'),
    (1, r'(?m)^Hoje, o\b', 'frase sem verbo ("Hoje, verá…")'),
    (1, r'agora é o número', 'sem verbo ("agora vamos calcular o número")'),
    (1, r'(?m)^[A-ZÁÉÍÓÚÂÊÔÃÕ][a-záéíóúâêôãõç]+ perguntas, ', 'frase telegráfica ("Vou te fazer quatro perguntas.")'),
    (2, r'\beu peço\b', 'falar com a pessoa: "eu te peço"'),
    (2, r'\bvou te pedir uma\b', '"vou te pedir para fazer uma…"'),
    (3, r':\s*[^:\n]{2,40},\s*[^,\n]{2,40},\s*[^,\n]{2,40}\.\s*$', 'lista depois de dois-pontos: transforme em frase ("Elas são sobre…")'),
    (5, r'\b(anote|guarde) (o )?seu número\b', 'número sem contexto: diga que número é'),
    (7, r'(?mi)^.*\bentre agora\b[^h\n]*:?\s*$', '"Entre agora" sem link na mesma linha'),
    (10, r'(?i)\bR\$ ?1\.?997|parcel|à vista', 'oferta: só com confirmação'),
    (0, r'\baula\b', 'nunca "aula" (usar live/transmissão)'),
    (0, r'\bmeu Seminário\b|\bmeus encontros\b', 'nunca "meu Seminário"'),
]

def checa(txt, nome=''):
    achou = []
    for n, rx, msg in REGRAS:
        for m in re.finditer(rx, txt):
            linha = txt[:m.start()].count('\n') + 1
            trecho = txt.splitlines()[linha - 1].strip() if txt.splitlines() else ''
            achou.append((nome, linha, n, msg, trecho[:110]))
    return achou

def sem07():
    import importlib.util as u, os
    sys.dont_write_bytecode = True
    B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'projetos/grupo-participa/elaine/sem-07-2026-12/pecas/fonte/')
    def mod(n, p): s = u.spec_from_file_location(n, B + p); m = u.module_from_spec(s); s.loader.exec_module(m); return m
    P = mod('p3', 'noite3/pecas.py'); E = mod('em', 'disparos_email.py')
    out = {i: P.texto_grupo(i) for i in list(P.GRUPO_TODOS) + list(P.ENQ)}
    out.update({i: P.texto_api(i, 'Maria') for i in P.API})
    out.update({k: E.texto(k) for k in P.EMAIL})
    out.update({k: v[2] for k, v in P.ACAO.items()})
    return out

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit()
    textos = sem07() if a[0] == '--sem07' else {'texto': a[1]} if a[0] == '-t' else {a[0]: open(a[0]).read()}
    tot = 0
    for nome, t in textos.items():
        for x in checa(t, nome): tot += 1; print(f'{x[0]} L{x[1]} · regra {x[2]} · {x[3]}\n    {x[4]}')
    print(f'{tot} ponto(s) para corrigir' if tot else 'nada a corrigir')
