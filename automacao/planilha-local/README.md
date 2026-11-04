---
tipo: automacao
atualizado: 2026-10-26
---

# Planilha local (ponte Apps Script)

Lê e grava em qualquer Google Sheets que a conta do Marcos Paulo edita, direto do terminal, sem conector do claude.ai. Feito em 26/10/2026 porque o conector Google Sheets saiu da conta.

| Peça | Onde |
|---|---|
| `ponte.gs` | Projeto "Ponte planilhas" em script.google.com, implantado como App da Web (executar como eu, qualquer pessoa). A chave real fica só na cópia colada lá |
| `planilha.py` | Cliente do terminal. Lê `~/.config/planilha/ponte` (linha 1 a URL `/exec`, linha 2 a chave), fora do repo |

## Uso

```
python3 -I automacao/planilha-local/planilha.py abas <id>
python3 -I automacao/planilha-local/planilha.py ler <id> "API!A1:AC20"
python3 -I automacao/planilha-local/planilha.py formulas <id> "API!A1:AC20"
python3 -I automacao/planilha-local/planilha.py gravar <id> "API!A11:C11" '[["a","b","=K11*0,05"]]'
python3 -I automacao/planilha-local/planilha.py anexar <id> NOTAS '[["26/10","..."]]'
python3 -I automacao/planilha-local/planilha.py limpar <id> "API!A18:AC18"
python3 -I automacao/planilha-local/planilha.py doc_html <idPasta> "Nome do doc" arquivo.html [--substituir]
python3 -I automacao/planilha-local/planilha.py meta <id> ["sheets(properties)"]
python3 -I automacao/planilha-local/planilha.py lote <id> '[{"repeatCell": ...}]'      # batchUpdate do Sheets (formato, abas, mesclar)
python3 -I automacao/planilha-local/planilha.py valores <id> '[{"range": "API!A1", "values": [["x"]]}]'
python3 -I automacao/planilha-local/planilha.py copiar_aba <id> <idOrigem> "ABA DO MODELO" "NOME NOVO"
python3 -I automacao/planilha-local/planilha.py renomear_aba <id> "ABA" "NOME NOVO"
```

- `lote`, `meta` e `valores` chamam a API REST do Sheets com o token do próprio script: não precisa ligar serviço avançado.
- `formulas` devolve só as células com fórmula (o resto vem vazio): para backup, use `ler`.

- Fórmulas em português do Brasil: `;` como separador e `0,05` com vírgula.
- Validação de dados vale: na aba API das planilhas de mensageria o status é ENVIADA, AGENDADA, PENDENTE, APROVADA ou CANCELADA (feminino).
- Não insere linhas: para abrir espaço, leia o bloco de baixo e grave mais abaixo.
- Trocar a chave: gere outra, troque em `~/.config/planilha/ponte` e em `CHAVE` no Apps Script, e publique uma nova versão (Implantar → Gerenciar implantações → editar → Nova versão), mantendo a mesma URL.
