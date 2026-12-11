---
tipo: projeto
projeto: congresso-thb-2026-12
status: rascunho v0 (para a proposta ao Arthur de 01/12, 12h)
atualizado: 2026-11-27
---

# Concepção da mensageria do Congresso Online (v0)

Volta para [[README]]. Rascunho do Marcos Paulo, nada sai sem a aprovação do Arthur e sem copy com fonte.

## 1. Objetivo

1. **Cenário 1 (760):** fazer quem já tem Aurum, Platina ou Implementação **confirmar a pré-inscrição** sem custo até 10/12 e **estar ao vivo** nos três dias.
2. **Cenários 2 e 3:** usar o Congresso como **bônus do HT34** (comprou até 10/12, ganha o ingresso de R$ 997). Essa régua mora no projeto do HT34; aqui só a linha do bônus.

## 2. Mensagem central

> Você foi convidado para a 1ª edição do Congresso Online de Estruturação Patrimonial e de Negócios, nos dias 11, 12 e 13 de dezembro, pelo Zoom. Como aluno do Time Holding Brasil, a sua inscrição é isenta. Confirme a sua pré-inscrição até 10/12.

Um motivo (fechar o ano com quem está estruturando patrimônio e negócios) e uma ação (confirmar a pré-inscrição). Sem palestrante, sem tema e sem "vagas limitadas" até a grade sair.

## 3. Régua do cenário 1 (proposta)

| Fase | Quando | API um a um (Infobip, Utilidade) | E-mail (AC) | Grupos do THB |
|---|---|---|---|---|
| Convite 1 | sáb 28/11 | ✔ convite + link da pré-inscrição | ✔ | ✔ |
| Convite 2 (quem não confirmou) | qua 02/12 | ✔ | ✔ | — |
| Grade | quando o Marcio fechar | — | ✔ | ✔ |
| Faltam 5 a 1 | 06 a 10/12 | — | 07/12 e 10/12 | todo dia (grupo do Congresso) |
| Último dia para confirmar | qui 10/12 | ✔ | ✔ | ✔ |
| É hoje / ao vivo | 11, 12 e 13/12 | ✔ só confirmados | ✔ | ✔ |

Quem confirma vai para o grupo do SendFlow `congresso-thb-2026-12` (link na página de obrigado da pré-inscrição). Antes de cada envio: refazer a lista sem quem já confirmou e conferir o total ([[conferir-inscritos-antes-de-enviar]]).

## 4. Custo estimado

708 números × R$ 0,08 (Utilidade) ≈ **R$ 57 por toque**; 4 toques ≈ R$ 230. E-mail e grupo sem custo.

## 5. Tags e nomes

- Lista AC: `[congresso-thb-2026-12] CONVIDADOS` e `[congresso-thb-2026-12] PRÉ-INSCRITOS`.
- API: `[congresso-thb-2026-12] API · convite-1 · c1 · v1`; template `congresso_thb_2026_12_convite_v1`.
- Links camuflados por canal (`-ap`, `-e`, `-g`), sck `congresso-thb-2026-12`.

## 6. Pendências para decidir com o Arthur

1. **Planilha de mensageria do evento:** não existe. Criar `[congresso-thb-2026-12] MENSAGERIA` no modelo?
2. **Público do cenário 1:** o Arthur fala "Holding Masters + Implementação Assistida"; a lista do Victor é "Aurum, Platina ou Implementação". Confirmar qual vale.
3. **Textos-base** (`mensagens-convite.md`) ainda não estão no gp-operacoes.
4. **Link da página de pré-inscrição** (Luis, 27/11 18h) e para onde vai o lead (AC? planilha?).
5. **Grupo:** o grupo do SendFlow é para os confirmados ou vamos usar só os grupos do THB que já existem?
6. **Horário** dos três dias e **grade** (para o Faltam e o É hoje).
7. **Número de envio** da API para o THB.
