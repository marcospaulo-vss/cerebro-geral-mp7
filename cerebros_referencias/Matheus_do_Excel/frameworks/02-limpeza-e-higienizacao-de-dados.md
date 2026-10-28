---
tipo: framework
especialista: Matheus do Excel
curso: Excel Inovador Express
modulos: "04, 05, 08, 09, 10, 13, 18"
atualizado: 2026-10-28
---

# Framework 02: base limpa, padronizada e que cresce para baixo

Volta para o [[cerebros_referencias/Matheus_do_Excel/PERFIL_E_FRAMEWORKS|dossiê]]. Detalhe nos módulos [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-04-colar-especial|04]], [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-05-limpar-dados|05]], [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-08-filtrar-e-classificar|08]], [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-09-classificacao-e-filtro-avancado|09]], [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-10-recursos-importantes|10]], [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-13-formatar-como-tabela|13]] e [[cursos/excel-inovador-express-matheus-do-excel/notas/modulo-18-funcoes-de-texto|18]].

## A ideia
Tudo que vem depois (fórmula, dinâmica, gráfico, painel) depende da base. Base errada não se conserta com fórmula.

## Regras
1. **Cabeçalho é a pergunta, a linha é a resposta.** Uma linha por registro, crescendo para baixo. Mês em colunas para a direita quebra a análise.
2. **Base vira Tabela (`Ctrl+T`) e ganha nome.** Linha nova leva formato, fórmula e validação junto; dinâmicas e funções acompanham.
3. **Quem preenche escolhe, não digita.** Validação de dados com lista e estilo **Parar** ("Aviso" e "Informações" deixam o erro entrar). A regra só vale dali para frente: rode Circular Dados Inválidos no que já existia.
4. **Guarde só dígitos e mostre com formato.** CPF `000"."000"."000-00`, celular `(00) 00000-0000`.
5. **Limpe antes de medir:** `ARRUMAR` tira espaços; espaço é caractere e quebra busca e contagem.
6. **Separe pelo separador, não pela posição fixa:** `PROCURAR` acha o "-" ou o espaço; ESQUERDA, EXT.TEXTO e DIREITA cortam com a posição ±1. Texto para Colunas (Delimitado) para o lote todo.
7. **Duplicadas:** Remover Duplicadas com "Expandir a seleção", sem célula mesclada, numa cópia.
8. **Colar com intenção:** `Ctrl+V` leva tudo. Colar Valores congela o cálculo; Colar Vínculo cria `=célula`; Transpor vira linha em coluna. Depois de transformar com fórmula, cole como valores antes de apagar a origem.
9. **Borracha por camada:** Limpar formatos, conteúdo, comentários ou hiperlinks. `Delete` só tira conteúdo.
10. **Filtro esconde, não apaga.** Vários critérios E/OU numa área à parte: Filtro Avançado (ou FILTRO/QUERY, que se atualizam).

## Nos meus projetos
- Planilha de leads: ARRUMAR no nome, SUBSTITUIR para tirar caracteres do telefone e NÚM.CARACT para conferir 13 dígitos antes da Infobip. Só contagens vão para o repo.
- Abas de mensageria: lista suspensa para Status e Público com "Parar".
