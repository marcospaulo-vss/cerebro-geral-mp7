---
tipo: copy
atualizado: 2026-11-11
---

# Onboarding dos compradores · API (7946) · automático

Fonte da verdade das copies. Cada `##` é uma peça e vira um Google Doc em 01.4.2 - MENSAGERIA (script `pecas/fonte/copies-drive.py`). Campo `pasta` = caminho dentro da fase; `linha` = aba!linha da planilha de mensageria (coluna COPY recebe o link do doc).

## ON-API-01 · Confirmação da inscrição e convite ao grupo (template)

- fase: 02 · ONBOARDING DOS COMPRADORES
- pasta: API
- data: automático · na compra (lista 709 → automação 650 → n8n)
- público: Compradores do HT33
- botão: Entrar no grupo · Sair
- template: ht33_on_u2 (com imagem), Utilidade, aprovado 11/11 (o u1 sem imagem fica de reserva)
- arte: ht33_on_aprovada (compra aprovada, acesso liberado) · https://gist.githubusercontent.com/marcospaulo-vss/aa50813bc4a2fa1e52bae49a6da26a44/raw/ht33_on_aprovada_v1.jpg
- status: PRONTO, envio desligado até o teste no 1203
- linha: API!59

```copy
Olá! Aqui é o Prof. Marcio Carvalho de Sá.

Aviso: a sua inscrição no Holding Total está confirmada. O evento acontece nos dias 20, 21 e 22 de novembro.

Os avisos e o acesso de cada dia são enviados no grupo oficial do WhatsApp. Toque em Entrar no grupo para receber o link.

(rodapé) Para parar de receber mensagens, aperte Sair.
```

## ON-API-02 · Link do grupo e botão do formulário (depois do clique em Entrar no grupo)

- fase: 02 · ONBOARDING DOS COMPRADORES
- pasta: API
- data: automático · no clique
- público: Quem tocou em Entrar no grupo
- botão: Entrar no grupo
- link: https://o.holdingtotal.com.br/ht33-on-api
- template: mensagem livre (janela de 24h)
- arte: ht33_on_grupo (entre no grupo) · https://gist.githubusercontent.com/marcospaulo-vss/aa50813bc4a2fa1e52bae49a6da26a44/raw/ht33_on_grupo_v1.jpg
- status: PRONTO

```copy
Que bom ter você comigo no Holding Total.

O que você precisa saber:

Datas: sexta, sábado e domingo, 20, 21 e 22 de novembro.
Acesso: o horário e o link de cada dia são enviados no grupo oficial dos participantes.
Material: os avisos e o material de apoio também chegam por lá.

Por isso, o primeiro passo é entrar no grupo agora, pelo botão abaixo. Depois de entrar, deixe as notificações ligadas.

Forte abraço,
Prof. Marcio
```

## ON-API-03 · Matrícula e vaga do sócio (depois de entrar no grupo)

- fase: 02 · ONBOARDING DOS COMPRADORES
- pasta: API
- data: automático · até 24h depois do clique, quando a pessoa entra no grupo
- público: Quem tocou em Entrar no grupo e entrou
- botão: Confirmar matrícula
- arte: ht33_on_matricula (confirme sua matrícula) · https://gist.githubusercontent.com/marcospaulo-vss/aa50813bc4a2fa1e52bae49a6da26a44/raw/ht33_on_matricula_v1.jpg
- link: https://o.holdingtotal.com.br/ht33-form-api
- template: mensagem livre (janela de 24h)
- status: PRONTO, fluxo n8n BVeN7p4UiJjP4r1z ligado

```copy
Você já está no grupo do Holding Total. Agora falta o passo que confirma a sua matrícula.

E tem uma coisa que pouca gente sabe: o seu ingresso dá direito a levar um sócio para a imersão, sem pagar nada a mais.

Faça a sua matrícula pelo botão abaixo. Leva 2 minutos: você confirma a compra com o e-mail e o CPF e já indica o seu sócio.

Quem faz isso hoje chega no dia 20 com tudo pronto.

Forte abraço,
Prof. Marcio
```

## ON-API-04 · Confirmação de saída

- fase: 02 · ONBOARDING DOS COMPRADORES
- pasta: API
- data: automático · no clique em Sair
- público: Quem tocou em Sair
- template: mensagem livre (janela de 24h)
- status: PRONTO
- linha: API!60

```copy
Pronto. Você não vai mais receber mensagens por este número sobre o Holding Total.
```

