---
tipo: modelo
atualizado: 2026-11-12
---

# Modelo das peças de produto

`peca.html` monta qualquer produto em status (1080×1920) ou feed (1080×1350); os dados de cada kit ficam no objeto `P` do script.

- Telefone fica como `{{WHATSAPP}}` (o guard.js não deixa gravar número). Para renderizar, gere uma cópia fora do repo: `sed 's/{{WHATSAPP}}/(21) .../' peca.html > /tmp/x/peca.html` com a pasta `img/` ao lado.
- `render.sh <produto> <story|feed>` tira o PNG pelo Chrome headless em 2x (2160 px de largura).
- Fotos em `img/` geradas no Artlist (GPT Image 2.6, fundo transparente, sem marca), pasta "Cesta Marquinho". Trocar por foto real quando houver.
- Produtos: cesta, churrasco, carne, combo, biscoito, danone. Peças prontas em `../pecas-produtos/`.
