---
tipo: notas
atualizado: 2026-11-11
---

# Notas — Cesta Básica Marquinho da Unção

## 11/11/2026
- Pasta criada. Logo atual em `marca/logo-atual/`; prints da Colina em `referencias/` (só foto de produto de exemplo).
- Planilha lida aba por aba; diagnóstico em `planilha/diagnostico.md`. Nada alterado.
- Perguntas da concepção em `concepcao.md`, aguardando respostas.

## Pendente
- Respostas da concepção.
- Nova logo (depois das respostas de marca).
- Reestruturar a planilha (backup antes; abas velhas para APAGAR).
- Tirar token do CallMeBot e contatos da aba CONFIGURACOES.

## 11/11/2026 (tarde)
- Respostas da concepção registradas em `concepcao.md`.
- Artes atuais salvas em `referencias/pecas-atuais/`.
- Manual de identidade v1 feito e publicado (logo atualizada, cores, letras, frases, 3 modelos de post).
- Alerta: a arte do Kit Churrasco (Dia dos Pais) usa o WhatsApp da Colina e provavelmente foto da Colina.

## Pendente (atualizado)
- Confirmar o WhatsApp oficial.
- Escolher a frase da marca.
- Aprovar a logo; depois exportar PNG/SVG em curvas e montar os modelos no Canva.
- Fotos reais dos produtos.
- Planilha: conferir pedidos marcados "Pago" sem valor pago (ago: 73 pagos e R$ 50 recebidos).

