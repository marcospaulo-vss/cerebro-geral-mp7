"""tipo: script
atualizado: 2026-12-03
Extrai, palavra por palavra, as copies de grupo da mensagem N do arquivo meteorico-ht34-onda1-grupos.md (artefato Chat do HT34).
Uso: python3 -I extrai.py <arquivo.md> <N> <saida.json>. Método Perfeito (EM ESPERA) fica de fora."""
import json, re, sys
md, n, out = open(sys.argv[1]).read(), sys.argv[2], sys.argv[3]
r = {}
for m in re.finditer(r'^### (.+?) · mensagem (\d+) de 9 · (.+?)\n(?:Base: (\d+)[^\n]*\n)?\s*```\n(.*?)\n```', md, re.S | re.M):
    pub, num, st, base, txt = m.groups()
    if num == n and 'Método Perfeito' not in pub: r[pub] = {'status': st, 'grupos': int(base or 0), 'texto': txt}
json.dump(r, open(out, 'w'), ensure_ascii=False, indent=1); print(len(r), {p: v['status'] for p, v in r.items()})
