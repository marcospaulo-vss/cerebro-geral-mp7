---
tipo: procedimento
atualizado: 2026-11-26
---

# Operação

## Subir uma mudança

```bash
cd projetos/grupo-participa/elaine/sem-07-2026-12/painel
python3 -I monta_fluxo.py      # confere o desenho dos fluxos e as copies
python3 -I sobe_painel.py      # regrava todos os fluxos do painel no n8n
```

- Mudou `tela.html`: antes de subir, extraia o `<script>` e rode `node --check` (um erro de sintaxe derruba a página inteira).
- Mudou um `.js` de coleta ou o `agrega.js`: `node -e "new Function(require('fs').readFileSync('arquivo.js','utf8'))"`.
- Gravou uma versão nova de e-mail no AC: rode `sobe_painel.py` de novo (o painel lê o que está no ar no AC na hora de subir).

## Testar

```bash
python3 -I automacao/sistema-mensageria/ferramentas/usuario_teste.py cria
cd "$(mktemp -d)" && python3 /caminho/do/repo/automacao/sistema-mensageria/ferramentas/foto_painel.py
python3 -I automacao/sistema-mensageria/ferramentas/usuario_teste.py apaga   # sempre
```

Olhe as fotos no computador (1440) e no celular (390): nada pode estourar a largura nem dar erro de página.

## Regras de carga e segurança

- **Janelas de disparo:** sem carga pesada no n8n de 6 min antes a 6 min depois de cada disparo grande (ex.: 18h24 a 18h36 e 19h24 a 19h36 em dia de live).
- **SendFlow:** nunca consultar em laço; no máximo 1 a 2 leituras de amostra, 5 min entre elas. Não ler a mesma conta pelo MCP no mesmo minuto da fila.
- **Credenciais:** só em `~/.config` (n8n, planilha, Infobip, AC, Switchy, painel). Nunca no código.
- **Dado de lead:** nunca no repositório. CSV de quem recebeu vai para `~/Downloads/...` e para a pasta LISTAS do Drive.
- **Classe CSS `.vivo`** é o rodapé "ao vivo": não reusar.
- **O painel nunca envia.** Aprovar no painel não dispara nada.

## Problemas conhecidos

| Sintoma | Causa | O que fazer |
|---|---|---|
| Números de e-mail parados | coleta de 2 min falhou | ver execuções do `PAINEL · coleta` no n8n |
| Lida da API sem código | aviso de leitura vem sem `bulkId` | todo disparo precisa de `callbackData` igual ao código |
| ADM "confira no WhatsApp" | o SendFlow só prova ADM de número nosso conectado | proposta: Evolution API num número do grupo |
| Pessoa no grupo aparece "não" no Cada lead | entrou com outro número | normal; não há como cruzar |