## 11/11/2026 (noite) — v2
- Feedback da v1: não gostou do vinho, dos raios de sol no post da cesta, e a logo mudou demais.
- Ele mandou o modelo de status que já usa (8 peças em `referencias/modelo-status-atual/`): card laranja, produto recortado, preço grande, logo no círculo amarelo, WhatsApp embaixo.
- v2 publicada no mesmo link: logo original sem mudança, amarelo da logo (#FECE04) + branco + vermelho da logo (#E8360F), etiquetas vermelhas no lugar das azuis, Poppins nos títulos e Anton no preço.
- Achado: os preços não batem entre planilha, status e outras artes (tabela no manual). Falta definir a tabela oficial.

## 12/11/2026 — peças de produto
- 12 peças prontas (6 produtos × status e feed) em `marca/pecas-produtos/`, modelo em `marca/modelo-pecas/`. Galeria: https://claude.ai/artifact/XTgxyFN527cgVyLvEhJLGQ
- Produtos e preços da DADOS_PRODUTOS (à vista / a prazo): Cesta+Limpeza 331/380, Churrasco 252/290, Carne GG 226/260, Cesta+Carne 557/640, Biscoito 52/60, Danone 52/60.
- Itens: cesta e Kit Carne GG das artes dele; Kit Churrasco da arte do Dia dos Pais (que tinha o número da Colina); Biscoito e Danone só "13 / 30 unidades sortidas".
- Fotos novas geradas por IA (sem marca), porque os recortes antigos tinham ~300 px.
- Conferir: açúcar 10 kg e arroz 15 kg na cesta; Biscoito/Danone a 52 (status antigo dizia 45); Pix e cartão em até 6x entraram porque aparecem na planilha.
- 12/11 (tarde): ele mandou as listas da cesta, do Kit Churrasco (agora com o número dele) e do Kit Carne GG: batem com as peças. Rodapé marrom trocado pelo vermelho da logo (não gostou do tom vinho/marrom).

## 14/11/2026 — preços novos e marca na lista
- Preços (à vista / a prazo): Cesta+Limpeza 340/380, Kit Carne GG 240/270, Kit Churrasco 270/300. Peças de status e feed refeitas.
- O modelo agora aceita marca no item (`item|Marca`), em letra vermelha ao lado, como na arte antiga ("Ouro ou Princesa" no arroz). Só o arroz tem marca confirmada.
- Combo Cesta + Carne ficou em 557/640 (preço antigo); com os novos, a soma seria 580/650. Falta ele definir.

## 14/11/2026 — promoção de biscoitos (status)
- Arte `marca/pecas-produtos/promo/biscoitos-promo-story.png`, montada com as fotos de embalagem que ele mandou (fundo removido), em `marca/promo-biscoitos/`.
- Preços: Amanteigado R$ 12; Cheetos 5 por R$ 10; Skiny/Fofura/Fandangos 5 por R$ 10; Pipoca 5 por R$ 10; Piraquê recheado 3 por R$ 10; Piraquê salgadinho 3 por R$ 10.
- A conferir: Ruffles, Doritos e wafer aparecem na foto mas não têm preço; as fotos da Elma Chips têm marca d'água "DESIGNI" fraca do banco de imagens.
- 14/11 (tarde): embalagens refeitas no Artlist (GPT Image 2.6, 2K, fundo transparente, sem marca d'água), 1.600 créditos, pasta "Cesta Marquinho". Arte de status refeita com elas.
- 14/11: arte fechada como está (Ruffles, Doritos e wafer ficam na foto; Amanteigado e Skiny sem foto). Versão feed feita: `pecas-produtos/promo/biscoitos-promo-feed.png`.

## 04/12/2026 — revisão "não recebo mais pedido"
- Formulário → PEDIDOS funcionou até o último envio (01/12 11:46, PED-2026-308). Desde então não entrou nenhuma resposta na aba do formulário; planilha sem edição desde 01/12 19:46. Problema está no formulário (fechado ou desvinculado), não na planilha. Formulário é da conta Gmail, fora do alcance do conector.
- Erros achados (nada alterado): DADOS_PRODUTOS com preços antigos (Kit Carne 260, Churrasco 290) gera saldo -R$ 10; linhas 512, 514, 516 com preço errado; saldo digitado por cima da fórmula em 513, 514, 515, 526; status "Pendente" mesmo com valor pago = total; 15 pedidos sem nº.
- Causa confirmada (04/12): o formulário "🧺 Sistema Automático de Pedidos" (1fipFV64…) está FECHADO: o link público redireciona para /closedform ("não aceita mais respostas"). Correção: Respostas → ligar "Aceitando respostas".
- 04/12: chave "Aceitando respostas" não religa ("não é possível começar a aceitar respostas"). Script `planilha/criar-formulario-novo.gs` copia o formulário, liga na mesma planilha, abre e desliga o antigo; também mede o armazenamento da conta (Drive cheio trava formulário). Aguardando ele rodar.
- 04/12 RESOLVIDO: causa era o armazenamento cheio da conta Gmail. Ele liberou espaço, o formulário antigo voltou a abrir (não precisou do novo). Teste: pedido "TESTE CLAUDE" chegou na aba de respostas e na PEDIDOS como PED-2026-309 em menos de 15 s; linhas de teste apagadas (fórmulas mantidas). A resposta de teste continua dentro do Google Forms (contador 332). Vigiar o espaço: o backup automático de domingo gera cópias da planilha no Drive.

## 04/12/2026 — reforma da planilha, fase 1 (sem apagar dado)
- Backup antes: valores e fórmulas de todas as abas em ~/Backups/cesta-marquinho/2026-12-04 (fora do git, tem nome de cliente).
- Achado principal: 307 pedidos "Pago" com valor pago 0 faziam o saldo contar como dívida → planilha mostrava R$ 140 mil a receber; o real é R$ 32,8 mil (R$ 13,4 mil vencido).
- Feito: saldo (PEDIDOS J) zera para Pago/Cancelado, só onde já era fórmula; VENDAS: recebido real, inadimplência = vencidos, % anual, Churrasco+Carne no lugar de "Todos os kits"; aba PAINEL nova (a receber, vencido, 7 dias, mês, listas COBRAR AGORA e VENCEM EM 7 DIAS); Página3 → COMPRAS; Página4 oculta; filtro da PEDIDOS cobre até a linha 1999 (parava na 371); listas de escolha (aviso, não bloqueio) em Data, Produto, Forma e Status.
- Não mexido (decisão dele): 35 saldos digitados por cima da fórmula; preço por VLOOKUP muda o histórico quando o preço muda; DADOS_PRODUTOS com Kit Carne 260 e Churrasco 290; combos com valor fixo; FINANCEIRO com o mesmo valor estimado em todo mês; INADIMPLENCIA parada em junho; status "pago"/"a"; datas com ano de 2 dígitos e "jun./20236"; 226 pedidos sem nº.
- Dois pedidos reais entraram hoje depois da reabertura (PED-2026-309 e 310).

## 04/12/2026 — reforma da planilha, fase 2 (ordem dele: "corrija tudo")
- Preço com data: aba TABELA_PRECOS (tabela antiga desde 01/01/2025 e nova desde 14/11/2026; combos = soma dos itens). PEDIDOS F busca o preço válido na data da entrega; DADOS_PRODUTOS D/F mostram o preço atual dela. Mudar preço = acrescentar linha, nunca editar a antiga.
- ATENÇÃO, Apps Script: no pedido novo ele COPIA a fórmula da linha de cima. Nunca transformar a coluna F (ou G, J, K, L) da última linha em valor fixo, senão o próximo pedido herda o número (aconteceu no teste: Cesta+Carne saiu 270).
- Saldo (J): Pago/Cancelado = 0; Parcial = total − pago; Pendente = total (o formulário usa "Valor pago" para anotar o valor do pedido). Saldo digitado à mão fica em laranja; status fora da lista em roxo. 40 saldos digitados em pedidos Pago voltaram a fórmula (valores no backup).
- Correções de digitação: data 13/06/20236 → 13/06/2026 (linha 160); 31/11/2026 → 30/11/2026 (linha 475); status "pago" → "Pago" (linha 114). Mês (coluna A) sempre calculado da data.
- FINANCEIRO real (vendas pagas, custo dos vendidos, a receber; COMPRAS só conferência); antigo oculto como FINANCEIRO_ESTIMADO_ANTIGO. INADIMPLENCIA virou lista automática de vencidos; antiga oculta como INADIMPLENCIA_ANTIGA. COMPRAS ganhou colunas H (valor em número) e I (mês).
- PAINEL: 11 indicadores, gráfico vendido × recebido × a receber por mês, rosca por produto, listas COBRAR AGORA e VENCEM EM 7 DIAS. Visual da marca (amarelo #FECE04, vermelho) em todas as abas; abas em ordem de uso.
- Teste final pelo formulário OK (PED-2026-313 usado no teste e apagado). Números de 04/12: a receber R$ 39.010, vencido R$ 15.740 (44 pedidos), recebido R$ 150.331.
- Pendente com ele: renomear no formulário "Valor pago" → "Valor do pedido"; ainda faltam o nº de 226 pedidos antigos e a linha 263 sem data; status "a" na linha 305.
