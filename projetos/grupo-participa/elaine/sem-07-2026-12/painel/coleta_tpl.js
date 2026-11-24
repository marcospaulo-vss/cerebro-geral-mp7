// Templates do evento na Infobip (criado, em análise, aprovado, recusado). A cada 4 minutos.
const t = ($('Templates').first().json.templates || []).filter(x => /^sem_07_2026_12/.test(x.name)).map(x => ({ nome: x.name.replace('sem_07_2026_12_', ''), status: x.status, categoria: x.category, qualidade: x.quality, txt: x.structure?.body?.text || '', rod: x.structure?.footer?.text || '', img: x.structure?.header?.format || '', bot: (x.structure?.buttons || []).map(b => b.text) }));
if (!t.length) return [];
return [{ json: { chave: 'templates', valor: JSON.stringify(t), quando: new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' ') } }];
