---
tipo: copy
atualizado: 2026-10-26
---

# API · régua dos inscritos (Infobip 2976)

Templates para quem já se inscreveu: recuperação do grupo, véspera, dia e sala. Fonte da estratégia: [[projetos/grupo-participa/elaine/atm-27-2026-10/planos/estrategia-23-a-27|estrategia-23-a-27]]. Situação de cada envio na aba API da planilha de mensageria. Artes: `sem_atm_27_insc.jpg` e `sem_atm_27_grupo.jpg` em `copy/onboarding/imagens/`, `sem_atm_27_m5.jpg` em `copy/api/imagens/`.


### REC1 e REC2 · seg 26, 17h e ter 27, 14h · recuperação do grupo

Para inscritos que não estão no grupo. Usa o fluxo do onboarding no n8n (toque em Entrar no grupo → Mensagem 1 e Mensagem 2 com o link).

| Template | Categoria | Arte | Botões |
|---|---|---|---|
| `sem_atm_27_2026_10_insc_u2` | UTILITY, aprovado | `sem_atm_27_insc.jpg` | resposta rápida **Entrar no grupo** e **Sair** |

**REC2 pausado** em 26/10 15h35 a pedido do Marcos Paulo (o GRP1 saiu para os 92 fora do grupo às 15h30).

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Aviso: inscrição registrada na minha Reunião com os Guardiões do Legado, terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom.
>
> Confira mais informações abaixo.

### GRP1 · disparo único · recuperação do grupo com link (novo, 26/10)

Para inscritos que não estão no grupo. Link no corpo e no botão, sem depender do fluxo do n8n.

| Template | Categoria | Arte | Botões |
|---|---|---|---|
| `sem_atm_27_2026_10_grp1_u1` | UTILITY, aprovado 26/10 14h56 | `sem_atm_27_grupo.jpg` | URL **Entrar no grupo** (`sndflw.com/i/sematmout2`) e resposta rápida **Sair** |

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Aviso para inscritos: a Reunião com os Guardiões do Legado é na terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. O link da sala é enviado no grupo dos inscritos.
>
> Caso ainda não tenha entrado no grupo, o acesso é por aqui: https://sndflw.com/i/sematmout2

### V1 · seg 26, 19h30 · véspera (novo)

| Template | Categoria | Arte | Link |
|---|---|---|---|
| `sem_atm_27_2026_10_v1_u1` | a submeter | `sem_atm_27_m5.jpg` | grupo `sndflw.com/i/sematmout2` |

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Aviso para inscritos: a Reunião com os Guardiões do Legado é amanhã, terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. O link da sala é enviado no grupo dos inscritos.
>
> Confira mais informações abaixo.

### H1-I · ter 27, 8h · é hoje (novo)

| Template | Categoria | Arte | Link |
|---|---|---|---|
| `sem_atm_27_2026_10_h1i_u1` | a submeter | `sem_atm_27_m6.jpg` | grupo `sndflw.com/i/sematmout2` |

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Aviso para inscritos: a Reunião com os Guardiões do Legado é hoje, terça-feira, 27/10, às 19h30 (horário de Brasília), pelo Zoom. O link da sala é enviado no grupo dos inscritos.
>
> Confira mais informações abaixo.

### F1-I · ter 27, 18h30 · falta 1 hora → sala (novo)

Botão de URL **variável** (o link da sala entra no envio), para não depender do Zoom na aprovação.

| Template | Categoria | Arte | Link |
|---|---|---|---|
| `sem_atm_27_2026_10_f1i_u1` | a submeter | `sem_atm_27_f1.jpg` | sala (Zoom, a receber do Arthur) |

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Aviso para inscritos: a Reunião com os Guardiões do Legado começa em 1 hora, hoje, às 19h30 (horário de Brasília). O acesso à sala está no botão abaixo.
>
> Confira mais informações abaixo.

### L1-I e L2-I · ter 27, 19h30 e 19h50 · ao vivo → sala (novo)

Mesmo template nos dois horários; muda a arte (L1-I "Ao vivo agora", L2-I "Ainda dá tempo").

| Template | Categoria | Arte | Link |
|---|---|---|---|
| `sem_atm_27_2026_10_l1i_u1` | a submeter | `sem_atm_27_l1.jpg` / `sem_atm_27_l2.jpg` (a criar) | sala (variável) |

> Olá! Aqui é a Dra. Elaine Montenegro.
>
> Aviso para inscritos: a Reunião com os Guardiões do Legado está acontecendo agora, pelo Zoom. O acesso à sala está no botão abaixo.
>
> Confira mais informações abaixo.

### O1 · ter 27, no pitch · oferta

Texto, arte e link dependem da oferta e do checkout do dia (no ATM do Marcio saiu como Utilidade com o botão "Ver opções"). Escrito quando o Arthur passar o link. Marketing só com ordem do Marcos Paulo.

---

# Parte 3 · E-mails (ActiveCampaign)

Remetente: Elaine Montenegro · apoio@advmais.com. HTML no padrão do onboarding (a Dra. Elaine num canto do cabeçalho, botão laranja grande e repetido no fim). Botão: **QUERO PARTICIPAR DA REUNIÃO →**, link `https://o.guardioesdolegado.com.br/atm1-rtv-email` (E1 a E3) e `atm1-3x3-email` (E4 a E7 não inscritos). Lista de exclusão em toda campanha de não inscritos: 640. No AC, agendar 2 h antes (a tela mostra Chicago). Nome: `[sem-atm-27-2026-10] E-MAIL · <peça> · v1`.

