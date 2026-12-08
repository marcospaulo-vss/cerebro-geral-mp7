---
tipo: método
atualizado: 2026-12-08
status: aprovado pelo Marcos Paulo em 08/12/2026 ("que trabalho lindo, vamos usar isso para todos os projetos")
---

# Régua da noite de evento em GIF: um modelo por horário

Modelo aprovado: Dia 02 do Seminário do ALP (08/12/2026). Antes, ele tinha reprovado 6 artes no mesmo molde ("todas iguais") e a foto recortada da thumb. Vale para toda noite de live ou seminário, em qualquer projeto: muda o dado, o tema, a foto e as cores.

## Grupo (WhatsApp)

| Horário | Peça | Arte (GIF) | Ação pedida |
|---|---|---|---|
| 12h00 | É hoje | Foto + "Hoje, 19h30." + tema | Ativar o lembrete, comentar EU VOU |
| 15h00 | A conta | Número animado com dado real do especialista (ALP: imposto da herança 8% → até 21%) | Lembrete, EU VOU |
| 17h00 | Chame quem decide | Ingresso para 2 ("Não assista sozinho") | Encaminhar a quem decide |
| 18h30 | Daqui a pouco (sem horário) | Notificação do YouTube caindo, sino balançando | Deixar o link aberto |
| 19h20 | AÇÃO · troca de nome (só no grupo atual) | — | — |
| 19h30 | Estou ao vivo | Avatar de live com anel vermelho pulsando | Dizer no chat de onde assiste |
| 19h45 | Ainda dá tempo | Barra da live enchendo até o ponto alto da noite | Comentar CHEGUEI |
| 20h10 | Cadê você? | Conversa de WhatsApp, mensagens chegando | Mandar pergunta no chat |
| 23h59 | AÇÃO · troca de nome para o próximo dia | — | — |

**Copy:** curta e na voz do especialista.
- O link do lembrete vai na 2ª linha, antes do "ver mais".
- Sempre um motivo concreto para ir, com fonte: título e descrição da live.
- Pedido de ação no vídeo ou no chat.
- Nunca "aula", nunca "falta 1 hora".

## E-mail (mesma noite)

| Horário | Peça |
|---|---|
| 13h | É hoje |
| 18h30 | Daqui a pouco |
| 19h30 | Ao vivo |
| 20h10 | Cadê você |

## Técnica

- **Gerador:** `projetos/grupo-participa/diamante/alessandro-lima-pires/jrp-07-2026-12/pecas/fonte/gif-dia2/gera.js`.
- **Render:** HTML no Chrome headless quadro a quadro (12 qps, 4 s, 1080x1350), passado para MP4 com ffmpeg, mais o JPG do último quadro para doc e prévia.
- **Envio no SendFlow:** `videoMessage` com `gifPlayback: true`. Sem isso aparece como vídeo com botão de play. Script modelo: `pecas/fonte/sf_dia2.py`.
- **Foto:** fica parada; só texto e elementos se mexem. Usar a foto de estúdio do especialista. Recorte de thumb e quadro de webcam ficam ruins.
- **Ordem:**
  1. Folha com todas as artes.
  2. Teste no grupo de contingência.
  3. Na planilha, uma linha por peça, com doc (prévia + copy) e "abrir GIF" no Drive.
  4. Agendar no grupo atual e nos antigos. Os antigos só recebem mensagem.
