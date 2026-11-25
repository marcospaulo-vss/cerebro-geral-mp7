// Link de entrada do grupo: precisa redirecionar para um convite do WhatsApp. De hora em hora, para não inflar os acessos do SendFlow.
const r = $('Link de entrada').first().json, loc = String((r.headers || {}).location || ''), m = loc.match(/chat\.whatsapp\.com\/([A-Za-z0-9]{15,})/);
return [{ json: { chave: 'link', valor: JSON.stringify({ ok: !!m, para: '', c: m ? m[1] : '', msg: m ? '' : 'Resposta ' + (r.statusCode || 'sem código') + ' sem convite do WhatsApp' }), quando: new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 16).replace('T', ' ') } }];
