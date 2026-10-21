// Artes do grupo de WhatsApp do ATM Marcio (live 21/10, 19h30): uma por copy do grupo e a sequência de 10 em 10 minutos.
// Mesmo layout das artes de API (Marcio à direita, mensagem à esquerda), alternando grafite e laranja; sem fundo branco.
// Cada arte tem CTA para a live na faixa de baixo. Copies em copy/grupo/grupo.md.
// Uso: node gera-grupo.js <pasta-de-fotos> <pasta-de-saida>
const fs = require('fs');
const { render } = require('./gera-bases.js');
const [fotos, saida] = process.argv.slice(2);
fs.mkdirSync(saida, { recursive: true });

const SUB = 'HOLDING DE 3 CÉLULAS';
const FOTOS = [['A1.jpg', '55% 20%'], ['hoje_a.jpg', '58% 20%'], ['C1.jpg', '60% 20%'], ['B1.jpg', '55% 20%'], ['hoje_b.jpg', '55% 20%'], ['pilar3_foto1.jpg', '30% 30%']];
const ANTES = { infoA: 'SUA PRÓXIMA AÇÃO', infoB: 'O link da sala chega aqui no grupo às 19h20.' };
const AGORA = { infoA: 'ENTRE AGORA', infoB: 'O link da sala está na mensagem abaixo.' };

const pecas = [
  // Copies do grupo
  { id: 'grp_fixada', tag: 'GRUPO FECHADO', h1: 'Só eu', em: 'escrevo aqui.', apoio: 'Às 19h20 eu solto aqui o link da sala. Às 19h30 em ponto eu começo.', ...ANTES },
  { id: 'grp_g1', tag: 'CONFIRME PRESENÇA', h1: 'Hoje,', em: '19h30.', apoio: 'Se você vai estar comigo, reage com 👍 na mensagem.', ...ANTES },
  { id: 'grp_g2', tag: 'PAPEL E CANETA', h1: 'A planta', em: 'mudou.', apoio: 'O que mudou, por que mudou e o que fazer com as estruturas que você já entregou.', ...ANTES },
  // Sequência de 10 em 10 minutos (18h00 a 19h50)
  { id: 'grp_1800', tag: 'FALTAM 1H30', h1: 'Saiu do', em: 'Sistema.', apoio: 'A Holding de 3 células passou a ser montada sem conexão do Sistema.', ...ANTES },
  { id: 'grp_1810', tag: 'FALTAM 1H20', h1: 'Segue igual', em: 'ou muda tudo?', apoio: 'E as holdings que você já entregou no modelo anterior?', ...ANTES },
  { id: 'grp_1820', tag: 'FALTAM 1H10', h1: 'Bomba com', em: 'CNPJ.', apoio: 'Modelo pronto da internet não é estrutura. É risco para o seu cliente.', ...ANTES },
  { id: 'grp_1830', tag: 'FALTA 1 HORA', h1: 'Falta', em: '1 hora.', apoio: 'Vou direto ao ponto, sem juridiquês.', ...ANTES },
  { id: 'grp_1840', tag: 'FALTAM 50 MIN', h1: 'Antes que o', em: 'cliente pergunte.', apoio: 'É melhor que ele ouça de você, e que você já saiba responder.', size: 76, ...ANTES },
  { id: 'grp_1850', tag: 'FALTAM 40 MIN', h1: 'Certa, mas', em: 'comercialmente morta.', apoio: 'A técnica nova só funciona se a família entender.', size: 70, ...ANTES },
  { id: 'grp_1900', tag: 'FALTAM 30 MIN', h1: 'Faltam', em: '30 minutos.', apoio: 'Separa papel e caneta. Você vai querer anotar.', ...ANTES },
  { id: 'grp_1910', tag: 'FALTAM 20 MIN', h1: 'Método,', em: 'não improviso.', apoio: 'E método se atualiza. Hoje eu te mostro onde.', ...ANTES },
  { id: 'grp_1920', tag: 'SALA ABERTA', h1: 'Sala', em: 'aberta.', apoio: 'Começo às 19h30 em ponto. Entra agora para pegar desde o primeiro minuto.', ...AGORA },
  { id: 'grp_1930', tag: 'AO VIVO AGORA', h1: 'Comecei.', em: 'Ao vivo.', apoio: 'Ao vivo, eu respondo a sua dúvida na hora.', ...AGORA },
  { id: 'grp_1940', tag: 'AO VIVO', h1: 'Ainda dá', em: 'tempo.', apoio: 'A parte das estruturas que você já entregou ainda vem.', ...AGORA },
  { id: 'grp_1950', tag: 'AO VIVO', h1: 'Cadê', em: 'você?', apoio: 'Já estou ao vivo há 20 minutos. Agora eu entro na parte que mais importa.', ...AGORA },
].map((p, i) => ({ estilo: 'rosto', sub: SUB, tema: i % 2 ? 'laranja' : undefined, foto: FOTOS[i % FOTOS.length][0], pos: FOTOS[i % FOTOS.length][1], ...p }));

for (const p of pecas) render(p, fotos, saida);
