---
tipo: regra
dominio: mensageria
dono: Marcos Paulo
status: rascunho
atualizado: 2026-10-19
---

# Template de WhatsApp: Utility × Marketing, criação e aprovação

Volta para [[mensageria/CONTEXT]]. Preço, termo e política da Meta: [[mensageria/dossie-whatsapp-meta-unnichat]].

**Origem:** prática do time do João Pedro no repositório `jotacraq/segundo-cerebro-ias` (Livro de Mensageria e skills de template, lidos em 19/10/2026). São regras de **outro operador do Grupo Participa**, com amostra pequena (cerca de 15 templates por teste). Servem de referência e **não substituem o playbook da casa em `empresa/`**, que não está clonado neste Mac e não foi conferido. Marcas: ✅ acerto validado, ❌ erro que virou regra, ⚖️ fontes se contradizem.

## Quem aprova

**A Meta é a única que aprova.** Nem a Infobip nem o operador aprovam. Cria-se o template, ele fica `PENDING` e a Meta responde em minutos (até algumas horas). Ela pode **reclassificar** a categoria: um template pedido como Utility pode voltar como Marketing. "Aprovado" não quer dizer "Utility": conferir a categoria final.

## O gargalo e como encurtar

1. Submeter **5 a 6 versões em paralelo** e ficar com a que voltar Utility. Teste de 16/10 na Infobip: 6 versões, 5 Utility em cerca de 6 minutos. ✅
2. **Duplicar um template já aprovado e trocar só o nome e a imagem.** Passou 4 de 4 vezes como Utility. Mudar a frase costuma virar Marketing. ✅
3. Para um novo momento do dia (falta 1 hora, ao vivo), muda a **imagem**, não o texto. ✅
4. Se o mesmo texto vira Marketing várias vezes, isolar **uma variável por vez** (botão, imagem, texto). ✅

## Três caminhos para criar e acompanhar

| Caminho | O que dá | Observação |
|---|---|---|
| API da Infobip | Criar, listar, ler status e enviar (ver [[mensageria/infobip-operacao]]) | Já funciona com a chave do Marcos Paulo |
| Painel da Meta ou do Unnichat | Criar, duplicar e excluir | O formulário abre em Marketing: marcar Utility e conferir antes de salvar |
| Graph API da Meta | Status do template, qualidade do número, analytics e custo real | Exige token de usuário de sistema da WABA. **Não temos.** O admin da conta cria um token só de leitura. Não forçar login do painel: novo dispositivo bloqueia por mais de uma hora |

## Decidir a categoria antes de escrever

| Tipo de mensagem | O que a Meta fez | Postura |
|---|---|---|
| Confirmação ou aviso da própria inscrição | Utility passa | Escrever na fórmula abaixo |
| Lembrete ("amanhã", "é hoje"), "falta 1 hora", recuperação ("entre no grupo"), replay | Reclassifica para Marketing | Assumir Marketing e avisar o custo antes |
| Convite para base fria | Marketing por natureza | Template próprio, nunca reaproveitar texto de inscrição |

## Fórmula que passou como Utility

- Abertura neutra e impessoal, de sistema: "Aviso:", "Lembrete:", "Atualização:", "Comunicado aos alunos do…", "Informativo…".
- Só fatos: data, horário (com "horário de Brasília"), link. Sem convite, sem nome de convidado, sem "não perca", sem urgência, sem oferta, sem exclamação.
- Texto **opinativo** ou voz humanizada em 1ª pessoa derruba a categoria. ⚖️ O Marcio prefere 1ª pessoa, mas para template vale o tom impessoal. Para grupo e e-mail, a decidir.
- **Nunca afirmar o que é falso para alguém.** "Que você se inscreveu" só vale para inscrito. Para base fria: "Esta é a programação da semana…".
- Rodapé e botão **Sair** em todo template.
- Nome em minúsculas: `sigla_disparo_versao` (ex.: `bf26_convite_u2`). Ver a trava de sigla em [[mensageria/fluxo-de-disparo]].
- A **arte é lida junto** do template: escassez visual derruba o Utility.
- Botão de URL com variável `{{1}}` é recusado pela Infobip. Usar URL fixa.
- ⚖️ Botão de resposta rápida: já passou e já virou Marketing em contas diferentes. Pode variar por conta. Testar.
- Link da live só no "é amanhã" e no dia. Disparo em massa sem link de live.

## Custo medido (referência, conferir no painel da Meta)

| | Utility | Marketing |
|---|---|---|
| Por mensagem (Infobip) | R$ 0,05 a 0,08 | R$ 0,31 a 0,49 |
| 150 mil contatos pela Infobip | cerca de R$ 12 mil | cerca de R$ 74 mil |

Um lembrete cobrado como Marketing queimou **R$ 2.062 a mais** num dia e converteu pior. O dossiê informa que desde 1º/10/2026 a Meta também cobra utilidade enviada dentro da janela de 24 h: confirmar na Meta antes de usar estes números.
**Aprovado não garante cobrança como Utility.** Conferir `categoria` e preço aplicado nos primeiros 500 envios antes de liberar o resto.

## Marketing

- Só com **ordem explícita** para aquele disparo ("como marketing mesmo"). A regra do time é: se a Meta reclassificar para Marketing sem ordem, **não dispara**. Apaga e reescreve.
- Repetir Marketing no mesmo dia piora a entrega (88% no Utility da manhã, 79% e depois 69% nos Marketing).
- ⚖️ "Jamais Marketing" × "Utility em tudo, e a última mensagem do dia como Marketing" (decisão de 16/10). Está em aberto.

## Processo de submissão

1. Escrever 2 a 3 variantes quando a categoria é incerta. Para lembrete e recuperação, submeter 1 e aceitar Marketing só se o responsável decidir.
2. Link final só entra quando existir. Não submeter com placeholder.
3. Imagem do cabeçalho exige URL pública. Se o pedido incluiu foto, a foto é requisito.
4. Antes de ligar o template em fluxo ou broadcast: ver o custo se for Marketing, o tamanho do público e testar no número do responsável.
5. Só criar ou agendar broadcast **depois** de o template aparecer aprovado e na categoria certa. Nove broadcasts já foram criados em templates reclassificados.
6. Apagar só os templates que **você criou** e que viraram Marketing sem uso. Nunca os de outras sessões.

## Regra 0 do time do João (copiar só se valer para você)

Nada que o público vê cita a campanha interna (no caso deles, "Black Friday"): texto, arte, assunto, nome de grupo. Antes de hospedar ou disparar, ler a imagem final e a legenda.
