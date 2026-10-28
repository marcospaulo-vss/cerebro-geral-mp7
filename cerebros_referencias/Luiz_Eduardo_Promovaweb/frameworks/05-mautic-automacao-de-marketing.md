---
tipo: framework
cerebro: luiz-eduardo-promovaweb
dominio: email-marketing
atualizado: 2026-10-28
---

# Framework 05: Mautic e automação de e-mail

Volta para o [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|dossiê]]. O módulo inteiro (#F405–#F438) foi lido por completo nas notas 13 a 17; a instalação está na 12 e a integração com o n8n na 06.

| Tema | Nota |
|---|---|
| Instalação, limites, atualização, SendGrid (#F074–#F082) | [[cursos/formacao-promova-web/notas/12-docker-swarm-traefik-wordpress-mautic\|Notas 12]], bloco D |
| O que é, crons, configurações (#F405–#F410) | [[cursos/formacao-promova-web/notas/13-mautic-1-fundamentos-crons-configuracoes\|Notas 13]] |
| Contatos, campos, segmentos (#F411–#F416) | [[cursos/formacao-promova-web/notas/14-mautic-2-contatos-campos-segmentos\|Notas 14]] |
| Formulários, ativos, Focus (#F417–#F423) | [[cursos/formacao-promova-web/notas/15-mautic-3-formularios-ativos-focus\|Notas 15]] |
| Pontuação, campanhas, double opt-in, boas-vindas (#F424–#F430) | [[cursos/formacao-promova-web/notas/16-mautic-4-pontuacao-campanhas-optin-boas-vindas\|Notas 16]] |
| E-book, webinar, newsletter, construção de e-mail (#F431–#F438) | [[cursos/formacao-promova-web/notas/17-mautic-5-ebook-webinar-newsletter-emails\|Notas 17]] |
| Mautic pelo n8n (API, OAuth2, criar ou atualizar) | [[cursos/formacao-promova-web/notas/06-n8n-erros-mautic-e-google\|Notas 06]] |

> **Em uma frase:** toda ação vira marca no contato (tag, ativo, ponto), campanhas pequenas ligadas por tag, segmento bem filtrado, clique no lugar de abertura e reputação acima de lead.

**Gravado em Mautic 3 e 4 (2022 a 2024).** Telas e comportamentos precisam ser conferidos no Mautic 5.

## 1. O que o Mautic é

- **É:** disparador de e-mail com automação, segmentação, rastreamento, ativos e webhooks. **Não é** bot, CRM completo, CMS nem SMTP.
- **Front leve, back pesado:** o envio e as automações rodam nas crons. Painel abrindo não prova que funciona; acima de 90% de CPU ele perde aberturas e contatos da API **sem avisar**.
- **Ordem das crons:** segmentos → rebuild de campanhas → trigger → broadcasts → fila de e-mail. O atraso de uma automação é a soma das três primeiras. A primeira ação urgente vai pela **ação do formulário** ou com `--kickoff-only` de 1 em 1 minuto.
- **Processa do mais antigo para o mais novo, e um erro no meio para tudo.** Desative campanha, segmento e e-mail que acabaram.
- **Configure no dia 1:** URL e fuso, envio **em fila** (nunca imediato), provedor **por API** (não SMTP), token OAuth com validade longa (o padrão de 14 dias derruba integrações; o novo prazo só vale para chave gerada depois), um usuário por pessoa e por integração.
- **Tamanho:** 1 GB de RAM a cada 20 mil contatos; até 50 mil tranquilo, acima de 100 mil máquina dedicada.

## 2. Base: contatos, campos e segmentos

1. **Um Mautic por cliente** (e por produto quando os públicos não se cruzam): descadastro vale para a instância inteira.
2. **Campo-chave é o e-mail.** Segunda chave só com operador OU.
3. **Data sempre AAAA-MM-DD;** número em campo número, opção fechada em seleção. Nunca obrigatório na configuração do campo (trava API e importação) e nunca apague campo nativo (despublique).
4. **Todo segmento de envio começa com "e-mail não vazio"** e exclui descadastrado, bounce e "não contatar".
5. **Filtre no segmento, não na campanha.** Segmento estático (API ou importação) não gasta cron; "membro de outro segmento" trava Mautic grande.
6. **Data relativa** (`-30 day`, `anniversary`) faz o segmento andar sozinho.
7. **Higiene:** limpeza de anônimos; quem não abre há 6 meses sai ("prefiro perder o lead a perder a reputação").

## 3. Captura: formulário, ativo, Focus

- **Primeiro contato: nome e e-mail.** O resto por perfil progressivo.
- **Formulário autônomo:** tag em camadas (geral + tópico + evento), segmento, UTM gravada, "remover do não contatar". O segmento dispara a campanha. Ações do formulário rodam no servidor web: boas para volume baixo, não para pico.
- **Ativo = link rastreado.** Registra o clique antes de redirecionar para YouTube, Zoom, Telegram, agenda, checkout. Um por origem; vira filtro de segmento e lead score. Arquivos e imagens **fora do Mautic**.
- **Pop-up de coleta é o último recurso;** meça antes de manter.

## 4. Campanhas: a regra do snapshot

- Quem entra numa campanha **congela a versão daquele momento**. Editar depois não atinge quem já passou.
- Por isso: **campanhas pequenas em sequência, ligadas por tag** (a ficha explica sozinha por que o contato recebe cada coisa).
- **Nunca monte com a campanha publicada; clone sempre despublicado** (o clone tem ID novo e reenvia tudo).
- **Reinício** só com remoção explícita; decida antes de publicar. Em opt-in e boas-vindas, deixe "não".
- **Pausa:** ao religar, os envios atrasados saem todos de uma vez.
- **Decisão "clicou"** vale mais que "abriu"; o prazo do ramo "não" é definitivo.
- **Lead score num lugar só** (Pontos > Ações: −1 enviado, +2 aberto, pontos por clique) e tag nos picos (`chegou-50`). Quem tinha 50 e caiu para 10 está se afastando.

## 5. Fluxos prontos (desenho completo nas notas 16 e 17)

| Fluxo | Ideia central |
|---|---|
| **Double opt-in** | campo de status (pendente, realizado, não realizado) + ativo de confirmação; campanha 1 pede em 3 tentativas, campanha 2 marca quem confirmou; bloco dinâmico em todo e-mail |
| **Boas-vindas** | segmentos por "data identificado" relativa; texto puro, sem venda, pedindo resposta; campanha mais curta que a janela do segmento |
| **E-book** | 4 tentativas em dias e horários diferentes, tag `tentativa-1..4`; mede o tempo de reação da base |
| **Webinar** | 3 segmentos (inscritos, participantes = clicou no ativo da sala, ausentes); lembretes com espera relativa e **campanha de aquecimento despublicada na hora do evento**; depois, o ativo aponta para a gravação e ausentes entram em recuperação |
| **Newsletter evergreen** | campo `sequencia` + uma campanha por edição; você só acrescenta na ponta |
| **Newsletter datada** | e-mail de segmento com janela publicar/despublicar, em levas (engajados primeiro) |

## 6. Entregabilidade

- Antes de culpar o SMTP: canal certo, lista certa, reputação, SPF/DKIM/DMARC alinhados (MAIL FROM customizado no SES), versão em texto, nota 9 ou mais no Mail Tester.
- **Massa e drip separados:** newsletter fria em outro sistema ou num segundo Mautic com outro domínio; o principal fica para o que gera venda.
- E-mail de segmento nunca vai duas vezes ao mesmo contato; o clone vai para todos de novo.

## 7. Levando para o ActiveCampaign (conferência nossa, não do curso)

A casa usa AC, não Mautic. Os padrões viajam bem:

| Padrão do Luiz | No AC |
|---|---|
| Ativo rastreado por destino | link com rastreamento + tag ao clicar |
| Tag geral + tag específica | mesma coisa (tag do evento na frente, padrão da casa) |
| Três segmentos do webinar | inscritos (lista ou tag), entrou (clique no link da sala), não entrou |
| Trava do webinar | "esperar até data" com condição; encerrar a automação de aquecimento no horário da live |
| Campanhas pequenas por tag | automações curtas que chamam a próxima por tag |
| Clique vale mais que abertura | condição por clique nas automações; abertura só como sinal fraco |
| Higiene de 6 meses | segmento de inativos fora dos disparos |

No AC não existe o atraso de crons do Mautic: a seção 1 só importa se um dia houver Mautic próprio.
