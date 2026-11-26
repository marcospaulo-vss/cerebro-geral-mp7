---
tipo: procedimento
atualizado: 2026-11-26
---

# Operação

## Subir uma mudança

```bash
cd projetos/grupo-participa/elaine/sem-07-2026-12/painel
python3 -I sobe_painel.py --mostrar   # só lista o que mudaria em cada fluxo
python3 -I sobe_painel.py             # sobe de verdade
python3 -I volta.py                   # lista as cópias; volta.py <pasta> desfaz
```

O `sobe_painel.py` se protege sozinho (desde 26/11):

1. **Conferência automática** (`confere.py`): sintaxe da tela e de todo `.js`, 10 testes da aprovação (`testes/teste_revisao.js`), o resumo `agrega.js` rodando com os dados de agora (`testes/teste_agrega.js`) e 8 testes do alarme (`testes/teste_alarme.js`). Falhou, não sobe nada.
2. **Trava de horário:** recusa subir de 6 min antes a 6 min depois de qualquer linha da planilha com data e hora (menos CANCELADO e NÃO ENVIADO). `--forcar` só com ordem do Marcos Paulo.
3. **Cópia antes de regravar:** os fluxos atuais vão para `~/.local/share/painel/backup/<data>` (fora do git, guarda as 30 últimas). `volta.py <pasta>` desfaz.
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
- **Alarme** (`[sem-07-2026-12] ALARME`, Gq8NIomeYOSas74l, `alarme.js`): a cada 10 min e a cada erro de fluxo do painel. Avisa o 1203 pelo 2976 (template `pb_2026_11_alerta_u1`, Marketing, R$ 0,47 por aviso) só no urgente: coleta parada (2 vezes seguidas), template que virou Marketing ou saiu de aprovado, qualidade ou situação do 1864, saldo abaixo de R$ 500, link do grupo sem abrir, erro de fluxo. Mesmo aviso só depois de 6 h; das 23h às 7h guarda e manda às 7h. Estado na chave `alarme`.
- **Chaves liga/desliga** (onboarding API e e-mail, automações 653 e 654): a janela mostra quantos recebem e o custo e só confirma escrevendo LIGAR ou DESLIGAR; fica na aba NOTAS com nome e hora.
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
