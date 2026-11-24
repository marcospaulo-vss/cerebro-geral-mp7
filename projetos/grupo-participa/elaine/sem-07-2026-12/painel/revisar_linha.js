// SESSAO
// Revisão, passo 1: acha a peça e diz qual linha da planilha reler antes de decidir.
let p = {}; try { p = JSON.parse(b.dados || '{}'); } catch (e) {}
const cod = String(p.cod || '').slice(0, 40), pl = (() => { try { return JSON.parse($('Ler painel rev').all().map(i => i.json).find(x => x.chave === 'planilha').valor).linhas; } catch (e) { return []; } })();
const l = pl.find(x => (x.cod || x.canal + '#' + x.linha) === cod) || null;
return [{ json: { l, corpo: JSON.stringify({ op: 'ler', id: '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE', intervalo: l ? `'${l.canal}'!A${l.linha}:Y${l.linha}` : 'CONFIG!A1:B1' }) } }];
